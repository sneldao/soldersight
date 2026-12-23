#!/usr/bin/env python3
"""U1 hard-negative scenario coverage and error slicing."""

import argparse
import json
from pathlib import Path

from u1_printsight.grader import grade_rows
from u1_printsight.io import load_jsonl

TARGET_SCENARIOS = {
    "ordinary_clean_geometry": "ordinary coherent U1 print geometry",
    "complex_intentional_geometry": "complex but intentional geometry",
    "branching_or_organic_geometry": "branch-like organic geometry that can mimic loose filament",
    "support_or_lattice": "support, lattice, grid, or scaffold-like intentional geometry",
    "thin_or_fine_geometry": "thin/fine intentional features",
    "small_or_thin_geometry": "small parts or thin profiles",
    "multiple_small_parts": "multiple separate small parts on one bed",
    "multicolor_or_material_transition": "multicolor/material changes visible in the print",
    "high_exposure": "bright/overexposed filament or bed region",
    "low_light_or_high_contrast": "dark enclosure or high-contrast lighting",
    "sparse_bed_context": "small object on a large mostly empty bed",
    "overhang_or_bridge_geometry": "overhang/bridge-like intentional geometry",
    "toolchange_or_parking": "normal toolchange, toolhead parking, or nozzle-change moment",
    "prime_tower_or_purge": "prime tower, purge line, or wipe/purge artifact",
    "occlusion_or_motion_blur": "temporary occlusion, motion blur, or obstructed view",
    "positive_uncontrolled_extrusion": "positive uncontrolled extrusion/spaghetti evidence",
}


def rate(num, den):
    return None if den == 0 else num / den


def fmt(value):
    return "n/a" if value is None else f"{value:.3f}"


def model_name(path, rows):
    for row in rows:
        if row.get("model"):
            return row["model"]
    return Path(path).stem


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--tasks", required=True)
    parser.add_argument("--annotations", required=True)
    parser.add_argument("--predictions", nargs="+", required=True)
    parser.add_argument("--out", required=True)
    args = parser.parse_args()

    tasks_all = load_jsonl(args.tasks)
    tasks = [
        task for task in tasks_all if task.get("telemetry", {}).get("printer") == "u1"
    ]
    annotations = {row["task_id"]: row for row in load_jsonl(args.annotations)}
    missing = [task["task_id"] for task in tasks if task["task_id"] not in annotations]
    if missing:
        raise SystemExit(f"missing scenario annotations for U1 tasks: {missing}")

    graded_models = {}
    for pred_path in args.predictions:
        pred_rows = load_jsonl(pred_path)
        name = model_name(pred_path, pred_rows)
        rows = grade_rows(tasks_all, pred_rows)["rows"]
        valid = {
            row["task_id"]: row
            for row in rows
            if not row.get("invalid") and row["task_id"] in annotations
        }
        graded_models[name] = valid

    coverage = {}
    for scenario, description in TARGET_SCENARIOS.items():
        tagged = [
            task
            for task in tasks
            if scenario in annotations[task["task_id"]].get("scenario_tags", [])
        ]
        groups = sorted({task.get("group_id") or task["task_id"] for task in tagged})
        clean = [
            task for task in tagged if task["ground_truth"]["defect_type"] == "none"
        ]
        positives = [
            task for task in tagged if task["ground_truth"]["defect_type"] != "none"
        ]
        item = {
            "description": description,
            "n_tasks": len(tagged),
            "n_clean": len(clean),
            "n_positive": len(positives),
            "n_groups": len(groups),
            "groups": groups,
            "coverage_status": "covered"
            if len(groups) >= 2 and len(tagged) >= 2
            else "thin"
            if tagged
            else "absent",
        }
        for model, rows in graded_models.items():
            scenario_rows = [
                rows[task["task_id"]] for task in tagged if task["task_id"] in rows
            ]
            negative_rows = [row for row in scenario_rows if not row["truth_positive"]]
            positive_rows = [row for row in scenario_rows if row["truth_positive"]]
            kill_rows = [
                row
                for row in scenario_rows
                if row["ground_truth"]["severity"] == "print_kill"
            ]
            if scenario_rows:
                item.setdefault("models", {})[model] = {
                    "n_scored": len(scenario_rows),
                    "false_alarms": sum(row["false_alarm"] for row in negative_rows),
                    "false_alarm_rate": rate(
                        sum(row["false_alarm"] for row in negative_rows),
                        len(negative_rows),
                    ),
                    "missed_defects": sum(
                        row["missed_defect"] for row in positive_rows
                    ),
                    "missed_print_kills": sum(
                        row["missed_print_kill"] for row in kill_rows
                    ),
                    "exact_accuracy": rate(
                        sum(row["exact_correct"] for row in scenario_rows),
                        len(scenario_rows),
                    ),
                }
        coverage[scenario] = item

    absent = [
        key for key, item in coverage.items() if item["coverage_status"] == "absent"
    ]
    thin = [key for key, item in coverage.items() if item["coverage_status"] == "thin"]
    hard_negative_rows = [
        task for task in tasks if annotations[task["task_id"]].get("hard_negative")
    ]
    hard_negative_summary = {}
    for model, rows in graded_models.items():
        selected = [
            rows[task["task_id"]]
            for task in hard_negative_rows
            if task["task_id"] in rows
        ]
        negatives = [row for row in selected if not row["truth_positive"]]
        hard_negative_summary[model] = {
            "n_hard_negative_tasks": len(selected),
            "false_alarms": sum(row["false_alarm"] for row in negatives),
            "false_alarm_rate": rate(
                sum(row["false_alarm"] for row in negatives), len(negatives)
            ),
            "exact_accuracy": rate(
                sum(row["exact_correct"] for row in selected), len(selected)
            ),
        }

    analysis = {
        "n_u1_tasks": len(tasks),
        "n_u1_groups": len({task.get("group_id") or task["task_id"] for task in tasks}),
        "n_hard_negative_tasks": len(hard_negative_rows),
        "absent_scenarios": absent,
        "thin_scenarios": thin,
        "hard_negative_summary": hard_negative_summary,
        "coverage": coverage,
    }

    out = Path(args.out)
    out.mkdir(parents=True, exist_ok=True)
    (out / "u1_scenario_analysis.json").write_text(
        json.dumps(analysis, indent=2, sort_keys=True) + "\n", encoding="utf-8"
    )

    lines = [
        "# U1 hard-negative scenario analysis",
        "",
        "This slice asks the sponsor-relevant negative question: can a detector avoid false alarms on normal but visually confusing U1 geometry and lighting? Scenario tags are manually curated pilot annotations in `tasks/seed/scenario_annotations.jsonl`; tags may overlap.",
        "",
        f"U1 coverage: **{analysis['n_u1_tasks']} tasks / {analysis['n_u1_groups']} source groups**, of which **{analysis['n_hard_negative_tasks']}** are tagged as clean hard negatives.",
        "",
        "## Hard-negative operating points",
        "",
        "| model | clean hard-negative tasks | false alarms | false-alarm rate | exact accuracy |",
        "| --- | ---: | ---: | ---: | ---: |",
    ]
    for model, row in sorted(hard_negative_summary.items()):
        lines.append(
            f"| {model} | {row['n_hard_negative_tasks']} | {row['false_alarms']} | {fmt(row['false_alarm_rate'])} | {fmt(row['exact_accuracy'])} |"
        )
    lines.extend(
        [
            "",
            "## Scenario coverage matrix",
            "",
            "| scenario | meaning | status | tasks | clean | positive | groups | model slices |",
            "| --- | --- | --- | ---: | ---: | ---: | ---: | --- |",
        ]
    )
    for scenario in sorted(
        coverage, key=lambda key: (coverage[key]["coverage_status"], key)
    ):
        item = coverage[scenario]
        model_bits = []
        for model, stats in sorted(item.get("models", {}).items()):
            short = (
                "Nemotron"
                if "Nemotron" in model
                else "GLM"
                if "GLM" in model
                else model
            )
            model_bits.append(
                f"{short}: FA {stats['false_alarms']}, exact {fmt(stats['exact_accuracy'])}"
            )
        lines.append(
            f"| `{scenario}` | {item['description']} | {item['coverage_status']} | {item['n_tasks']} | {item['n_clean']} | {item['n_positive']} | {item['n_groups']} | {'; '.join(model_bits) if model_bits else 'n/a'} |"
        )
    lines.extend(["", "## Explicitly absent or thin U1 scenarios", ""])
    if absent:
        lines.append(
            "Absent in the current pilot: "
            + ", ".join(f"`{key}`" for key in absent)
            + "."
        )
    if thin:
        lines.append("Thin coverage: " + ", ".join(f"`{key}`" for key in thin) + ".")
    lines.extend(
        [
            "",
            "The absent rows are decision-relevant: public U1 frames in this seed do **not** establish false-alarm behavior during normal toolchanges, parking, prime-tower/purge events, or temporary occlusion/motion blur. Those are explicit owner-controlled hardware-validation targets rather than results.",
            "",
            "## Notable frozen evidence",
            "",
            "- GLM's only U1 false alarm in the frozen pilot is `seed-u1-32e4cbf4`, tagged `high_exposure` / `low_light_or_high_contrast`; it called benign visual texture `stringing` with 0.55 confidence.",
            "- Nemotron's U1 miss is `seed-u1-ce783d8a`, tagged `positive_uncontrolled_extrusion`; it under-read a lighter temporal frame of the same spaghetti event as cosmetic stringing/continue.",
            "- Neither result proves scenario-level performance. They demonstrate why scenario tags must be first-class benchmark metadata.",
        ]
    )
    md = out / "u1_scenario_analysis.md"
    md.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"wrote {md}")
    print(f"wrote {out / 'u1_scenario_analysis.json'}")


if __name__ == "__main__":
    main()
