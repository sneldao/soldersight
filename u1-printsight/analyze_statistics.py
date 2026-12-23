#!/usr/bin/env python3
"""Group-aware uncertainty analysis for U1 PrintSight prediction ledgers.

The primary intervals are deterministic cluster bootstrap intervals over source
groups. Row-level Wilson intervals are included as descriptive naive intervals;
they understate uncertainty when several frames come from one physical print.
"""

import argparse
import json
import random
from collections import defaultdict
from pathlib import Path

from u1_printsight.grader import grade_rows
from u1_printsight.io import load_jsonl


def rate(num, den):
    return None if den == 0 else num / den


def percentile(values, q):
    if not values:
        return None
    ordered = sorted(values)
    pos = (len(ordered) - 1) * q
    lo = int(pos)
    hi = min(lo + 1, len(ordered) - 1)
    frac = pos - lo
    return ordered[lo] * (1 - frac) + ordered[hi] * frac


def rounded(value, digits=3):
    return None if value is None else round(value, digits)


def row_summary(rows):
    valid = [row for row in rows if not row.get("invalid")]
    positives = [row for row in valid if row["truth_positive"]]
    negatives = [row for row in valid if not row["truth_positive"]]
    print_kills = [
        row for row in valid if row["ground_truth"]["severity"] == "print_kill"
    ]
    by_group = defaultdict(list)
    for row in valid:
        by_group[row["_group"]].append(row)
    group_exact = [
        rate(sum(item["exact_correct"] for item in group), len(group))
        for group in by_group.values()
    ]
    return {
        "n": len(valid),
        "exact_accuracy": rate(sum(r["exact_correct"] for r in valid), len(valid)),
        "false_alarm_rate": rate(
            sum(r["false_alarm"] for r in negatives), len(negatives)
        ),
        "missed_defect_rate": rate(
            sum(r["missed_defect"] for r in positives), len(positives)
        ),
        "missed_print_kill_rate": rate(
            sum(r["missed_print_kill"] for r in print_kills), len(print_kills)
        ),
        "group_macro_exact_accuracy": rate(sum(group_exact), len(group_exact)),
    }


def attach_groups(rows, tasks):
    group_by_task = {
        task["task_id"]: task.get("group_id") or task["task_id"] for task in tasks
    }
    for row in rows:
        row["_group"] = group_by_task.get(row["task_id"], row["task_id"])
    return rows


def group_rows(rows):
    grouped = defaultdict(list)
    for row in rows:
        if not row.get("invalid"):
            grouped[row["_group"]].append(row)
    return dict(grouped)


def bootstrap_model(rows, iterations, seed):
    grouped = group_rows(rows)
    groups = sorted(grouped)
    rng = random.Random(seed)
    keys = [
        "exact_accuracy",
        "false_alarm_rate",
        "missed_defect_rate",
        "missed_print_kill_rate",
        "group_macro_exact_accuracy",
    ]
    samples = {key: [] for key in keys}
    for _ in range(iterations):
        chosen = [groups[rng.randrange(len(groups))] for _ in groups]
        resampled = [row for group in chosen for row in grouped[group]]
        summary = row_summary(resampled)
        for key in keys:
            if summary[key] is not None:
                samples[key].append(summary[key])
    intervals = {}
    for key, values in samples.items():
        intervals[key] = {
            "ci95_low": rounded(percentile(values, 0.025)),
            "ci95_high": rounded(percentile(values, 0.975)),
            "bootstrap_mean": rounded(sum(values) / len(values) if values else None),
            "n_bootstraps": len(values),
        }
    return intervals


def wilson_interval(successes, n, z=1.959963984540054):
    if n == 0:
        return {"low": None, "high": None}
    p = successes / n
    denom = 1 + z * z / n
    center = (p + z * z / (2 * n)) / denom
    margin = z * ((p * (1 - p) / n + z * z / (4 * n * n)) ** 0.5) / denom
    return {"low": round(center - margin, 3), "high": round(center + margin, 3)}


def naive_intervals(rows):
    valid = [row for row in rows if not row.get("invalid")]
    positives = [row for row in valid if row["truth_positive"]]
    negatives = [row for row in valid if not row["truth_positive"]]
    print_kills = [
        row for row in valid if row["ground_truth"]["severity"] == "print_kill"
    ]
    specs = {
        "exact_accuracy": (sum(r["exact_correct"] for r in valid), len(valid)),
        "false_alarm_rate": (sum(r["false_alarm"] for r in negatives), len(negatives)),
        "missed_defect_rate": (
            sum(r["missed_defect"] for r in positives),
            len(positives),
        ),
        "missed_print_kill_rate": (
            sum(r["missed_print_kill"] for r in print_kills),
            len(print_kills),
        ),
    }
    return {
        key: {"successes": successes, "n": n, **wilson_interval(successes, n)}
        for key, (successes, n) in specs.items()
    }


def paired_bootstrap(rows_a, rows_b, iterations, seed):
    valid_a = {row["task_id"]: row for row in rows_a if not row.get("invalid")}
    valid_b = {row["task_id"]: row for row in rows_b if not row.get("invalid")}
    common_ids = sorted(set(valid_a) & set(valid_b))
    if not common_ids:
        return None
    a_common = [valid_a[task_id] for task_id in common_ids]
    b_common = [valid_b[task_id] for task_id in common_ids]
    groups = sorted({row["_group"] for row in a_common})
    grouped_a = group_rows(a_common)
    grouped_b = group_rows(b_common)
    rng = random.Random(seed)
    keys = [
        "exact_accuracy",
        "false_alarm_rate",
        "missed_defect_rate",
        "missed_print_kill_rate",
        "group_macro_exact_accuracy",
    ]
    diffs = {key: [] for key in keys}
    for _ in range(iterations):
        chosen = [groups[rng.randrange(len(groups))] for _ in groups]
        sample_a = [row for group in chosen for row in grouped_a.get(group, [])]
        sample_b = [row for group in chosen for row in grouped_b.get(group, [])]
        sum_a = row_summary(sample_a)
        sum_b = row_summary(sample_b)
        for key in keys:
            if sum_a[key] is not None and sum_b[key] is not None:
                diffs[key].append(sum_a[key] - sum_b[key])
    base_a = row_summary(a_common)
    base_b = row_summary(b_common)
    result = {"n_common_tasks": len(common_ids), "metrics": {}}
    for key, values in diffs.items():
        observed = (
            None
            if base_a[key] is None or base_b[key] is None
            else base_a[key] - base_b[key]
        )
        if values:
            le = sum(value <= 0 for value in values) / len(values)
            ge = sum(value >= 0 for value in values) / len(values)
            empirical_p = min(1.0, 2 * min(le, ge))
        else:
            empirical_p = None
        result["metrics"][key] = {
            "observed_difference": rounded(observed),
            "ci95_low": rounded(percentile(values, 0.025)),
            "ci95_high": rounded(percentile(values, 0.975)),
            "empirical_two_sided_p": rounded(empirical_p),
            "n_bootstraps": len(values),
        }
    return result


def fmt(value):
    return "n/a" if value is None else f"{value:.3f}"


def write_markdown(analysis, path):
    lines = [
        "# Group-aware statistical analysis",
        "",
        "Primary uncertainty intervals use deterministic cluster bootstrap resampling over source groups. This is the right unit because several frames can come from one physical print or event. Row-level Wilson intervals are included only as naive descriptive intervals; they do not account for within-group correlation.",
        "",
        f"Bootstrap iterations: **{analysis['iterations']}**; seed: **{analysis['seed']}**.",
        "",
        "## Point estimates and group-cluster intervals",
        "",
        "| model | metric | estimate | cluster bootstrap 95% CI | naive Wilson 95% CI | Wilson n |",
        "| --- | --- | ---: | --- | --- | ---: |",
    ]
    metric_labels = [
        ("exact_accuracy", "exact accuracy"),
        ("false_alarm_rate", "false-alarm rate"),
        ("missed_defect_rate", "missed-defect rate"),
        ("missed_print_kill_rate", "missed print-kill rate"),
        ("group_macro_exact_accuracy", "group-macro exact"),
    ]
    for model, item in sorted(analysis["models"].items()):
        for key, label in metric_labels:
            boot = item["cluster_bootstrap"].get(key, {})
            naive = item["naive_wilson"].get(key, {})
            naive_txt = (
                "n/a"
                if not naive or naive.get("low") is None
                else f"{naive['low']:.3f}–{naive['high']:.3f}"
            )
            lines.append(
                f"| {model} | {label} | {fmt(item['point'].get(key))} | {fmt(boot.get('ci95_low'))}–{fmt(boot.get('ci95_high'))} | {naive_txt} | {naive.get('n', 'n/a')} |"
            )
    lines.extend(["", "## Paired model comparisons", ""])
    if not analysis.get("paired_comparisons"):
        lines.append("No pair with common valid tasks was available.")
    else:
        lines.extend(
            [
                "Differences are first model minus second model, bootstrapped over the same resampled source groups for both models. Positive exact-accuracy differences favor the first model; positive false-alarm or missed-rate differences mean the first model is worse on that harm metric.",
                "",
                "| comparison | metric | observed difference | cluster bootstrap 95% CI | empirical two-sided p |",
                "| --- | --- | ---: | --- | ---: |",
            ]
        )
        for pair in analysis["paired_comparisons"]:
            for key, label in metric_labels:
                row = pair["metrics"][key]
                lines.append(
                    f"| {pair['first']} − {pair['second']} | {label} | {fmt(row['observed_difference'])} | {fmt(row['ci95_low'])}–{fmt(row['ci95_high'])} | {fmt(row['empirical_two_sided_p'])} |"
                )
    lines.extend(
        [
            "",
            "## Interpretation boundary",
            "",
            "These intervals quantify sampling uncertainty conditional on this small, convenience-licensed seed and its current labels. They do not correct label noise, selection bias, camera-domain bias, or the fact that all U1 positives come from one physical event. A label audit can change the labels themselves; this analysis says nothing about the probability of such corrections.",
            "",
            "A bootstrap percentile interval of 0.000–0.000 for a zero-numerator rate is degenerate: it means no failures occurred in the observed/resampled rows, not that the true risk is zero. The naive Wilson upper bound is shown as a minimum descriptive upper scale, but even it ignores group correlation.",
        ]
    )
    Path(path).write_text("\n".join(lines) + "\n", encoding="utf-8")


def model_name(path, rows):
    for row in rows:
        if row.get("model"):
            return row["model"]
    return Path(path).stem


def stable_input_path(path):
    """Display repository-relative package paths without depending on cwd."""
    candidate = Path(path)
    if candidate.exists():
        candidate = candidate.resolve()
    parts = candidate.parts
    if "u1-printsight" in parts:
        return str(Path(*parts[parts.index("u1-printsight") :]))
    return str(path)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--tasks", required=True)
    parser.add_argument("--predictions", nargs="+", required=True)
    parser.add_argument("--out", required=True, help="output directory")
    parser.add_argument("--iterations", type=int, default=2000)
    parser.add_argument("--seed", type=int, default=20261215)
    args = parser.parse_args()

    tasks = load_jsonl(args.tasks)
    out = Path(args.out)
    out.mkdir(parents=True, exist_ok=True)
    models = {}
    raw_rows = {}
    for index, pred_path in enumerate(args.predictions):
        rows = attach_groups(load_jsonl(pred_path), tasks)
        name = model_name(pred_path, rows)
        graded = grade_rows(tasks, rows)
        # grade_rows copies valid row details into new dictionaries; attach group IDs there.
        graded_rows = attach_groups(graded["rows"], tasks)
        summary = row_summary(graded_rows)
        models[name] = {
            "point": {key: rounded(value) for key, value in summary.items()},
            "cluster_bootstrap": bootstrap_model(
                graded_rows, args.iterations, args.seed + index * 1009
            ),
            "naive_wilson": naive_intervals(graded_rows),
        }
        raw_rows[name] = graded_rows

    comparisons = []
    names = sorted(models)
    for i, first in enumerate(names):
        for second in names[i + 1 :]:
            pair = paired_bootstrap(
                raw_rows[first], raw_rows[second], args.iterations, args.seed + 7001 + i
            )
            if pair:
                pair.update({"first": first, "second": second})
                comparisons.append(pair)

    analysis = {
        "tasks": stable_input_path(args.tasks),
        "iterations": args.iterations,
        "seed": args.seed,
        "models": models,
        "paired_comparisons": comparisons,
    }
    json_path = out / "statistical_analysis.json"
    md_path = out / "statistical_analysis.md"
    json_path.write_text(
        json.dumps(analysis, indent=2, sort_keys=True) + "\n", encoding="utf-8"
    )
    write_markdown(analysis, md_path)
    print(f"wrote {md_path}")
    print(f"wrote {json_path}")


if __name__ == "__main__":
    main()
