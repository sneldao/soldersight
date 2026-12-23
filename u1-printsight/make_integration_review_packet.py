#!/usr/bin/env python3
"""Build a small input-only integration-review packet for adjacent builders."""

import argparse
import json
import shutil
import zipfile
from collections import defaultdict
from pathlib import Path

from u1_printsight.io import load_jsonl, write_jsonl

ROOT = Path(__file__).resolve().parent

PACKET_ATTRIBUTION = "# Packet image attribution and license notices\n\nThe images in this review packet are redistributed upstream print-monitoring\nframes. They are **not** MIT-licensed software assets.\n\nCurated from Alex Ultra,\n`Alex-Ultra/3d-cli-print-monitoring-frames`, pinned upstream revision\n`4e51f01634fd54ff2a70c9d4158d6e461da83eff`.\n\n- Snapmaker U1 chamber-camera frames: Alex Ultra, CC BY 4.0\n  (<https://creativecommons.org/licenses/by/4.0/>).\n- SKZ platform-camera frames: Das Kunststoff-Zentrum (SKZ), project\n  16IS23050B, CC BY-SA 4.0\n  (<https://creativecommons.org/licenses/by-sa/4.0/>), redistributed through\n  the Alex-Ultra collection.\n\nUpstream changes documented by Alex Ultra include subset selection, JPEG\nreencoding at original dimensions, EXIF/ICC removal, and derived metadata. The\nbenchmark packet adds renamed copies, contact sheets, and review metadata only;\nimage bytes copied here are unmodified from the benchmark seed.\n\nShareAlike note: adaptations or derived annotations based on SKZ material must\nremain CC BY-SA 4.0. Keep this notice with any redistribution. Full per-image\nprovenance and hashes are in the public U1 PrintSight repository under\n`u1-printsight/tasks/seed/provenance.jsonl` and\n`u1-printsight/tasks/seed/ATTRIBUTION.md`.\n"


def choose(tasks, limit=10):
    buckets = defaultdict(list)
    for task in sorted(tasks, key=lambda row: row["task_id"]):
        key = (
            task.get("telemetry", {}).get("printer", "unknown"),
            task["ground_truth"]["defect_type"],
            task["modality"],
        )
        buckets[key].append(task)
    selected = []
    seen_groups = set()
    for key in sorted(buckets):
        for task in buckets[key]:
            group = task.get("group_id") or task["task_id"]
            if group not in seen_groups:
                selected.append(task)
                seen_groups.add(group)
                break
    for task in sorted(tasks, key=lambda row: row["task_id"]):
        if len(selected) >= limit:
            break
        if task in selected:
            continue
        group = task.get("group_id") or task["task_id"]
        if group not in seen_groups:
            selected.append(task)
            seen_groups.add(group)
    return selected[:limit]


def strip_task(task):
    stripped = {key: value for key, value in task.items() if key != "ground_truth"}
    source = dict(stripped.get("source") or {})
    for key in (
        "labeling_method",
        "upstream_label",
        "upstream_failure_types",
        "upstream_review_verdict",
    ):
        source.pop(key, None)
    source["label_metadata_note"] = (
        "upstream/benchmark label metadata intentionally omitted for input-only review"
    )
    stripped["source"] = source
    stripped["input_note"] = (
        "input-only integration review row; benchmark ground truth intentionally omitted"
    )
    return stripped


def write_review_zip(out_dir, zip_path):
    """Write the sendable review ZIP while excluding maintainer/builder outputs."""
    out_dir = Path(out_dir)
    zip_path = Path(zip_path)
    if zip_path.exists():
        zip_path.unlink()
    names = [
        "input_only_tasks.jsonl",
        "ADAPTER_TEMPLATE.py",
        "INTEGRATION_FEEDBACK_TEMPLATE.md",
        "ATTRIBUTION.md",
        "manifest.json",
    ]
    with zipfile.ZipFile(zip_path, "w", compression=zipfile.ZIP_DEFLATED) as archive:
        for name in names:
            archive.write(out_dir / name, name)
        for path in sorted((out_dir / "images").rglob("*")):
            if path.is_file():
                archive.write(path, path.relative_to(out_dir).as_posix())
    return zip_path


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--tasks", default=str(ROOT / "tasks" / "seed" / "tasks.jsonl"))
    parser.add_argument(
        "--out", default=str(ROOT / "results" / "integration_review_packet")
    )
    parser.add_argument("--limit", type=int, default=10)
    args = parser.parse_args()

    tasks = load_jsonl(args.tasks)
    selected = choose(tasks, args.limit)
    out = Path(args.out)
    out.mkdir(parents=True, exist_ok=True)
    write_jsonl(out / "input_only_tasks.jsonl", [strip_task(task) for task in selected])
    (out / "ATTRIBUTION.md").write_text(PACKET_ATTRIBUTION, encoding="utf-8")
    image_dir = out / "images"
    image_dir.mkdir(parents=True, exist_ok=True)
    copied = set()
    for task in selected:
        for rel in (task["image"], task.get("reference_image")):
            if rel and rel not in copied:
                shutil.copyfile(
                    Path(args.tasks).parent / rel, image_dir / Path(rel).name
                )
                copied.add(rel)
    write_jsonl(
        out / "maintainer_answer_key.jsonl",
        [
            {
                "task_id": task["task_id"],
                "ground_truth": task["ground_truth"],
                "group_id": task.get("group_id") or task["task_id"],
            }
            for task in selected
        ],
    )
    (out / "ADAPTER_TEMPLATE.py").write_text(
        '''"""Minimal U1 PrintSight integration adapter template.

Fill in run_monitor(task, image_path, reference_path) with your system's actual
inference logic. The template intentionally returns conservative unsafe_unknown
fallbacks rather than pretending unmapped states are understood.
"""

import json
import time
from pathlib import Path


def run_monitor(task, image_path, reference_path):
    """Replace this with the monitor under test.

    Return a dict with monitor-specific fields, at minimum:
    state, confidence, reason.
    """
    return {
        "state": "unimplemented",
        "confidence": 0.0,
        "reason": "adapter template has not been connected to a monitor",
    }


def adapt(task, decision, latency_ms):
    base = {
        "task_id": task["task_id"],
        "model": "my-monitor-v1",
        "confidence": max(0.0, min(1.0, float(decision.get("confidence", 0.0)))),
        "evidence": str(decision.get("reason", ""))[:240],
        "latency_ms": latency_ms,
        "cost_usd": 0.0,
        "raw_output": decision,
    }
    state = decision.get("state")
    if state in {"ok", "clean", "none"}:
        return {**base, "defect_type": "none", "severity": "none", "action": "continue"}
    if state in {"spaghetti", "print_kill"}:
        return {
            **base,
            "defect_type": "spaghetti",
            "severity": "print_kill",
            "action": "pause_recommended",
        }
    return {
        **base,
        "defect_type": "indeterminate",
        "severity": "unsafe_unknown",
        "action": "inspect",
        "evidence_detail": {
            "visual": {"for": [], "against": [], "missing": ["unmapped monitor state"]},
            "telemetry": {"for": [], "against": [], "missing": []},
        },
    }


def main():
    root = Path(__file__).resolve().parent
    rows = [json.loads(line) for line in (root / "input_only_tasks.jsonl").read_text().splitlines() if line.strip()]
    with (root / "predictions.jsonl").open("w", encoding="utf-8") as handle:
        for task in rows:
            started = time.perf_counter()
            decision = run_monitor(
                task,
                root / task["image"],
                root / task["reference_image"] if task.get("reference_image") else None,
            )
            latency_ms = round((time.perf_counter() - started) * 1000, 1)
            handle.write(json.dumps(adapt(task, decision, latency_ms), sort_keys=True) + "\\n")
    print("wrote predictions.jsonl")


if __name__ == "__main__":
    main()
''',
        encoding="utf-8",
    )
    (out / "INTEGRATION_FEEDBACK_TEMPLATE.md").write_text(
        """# Integration review feedback template

Builder/project:

Reviewer date:

## 1. Can your system export the required decision fields?

- defect_type:
- severity:
- action:
- confidence:
- evidence:
- latency/cost:

If not, which field is conceptually missing or incompatible?

## 2. Input fit

Did the input-only rows contain enough information for your system? What was
missing: video context, telemetry, timestamps, nozzle state, layer height,
toolhead identity, printer state, or something else?

## 3. Vocabulary fit

Which labels feel wrong, too broad, too narrow, or missing entirely? Does the
prediction-only `indeterminate` cannot-tell state solve the right problem?

## 4. Operating-point fit

Are false alarms and missed print-kill interventions the right harm metrics?
How should clean-input inspection cost and positive-input indeterminate
responses be weighted?

## 5. smallest useful integration

What is the smallest artifact you could realistically export: 10 rows, 61 rows,
one incident bundle, a live adapter, or only written feedback?

## 6. blocking criticism

What would make you not use this benchmark in its current form?
""",
        encoding="utf-8",
    )
    manifest = {
        "n_input_tasks": len(selected),
        "task_ids": [task["task_id"] for task in selected],
        "groups": sorted(
            {task.get("group_id") or task["task_id"] for task in selected}
        ),
        "warning": "maintainer_answer_key.jsonl is for the benchmark maintainer, not the reviewing builder before export",
    }
    (out / "manifest.json").write_text(
        json.dumps(manifest, indent=2, sort_keys=True) + "\n", encoding="utf-8"
    )
    zip_path = write_review_zip(out, out / "u1_integration_review_packet.zip")
    print(f"wrote {len(selected)} input-only tasks to {out}")
    print(f"wrote sendable ZIP to {zip_path} — maintainer answer key excluded")
    print(
        "do not share maintainer_answer_key.jsonl before the builder exports predictions"
    )


if __name__ == "__main__":
    main()
