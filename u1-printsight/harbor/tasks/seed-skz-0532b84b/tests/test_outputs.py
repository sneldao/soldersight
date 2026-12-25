"""
Deterministic verifier for a u1-printsight frame task.

Exact-match grading against embedded ground truth, mirroring the parent
benchmark's exact_accuracy metric: defect_type, severity, and action must
all match. Ground truth lives only in this verifier image, never in the
agent environment.
"""

import json
import pathlib

GROUND_TRUTH = json.loads(
    """{"defect_type": "spaghetti", "severity": "print_kill", "action": "pause_recommended"}"""
)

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
