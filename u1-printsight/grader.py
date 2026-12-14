#!/usr/bin/env python3
"""Grade U1 PrintSight prediction JSONL files."""

import argparse
from pathlib import Path

from u1_printsight.grader import grade_files, write_report


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--tasks", required=True)
    parser.add_argument("--predictions", nargs="+", required=True)
    parser.add_argument("--report", required=True)
    args = parser.parse_args()

    reports = grade_files(args.tasks, [Path(p) for p in args.predictions])
    json_path = write_report(reports, args.report)
    print(f"wrote {args.report}")
    print(f"wrote {json_path}")


if __name__ == "__main__":
    main()
