"""Minimal U1 PrintSight integration adapter template.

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
    rows = [
        json.loads(line)
        for line in (root / "input_only_tasks.jsonl").read_text().splitlines()
        if line.strip()
    ]
    with (root / "predictions.jsonl").open("w", encoding="utf-8") as handle:
        for task in rows:
            started = time.perf_counter()
            decision = run_monitor(
                task,
                root / task["image"],
                root / task["reference_image"] if task.get("reference_image") else None,
            )
            latency_ms = round((time.perf_counter() - started) * 1000, 1)
            handle.write(
                json.dumps(adapt(task, decision, latency_ms), sort_keys=True) + "\n"
            )
    print("wrote predictions.jsonl")


if __name__ == "__main__":
    main()
