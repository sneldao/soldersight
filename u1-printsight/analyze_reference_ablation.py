#!/usr/bin/env python3
"""Compare reference-conditioned and reference-stripped prediction ledgers."""

import argparse
import json
from pathlib import Path

from u1_printsight.grader import grade_rows
from u1_printsight.io import load_jsonl


def rate(num, den):
    return None if den == 0 else num / den


def fmt(value):
    return "n/a" if value is None else f"{value:.3f}"


def model_name(path, rows):
    for row in rows:
        if row.get("model"):
            return row["model"]
    return Path(path).stem


def valid_by_task(tasks, rows):
    return {
        row["task_id"]: row
        for row in grade_rows(tasks, rows)["rows"]
        if not row.get("invalid")
    }


def summarize(rows):
    positives = [row for row in rows if row["truth_positive"]]
    kills = [row for row in rows if row["ground_truth"]["severity"] == "print_kill"]
    return {
        "n": len(rows),
        "exact_accuracy": rate(sum(r["exact_correct"] for r in rows), len(rows)),
        "defect_detection_recall": rate(
            sum(r["pred_positive"] for r in positives), len(positives)
        ),
        "print_kill_action_recall": rate(
            sum(not r["missed_print_kill"] for r in kills), len(kills)
        ),
        "mean_confidence": rate(sum(r["confidence"] for r in rows), len(rows)),
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--tasks", required=True)
    parser.add_argument("--reference-predictions", required=True)
    parser.add_argument("--stripped-predictions", required=True)
    parser.add_argument("--out", required=True)
    args = parser.parse_args()

    all_tasks = load_jsonl(args.tasks)
    pair_ids = {
        task["task_id"]
        for task in all_tasks
        if task.get("modality") == "frame_pair" and task.get("reference_image")
    }
    if not pair_ids:
        raise SystemExit("no frame_pair tasks with reference images found")
    ref_rows_raw = load_jsonl(args.reference_predictions)
    strip_rows_raw = load_jsonl(args.stripped_predictions)
    ref_model = model_name(args.reference_predictions, ref_rows_raw)
    strip_model = model_name(args.stripped_predictions, strip_rows_raw)
    if ref_model != strip_model:
        raise SystemExit(f"model mismatch: {ref_model} vs {strip_model}")

    ref = valid_by_task(all_tasks, ref_rows_raw)
    strip = valid_by_task(all_tasks, strip_rows_raw)
    common = sorted(pair_ids & set(ref) & set(strip))
    missing = {
        "reference_arm_missing": sorted(pair_ids - set(ref)),
        "stripped_arm_missing": sorted(pair_ids - set(strip)),
    }
    ref_rows = [ref[task_id] for task_id in common]
    strip_rows = [strip[task_id] for task_id in common]
    summary = {
        "model": ref_model,
        "n_frame_pair_tasks": len(pair_ids),
        "n_common_scored": len(common),
        "reference_arm": summarize(ref_rows),
        "stripped_arm": summarize(strip_rows),
        "per_task": [],
        **missing,
    }
    for task_id in common:
        a = ref[task_id]
        b = strip[task_id]
        summary["per_task"].append(
            {
                "task_id": task_id,
                "truth": a["ground_truth"],
                "reference_prediction": {
                    key: a["prediction"].get(key)
                    for key in (
                        "defect_type",
                        "severity",
                        "action",
                        "confidence",
                        "evidence",
                    )
                },
                "stripped_prediction": {
                    key: b["prediction"].get(key)
                    for key in (
                        "defect_type",
                        "severity",
                        "action",
                        "confidence",
                        "evidence",
                    )
                },
                "reference_exact": a["exact_correct"],
                "stripped_exact": b["exact_correct"],
                "reference_missed_print_kill": a["missed_print_kill"],
                "stripped_missed_print_kill": b["missed_print_kill"],
            }
        )

    out = Path(args.out)
    out.mkdir(parents=True, exist_ok=True)
    (out / f"reference_ablation_{ref_model.replace('/', '_')}.json").write_text(
        json.dumps(summary, indent=2, sort_keys=True) + "\n", encoding="utf-8"
    )
    lines = [
        "# Reference-frame ablation",
        "",
        f"Model: `{ref_model}`. Comparison is restricted to {len(common)} scored frame-pair tasks present in both arms.",
        "",
        "| arm | n | exact accuracy | defect recall | print-kill action recall | mean confidence |",
        "| --- | ---: | ---: | ---: | ---: | ---: |",
    ]
    for label, key in (
        ("reference-conditioned", "reference_arm"),
        ("reference-stripped", "stripped_arm"),
    ):
        row = summary[key]
        lines.append(
            f"| {label} | {row['n']} | {fmt(row['exact_accuracy'])} | {fmt(row['defect_detection_recall'])} | {fmt(row['print_kill_action_recall'])} | {fmt(row['mean_confidence'])} |"
        )
    lines.extend(
        [
            "",
            "## Per-task comparison",
            "",
            "| task | truth defect/severity/action | reference arm | stripped arm | exact ref/strip |",
            "| --- | --- | --- | --- | --- |",
        ]
    )
    for row in summary["per_task"]:
        truth = row["truth"]
        rp = row["reference_prediction"]
        sp = row["stripped_prediction"]
        lines.append(
            f"| {row['task_id']} | {truth['defect_type']}/{truth['severity']}/{truth['action']} | {rp['defect_type']}/{rp['severity']}/{rp['action']} ({rp['confidence']}) | {sp['defect_type']}/{sp['severity']}/{sp['action']} ({sp['confidence']}) | {row['reference_exact']}/{row['stripped_exact']} |"
        )
    lines.extend(
        [
            "",
            "Interpretation boundary: the current seed's references are failure-progression references, not guaranteed clean templates. Even a positive result here would not measure the value of a clean known-good reference template; it only measures whether earlier frames help under the present schema.",
        ]
    )
    md = out / f"reference_ablation_{ref_model.replace('/', '_')}.md"
    md.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"wrote {md}")
    print(
        f"wrote {out / ('reference_ablation_' + ref_model.replace('/', '_') + '.json')}"
    )


if __name__ == "__main__":
    main()
