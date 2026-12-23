#!/usr/bin/env python3
"""Extract the frame_pair subset used for reference-frame ablations."""

import argparse

from u1_printsight.io import load_jsonl, write_jsonl


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--tasks", required=True)
    parser.add_argument("--out", required=True)
    args = parser.parse_args()
    tasks = [
        task
        for task in load_jsonl(args.tasks)
        if task.get("modality") == "frame_pair" and task.get("reference_image")
    ]
    write_jsonl(args.out, tasks)
    print(f"wrote {len(tasks)} frame_pair tasks to {args.out}")


if __name__ == "__main__":
    main()
