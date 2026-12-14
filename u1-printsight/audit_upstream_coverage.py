#!/usr/bin/env python3
"""Audit what the pinned upstream dataset can and cannot support."""

import argparse
import json
import tempfile
import urllib.request
from collections import Counter
from pathlib import Path

from u1_printsight.io import load_jsonl

ROOT = Path(__file__).resolve().parent
UPSTREAM = "Alex-Ultra/3d-cli-print-monitoring-frames"
REVISION = "4e51f01634fd54ff2a70c9d4158d6e461da83eff"
LABELS_URL = (
    f"https://huggingface.co/datasets/{UPSTREAM}/resolve/{REVISION}/labels.jsonl"
)


def counter(rows, key):
    return dict(
        sorted(Counter(row.get(key) for row in rows).items(), key=lambda x: str(x[0]))
    )


def failure_counter(rows):
    return {
        "+".join(key) or "none": count
        for key, count in sorted(
            Counter(tuple(row.get("failure_types") or []) for row in rows).items(),
            key=lambda x: (str(x[0]), x[1]),
        )
    }


def selected_stats(tasks, rows_by_id):
    selected = []
    for task in tasks:
        image_id = Path(task["image"]).stem
        upstream = rows_by_id[image_id]
        selected.append(
            {
                "task_id": task["task_id"],
                "image_id": image_id,
                "printer": task["telemetry"]["printer"],
                "group": upstream.get("group"),
                "defect_type": task["ground_truth"]["defect_type"],
            }
        )
    return {
        "rows": len(selected),
        "groups": len({row["group"] for row in selected}),
        "by_printer": counter(selected, "printer"),
        "by_defect_type": counter(selected, "defect_type"),
        "u1_positive_groups": sorted(
            {
                row["group"]
                for row in selected
                if row["printer"] == "u1" and row["defect_type"] != "none"
            }
        ),
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--tasks", default=str(ROOT / "tasks" / "seed" / "tasks.jsonl"))
    parser.add_argument(
        "--out", default=str(ROOT / "results" / "UPSTREAM_COVERAGE_AUDIT.md")
    )
    args = parser.parse_args()

    with tempfile.TemporaryDirectory(prefix="u1-upstream-audit-") as tmp:
        labels_path = Path(tmp) / "labels.jsonl"
        urllib.request.urlretrieve(LABELS_URL, labels_path)
        rows = load_jsonl(labels_path)

    tasks = load_jsonl(args.tasks)
    rows_by_id = {row["id"]: row for row in rows}
    missing = [
        Path(task["image"]).stem
        for task in tasks
        if Path(task["image"]).stem not in rows_by_id
    ]
    if missing:
        raise SystemExit(f"selected image ids missing upstream: {missing}")

    u1 = [row for row in rows if row.get("printer") == "snapmaker-u1"]
    other = [row for row in rows if row.get("printer") != "snapmaker-u1"]
    fail_a = [row for row in u1 if row.get("group") == "u1-fail-a"]
    fail_b = [row for row in u1 if row.get("group") == "u1-fail-b"]
    selection = selected_stats(tasks, rows_by_id)

    audit = {
        "upstream": f"{UPSTREAM}@{REVISION}",
        "total_rows": len(rows),
        "printer_counts": counter(rows, "printer"),
        "u1": {
            "rows": len(u1),
            "groups": len({row.get("group") for row in u1}),
            "labels": counter(u1, "label"),
            "failure_types": failure_counter(u1),
            "review_verdicts": counter(u1, "review_verdict"),
            "fail_a_rows": len(fail_a),
            "fail_b_rows": len(fail_b),
        },
        "other": {
            "rows": len(other),
            "groups": len({row.get("group") for row in other}),
            "labels": counter(other, "label"),
            "failure_types": failure_counter(other),
            "review_verdicts": counter(other, "review_verdict"),
        },
        "selection": selection,
    }

    lines = [
        "# Upstream dataset coverage audit",
        "",
        f"Source: `{audit['upstream']}`. This audit downloads only the roughly 1 MiB label-metadata JSONL, analyzes it in a temporary directory, and does not commit or retain the metadata cache.",
        "",
        "## What the upstream pool contains",
        "",
        f"- total rows: **{len(rows)}** across U1 and non-U1 sources;",
        f"- Snapmaker U1 rows: **{len(u1)}** across **{audit['u1']['groups']} groups**;",
        f"- non-U1/SKZ rows: **{len(other)}** across **{audit['other']['groups']} groups**;",
        f"- selected pilot rows: **{selection['rows']}** across **{selection['groups']} groups**.",
        "",
        "### U1 upstream labels",
        "",
        "| label | rows |",
        "| --- | ---: |",
    ]
    for key, value in sorted(audit["u1"]["labels"].items()):
        lines.append(f"| {key} | {value} |")
    lines.extend(
        [
            "",
            "### Non-U1/SKZ upstream labels",
            "",
            "| label | rows |",
            "| --- | ---: |",
        ]
    )
    for key, value in sorted(audit["other"]["labels"].items()):
        lines.append(f"| {key} | {value} |")
    lines.extend(
        [
            "",
            "## Coverage consequence",
            "",
            "- The U1 upstream pool is large but overwhelmingly healthy/time-lapse material: 421 of 435 U1 rows are labeled healthy, 7 are empty-bed idle frames, and 7 are uncertain. It does **not** contain independently verified, diverse U1 failure events.",
            "- The only U1 failure-like group with multiple candidates is `u1-fail-a` (6 rows). Four were selected and audited as print-kill spaghetti. The other two (`8d0d738bdf01924a`, `cc7407c00ae00b5b`) were visually inspected and omitted because they are near-duplicate frames of the same physical event; adding them would increase row count without increasing event diversity. The single `u1-fail-b` candidate (`411468eb8480445f`) remains visually unsupported/uncertain and was not selected.",
            "- Adding more of the abundant healthy U1 rows would mostly inflate clean-negative accuracy. It would not solve the central coverage gap: diverse U1-positive failure events under owner-controlled conditions.",
            "- The non-U1/SKZ pool supplies defect diversity only for spaghetti and a small amount of underextrusion. It has no usable cosmetic-stringing class in the current seed, no U1 camera geometry, and no four-toolhead telemetry.",
            "- Therefore the pilot can demonstrate evaluation infrastructure and label/error analysis, but it cannot honestly claim broad U1 defect recognition. That gap is a concrete justification for U1 Hardware Sponsorship rather than a weakness to hide.",
            "",
            "## Structured counts",
            "",
            "See `UPSTREAM_COVERAGE_AUDIT.json` for machine-readable counts.",
            "",
        ]
    )

    out = Path(args.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text("\n".join(lines), encoding="utf-8")
    json_path = out.with_suffix(".json")
    json_path.write_text(
        json.dumps(audit, indent=2, sort_keys=True) + "\n", encoding="utf-8"
    )
    print(f"wrote {out}")
    print(f"wrote {json_path}")


if __name__ == "__main__":
    main()
