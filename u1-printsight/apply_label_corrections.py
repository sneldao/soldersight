#!/usr/bin/env python3
"""Apply adjudicated label corrections and write a corrected task file.

The corrections CSV requires task_id, defect_type, severity, and action. An
optional review_note column is appended to the existing note so the correction
is auditable.
"""

import argparse
import csv
from pathlib import Path

from u1_printsight.io import load_jsonl, write_jsonl
from u1_printsight.schema import ACTIONS, DEFECT_TYPES, SEVERITIES


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--tasks", required=True)
    parser.add_argument("--corrections", required=True)
    parser.add_argument("--out", required=True)
    args = parser.parse_args()

    tasks = load_jsonl(args.tasks)
    by_id = {task["task_id"]: task for task in tasks}
    with Path(args.corrections).open(newline="", encoding="utf-8") as handle:
        corrections = list(csv.DictReader(handle))
    errors = []
    changed = 0
    for index, row in enumerate(corrections, 2):
        task_id = row.get("task_id", "")
        task = by_id.get(task_id)
        if task is None:
            errors.append(f"line {index}: unknown task_id {task_id}")
            continue
        values = {
            "defect_type": row.get("defect_type", "").strip(),
            "severity": row.get("severity", "").strip(),
            "action": row.get("action", "").strip(),
        }
        if values["defect_type"] not in DEFECT_TYPES:
            errors.append(
                f"line {index}: invalid defect_type {values['defect_type']!r}"
            )
        if values["severity"] not in SEVERITIES:
            errors.append(f"line {index}: invalid severity {values['severity']!r}")
        if values["action"] not in ACTIONS:
            errors.append(f"line {index}: invalid action {values['action']!r}")
        if errors:
            continue
        truth = task["ground_truth"]
        before = {key: truth[key] for key in values}
        if before != values:
            truth.update(values)
            note = row.get("review_note", "").strip()
            if note:
                prior = truth.get("review_note", "")
                truth["review_note"] = (
                    prior + " | adjudicated correction: " + note
                ).strip(" |")
            changed += 1
    if errors:
        raise SystemExit("\n".join(errors))
    write_jsonl(args.out, tasks)
    print(f"wrote {len(tasks)} tasks to {args.out}; {changed} labels changed")


if __name__ == "__main__":
    main()
