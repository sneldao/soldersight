#!/usr/bin/env python3
"""Run offline baselines over a task file."""

import argparse
from pathlib import Path

from u1_printsight.baselines import run_baseline
from u1_printsight.io import load_jsonl, write_jsonl


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--tasks", required=True)
    parser.add_argument(
        "--baseline", choices=["constant-continue", "image-diff"], required=True
    )
    parser.add_argument("--out", required=True)
    args = parser.parse_args()

    tasks_path = Path(args.tasks)
    tasks = load_jsonl(tasks_path)
    rows = run_baseline(tasks, tasks_path.parent, args.baseline)
    write_jsonl(args.out, rows)
    print(f"wrote {len(rows)} rows to {args.out}")


if __name__ == "__main__":
    main()
