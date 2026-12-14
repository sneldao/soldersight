#!/usr/bin/env python3
"""Validate a U1 PrintSight task JSONL file and referenced image assets."""

import argparse
import sys
from collections import Counter
from pathlib import Path

from u1_printsight.io import load_jsonl
from u1_printsight.schema import validate_task


def validate_file(path):
    path = Path(path)
    tasks = load_jsonl(path)
    errors = []
    ids = Counter(task.get("task_id") for task in tasks)
    for task_id, count in ids.items():
        if count > 1:
            errors.append(f"duplicate task_id {task_id!r}: {count} rows")
    for index, task in enumerate(tasks):
        errors.extend(validate_task(task, index))
        for key in ("image", "reference_image"):
            rel = task.get(key)
            if rel and not (path.parent / rel).exists():
                errors.append(f"task[{index}] {key} does not exist: {rel}")
    return tasks, errors


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("tasks")
    args = parser.parse_args()
    tasks, errors = validate_file(args.tasks)
    print(f"{len(tasks)} tasks")
    print("groups:", len({t.get("group_id", t["task_id"]) for t in tasks}))
    print("defects:", dict(Counter(t["ground_truth"]["defect_type"] for t in tasks)))
    print("severities:", dict(Counter(t["ground_truth"]["severity"] for t in tasks)))
    print("actions:", dict(Counter(t["ground_truth"]["action"] for t in tasks)))
    print(
        "printers:",
        dict(Counter(t["telemetry"].get("printer", "unknown") for t in tasks)),
    )
    print(
        "licenses:", dict(Counter(t["source"].get("license", "unknown") for t in tasks))
    )
    print("modalities:", dict(Counter(t["modality"] for t in tasks)))
    if errors:
        for error in errors:
            print(f"ERROR {error}")
        sys.exit(1)
    print("task validation passed")


if __name__ == "__main__":
    main()
