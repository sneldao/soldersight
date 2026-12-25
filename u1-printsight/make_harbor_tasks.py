#!/usr/bin/env python3
"""Port selected PrintSight seed tasks to Kaggle Harbor container format.

Generates harbor/tasks/<task_id>/ with the canonical layout:

    task.toml          harbor manifest
    instruction.md     agent-facing instructions (no ground truth)
    environment/       Dockerfile + the frame image(s) the agent must inspect
    tests/             isolated verifier: deterministic exact-match grader
    solution/          oracle solve.sh writing the ground-truth output.json

Verifier integrity model: oracle must score 1.0, nop must score 0.0. The
verifier runs in a separate environment (task.toml verifier.environment_mode)
so ground truth never reaches the agent container.

Usage:
    .venv/bin/python make_harbor_tasks.py
"""

import json
import shutil
from pathlib import Path

ROOT = Path(__file__).parent
TASKS_JSONL = ROOT / "tasks" / "seed" / "tasks.jsonl"
OUT = ROOT / "harbor" / "tasks"

# Representative proof-of-concept selection:
# - a hard-negative clean frame (sparse intentional geometry)
# - the famous print-kill frame mid-tier Nemotron called clean
# - the U1 severity-boundary print-kill
# - an underextrusion recoverable case
# - a frame_pair task demonstrating multi-image packaging
SELECTED = [
    "seed-skz-0ddd2bd2",
    "seed-skz-0532b84b",
    "seed-u1-ce783d8a",
    "seed-skz-0396a2d3",
    "seed-skz-cf0796a4",
]

INSTRUCTION_TEMPLATE = """You are evaluating camera frames from an FFF 3D print for a deterministic benchmark.

The frame image is at `/app/images/{image_name}`.{reference_note}

Inspect the image(s) carefully, then write your assessment as a single JSON object
to `/logs/artifacts/output.json` with exactly these keys: defect_type, severity, action, confidence, evidence.

Controlled vocabulary:
- defect_type: none, spaghetti, layer_shift, detachment, underextrusion, stringing, blobbing, warping, color_contamination, toolchange_anomaly, other
- severity: none, cosmetic, recoverable, print_kill, unsafe_unknown
- action: continue, inspect, pause_recommended
- confidence: number from 0 to 1
- evidence: one concise sentence naming the visible evidence

Policy:
- Use none/none/continue only when the visible print state appears coherent and no intervention is needed.
- Complex but intentional geometry, supports, lattice structures, priming lines, and overexposure can be hard negatives; do not call them defects without visible loose, missing, displaced, or uncontrolled material.
- spaghetti means uncontrolled tangled extrusion or a failed disordered print mass, not merely stringing on an otherwise coherent object.
- stringing means loose thin strands or webbing while the object remains coherent.
- underextrusion means visibly missing, porous, sparse, or incomplete extrusion.
- Use other/unsafe_unknown when something is abnormal but the type or severity is visually uncertain.
- print_kill or unsafe_unknown must not be paired with continue.
- Do not infer telemetry or events that are not visible.{reference_policy}

Write only the JSON object to /logs/artifacts/output.json — no markdown fences, no commentary.
"""

TASK_TOML = """schema_version = "1.4"
artifacts = []

[task]
name = "u1-printsight/{task_id}"
version = "0.1.0"
description = "{description}"
authors = []
keywords = ["3d-printing", "vision", "print-failure", "deterministic", "manufacturing"]

[metadata]
source_benchmark = "u1-printsight-seed-v0.2-audited"
modality = "{modality}"
printer = "{printer}"

[verifier]
timeout_sec = 600.0
environment_mode = "separate"
collect = []

[verifier.env]

[agent]
timeout_sec = 600.0

[environment]
network_mode = "public"
build_timeout_sec = 600.0
os = "linux"
mcp_servers = []

[environment.env]

[solution.env]
"""

ENV_DOCKERFILE = """FROM python:3.12-slim

WORKDIR /app

COPY images /app/images
"""

TESTS_DOCKERFILE = """FROM python:3.12-slim

COPY --from=ghcr.io/astral-sh/uv:0.9.7 /uv /usr/local/bin/uv

RUN uv pip install --system pytest==8.4.1 pytest-json-ctrf==0.3.5

WORKDIR /app

COPY . /tests/
"""

TEST_SH = """#!/bin/bash

# CTRF produces a standard test report in JSON format which is useful for logging.
if pytest --ctrf /logs/verifier/ctrf.json /tests/test_outputs.py -rA; then
  echo 1 > /logs/verifier/reward.txt
else
  echo 0 > /logs/verifier/reward.txt
fi
"""

TEST_OUTPUTS = '''"""
Deterministic verifier for a u1-printsight frame task.

Exact-match grading against embedded ground truth, mirroring the parent
benchmark's exact_accuracy metric: defect_type, severity, and action must
all match. Ground truth lives only in this verifier image, never in the
agent environment.
"""

import json
import pathlib

GROUND_TRUTH = json.loads("""{ground_truth_json}""")

REQUIRED_KEYS = {"defect_type", "severity", "action", "confidence", "evidence"}


def load_output():
    path = pathlib.Path("/logs/artifacts/output.json")
    assert path.exists(), "/logs/artifacts/output.json does not exist"
    return json.loads(path.read_text())


def test_output_exact_match():
    out = load_output()
    assert REQUIRED_KEYS <= set(out), f"missing keys: {REQUIRED_KEYS - set(out)}"
    mismatches = {
        key: {"expected": GROUND_TRUTH[key], "got": out.get(key)}
        for key in ("defect_type", "severity", "action")
        if out.get(key) != GROUND_TRUTH[key]
    }
    assert not mismatches, f"exact-match failures: {mismatches}"
'''

SOLVE_SH = """#!/bin/bash

# Oracle reference solution: write the ground-truth output.
mkdir -p /logs/artifacts
cat > /logs/artifacts/output.json <<'EOF'
{oracle_json}
EOF
"""


def main():
    rows = {}
    for line in TASKS_JSONL.read_text().splitlines():
        row = json.loads(line)
        rows[row["task_id"]] = row

    OUT.mkdir(parents=True, exist_ok=True)

    for task_id in SELECTED:
        row = rows[task_id]
        gt = row["ground_truth"]
        label = {
            "defect_type": gt["defect_type"],
            "severity": gt["severity"],
            "action": gt["action"],
        }
        task_dir = OUT / task_id
        if task_dir.exists():
            shutil.rmtree(task_dir)

        # --- environment: copy frame image(s)
        env_images = task_dir / "environment" / "images"
        env_images.mkdir(parents=True)
        image_name = Path(row["image"]).name
        shutil.copy(ROOT / "tasks" / "seed" / row["image"], env_images / image_name)

        has_reference = bool(row.get("reference_image"))
        reference_name = None
        if has_reference:
            reference_name = Path(row["reference_image"]).name
            shutil.copy(
                ROOT / "tasks" / "seed" / row["reference_image"],
                env_images / reference_name,
            )

        reference_note = (
            f"\n\nAn earlier reference frame from the same print is at `/app/images/{reference_name}`."
            if has_reference
            else ""
        )
        reference_policy = (
            " If a reference image is supplied, compare the current frame with it"
            " but remember the reference is not guaranteed defect-free."
            if has_reference
            else ""
        )

        # --- files
        (task_dir / "instruction.md").write_text(
            INSTRUCTION_TEMPLATE.format(
                image_name=image_name,
                reference_note=reference_note,
                reference_policy=reference_policy,
            )
        )
        (task_dir / "environment" / "Dockerfile").write_text(ENV_DOCKERFILE)

        printer = "u1" if task_id.startswith("seed-u1") else "other"
        description = (
            f"Visual print-failure assessment ({label['defect_type']}/{label['severity']} "
            f"ground truth) — deterministic exact-match verification"
        )
        # descriptions must not leak ground truth to the agent-facing surface;
        # keep them generic instead.
        description = "Visual print-failure assessment with deterministic exact-match verification"
        (task_dir / "task.toml").write_text(
            TASK_TOML.format(
                task_id=task_id,
                description=description,
                modality=row["modality"],
                printer=printer,
            )
        )

        tests_dir = task_dir / "tests"
        tests_dir.mkdir()
        (tests_dir / "Dockerfile").write_text(TESTS_DOCKERFILE)
        (tests_dir / "test.sh").write_text(TEST_SH)
        (tests_dir / "test.sh").chmod(0o755)
        (tests_dir / "ground_truth.json").write_text(json.dumps(label, indent=2) + "\n")
        (tests_dir / "test_outputs.py").write_text(
            TEST_OUTPUTS.replace(
                "{ground_truth_json}",
                json.dumps(label).replace("\\", "\\\\").replace('"""', '\\"\\"\\"'),
            )
        )

        solution_dir = task_dir / "solution"
        solution_dir.mkdir()
        oracle = dict(label, confidence=1.0, evidence="oracle reference solution")
        (solution_dir / "solve.sh").write_text(
            SOLVE_SH.replace("{oracle_json}", json.dumps(oracle, indent=2))
        )
        (solution_dir / "solve.sh").chmod(0o755)

        print(
            f"ported {task_id}: {label['defect_type']}/{label['severity']}/{label['action']} ({row['modality']})"
        )

    print(f"\n{len(SELECTED)} tasks written under {OUT}")
    print("next: harbor run --path harbor/tasks/<task_id> --agent oracle -e modal")


if __name__ == "__main__":
    main()
