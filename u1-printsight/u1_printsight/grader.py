"""Deterministic grader for U1 PrintSight Eval."""

import json
from pathlib import Path

from .io import load_jsonl
from .schema import consistency_errors, validate_prediction


def _round(value):
    return None if value is None else round(value, 3)


def _rate(numerator, denominator):
    if denominator == 0:
        return None
    return numerator / denominator


def _percentile(values, percentile):
    if not values:
        return None
    ordered = sorted(values)
    if len(ordered) == 1:
        return ordered[0]
    position = (len(ordered) - 1) * percentile
    lower = int(position)
    upper = min(lower + 1, len(ordered) - 1)
    fraction = position - lower
    return ordered[lower] * (1 - fraction) + ordered[upper] * fraction


def _numeric_prediction_field(rows, key):
    values = []
    for row in rows:
        value = row["prediction"].get(key)
        if isinstance(value, (int, float)) and not isinstance(value, bool):
            values.append(float(value))
    return values


def grade_rows(tasks, prediction_rows):
    """Grade prediction rows against task rows.

    Returns a metrics dictionary. This function is intentionally small enough to
    audit; there is no learned judge or hidden scoring state.
    """
    task_by_id = {task["task_id"]: task for task in tasks}
    rows = []
    missing_tasks = []
    seen = set()

    for pred in prediction_rows:
        task_id = pred.get("task_id")
        if task_id in seen:
            # Deterministic duplicate handling: later rows do not silently replace
            # the first scored output.
            rows.append(
                {
                    "task_id": task_id,
                    "invalid": True,
                    "invalid_reason": "duplicate prediction",
                }
            )
            continue
        seen.add(task_id)
        task = task_by_id.get(task_id)
        if task is None:
            missing_tasks.append(task_id)
            rows.append(
                {
                    "task_id": task_id,
                    "invalid": True,
                    "invalid_reason": "unknown task_id",
                }
            )
            continue

        structural_errors = validate_prediction(pred)
        if structural_errors:
            rows.append(
                {
                    "task_id": task_id,
                    "invalid": True,
                    "invalid_reason": "; ".join(structural_errors),
                    "ground_truth": task["ground_truth"],
                }
            )
            continue

        truth = task["ground_truth"]
        policy_errors = consistency_errors(pred)
        truth_positive = truth["defect_type"] != "none"
        pred_positive = pred["defect_type"] not in {"none", "indeterminate"}
        clean_false_alarm = (not truth_positive) and (
            pred_positive or pred["action"] != "continue"
        )
        missed_print_kill = truth["severity"] == "print_kill" and (
            pred["defect_type"] == "none" or pred["action"] != "pause_recommended"
        )
        exact_correct = (
            pred["defect_type"] == truth["defect_type"]
            and pred["severity"] == truth["severity"]
            and pred["action"] == truth["action"]
        )
        rows.append(
            {
                "task_id": task_id,
                "invalid": False,
                "prediction": pred,
                "ground_truth": truth,
                "type_correct": pred["defect_type"] == truth["defect_type"],
                "severity_correct": pred["severity"] == truth["severity"],
                "action_correct": pred["action"] == truth["action"],
                "exact_correct": exact_correct,
                "truth_positive": truth_positive,
                "pred_positive": pred_positive,
                "false_alarm": clean_false_alarm,
                "missed_defect": truth_positive and not pred_positive,
                "missed_print_kill": missed_print_kill,
                "indeterminate": pred["defect_type"] == "indeterminate",
                "consistent": not policy_errors,
                "consistency_errors": policy_errors,
                "confidence": float(pred["confidence"]),
            }
        )

    valid = [row for row in rows if not row.get("invalid")]
    invalid = [row for row in rows if row.get("invalid")]
    positives = [row for row in valid if row["truth_positive"]]
    negatives = [row for row in valid if not row["truth_positive"]]
    print_kills = [
        row for row in valid if row["ground_truth"]["severity"] == "print_kill"
    ]
    tp = sum(row["pred_positive"] for row in positives)
    fp = sum(row["pred_positive"] for row in negatives)
    tpr = _rate(tp, len(positives))
    fpr = _rate(fp, len(negatives))
    correct_conf = [row["confidence"] for row in valid if row["exact_correct"]]
    wrong_conf = [row["confidence"] for row in valid if not row["exact_correct"]]
    latencies = _numeric_prediction_field(valid, "latency_ms")
    costs = _numeric_prediction_field(valid, "cost_usd")

    by_class = {}
    for defect_type in sorted({row["ground_truth"]["defect_type"] for row in valid}):
        class_rows = [
            row for row in valid if row["ground_truth"]["defect_type"] == defect_type
        ]
        by_class[defect_type] = {
            "n": len(class_rows),
            "defect_type_accuracy": _round(
                _rate(sum(r["type_correct"] for r in class_rows), len(class_rows))
            ),
            "exact_accuracy": _round(
                _rate(sum(r["exact_correct"] for r in class_rows), len(class_rows))
            ),
        }

    by_printer = {}
    task_printer = {
        task["task_id"]: task.get("telemetry", {}).get("printer", "unknown")
        for task in tasks
    }
    for printer in sorted(
        {task_printer.get(row["task_id"], "unknown") for row in valid}
    ):
        printer_rows = [
            row
            for row in valid
            if task_printer.get(row["task_id"], "unknown") == printer
        ]
        positives_p = [row for row in printer_rows if row["truth_positive"]]
        negatives_p = [row for row in printer_rows if not row["truth_positive"]]
        by_printer[printer] = {
            "n": len(printer_rows),
            "exact_accuracy": _round(
                _rate(sum(r["exact_correct"] for r in printer_rows), len(printer_rows))
            ),
            "missed_defect_rate": _round(
                _rate(sum(r["missed_defect"] for r in positives_p), len(positives_p))
            ),
            "false_alarm_rate": _round(
                _rate(sum(r["false_alarm"] for r in negatives_p), len(negatives_p))
            ),
        }

    by_modality = {}
    task_modality = {task["task_id"]: task.get("modality", "unknown") for task in tasks}
    for modality in sorted(
        {task_modality.get(row["task_id"], "unknown") for row in valid}
    ):
        modality_rows = [
            row
            for row in valid
            if task_modality.get(row["task_id"], "unknown") == modality
        ]
        positives_m = [row for row in modality_rows if row["truth_positive"]]
        negatives_m = [row for row in modality_rows if not row["truth_positive"]]
        by_modality[modality] = {
            "n": len(modality_rows),
            "exact_accuracy": _round(
                _rate(
                    sum(r["exact_correct"] for r in modality_rows), len(modality_rows)
                )
            ),
            "missed_defect_rate": _round(
                _rate(sum(r["missed_defect"] for r in positives_m), len(positives_m))
            ),
            "false_alarm_rate": _round(
                _rate(sum(r["false_alarm"] for r in negatives_m), len(negatives_m))
            ),
        }

    task_group = {
        task["task_id"]: task.get("group_id") or task["task_id"] for task in tasks
    }
    rows_by_group = {}
    for row in valid:
        rows_by_group.setdefault(
            task_group.get(row["task_id"], row["task_id"]), []
        ).append(row)
    group_exact_means = [
        _rate(sum(r["exact_correct"] for r in group_rows), len(group_rows))
        for group_rows in rows_by_group.values()
    ]
    defect_confusion = {}
    action_confusion = {}
    for row in valid:
        truth_type = row["ground_truth"]["defect_type"]
        pred_type = row["prediction"]["defect_type"]
        defect_confusion.setdefault(truth_type, {})
        defect_confusion[truth_type][pred_type] = (
            defect_confusion[truth_type].get(pred_type, 0) + 1
        )
        truth_action = row["ground_truth"]["action"]
        pred_action = row["prediction"]["action"]
        action_confusion.setdefault(truth_action, {})
        action_confusion[truth_action][pred_action] = (
            action_confusion[truth_action].get(pred_action, 0) + 1
        )
    group_metrics = {
        "n_groups_scored": len(rows_by_group),
        "macro_exact_accuracy": _round(
            _rate(sum(group_exact_means), len(group_exact_means))
        ),
        "all_rows_exact_rate": _round(
            _rate(
                sum(
                    all(r["exact_correct"] for r in group_rows)
                    for group_rows in rows_by_group.values()
                ),
                len(rows_by_group),
            )
        ),
        "largest_group_size": max(
            (len(group_rows) for group_rows in rows_by_group.values()), default=0
        ),
    }

    metrics = {
        "n_predictions": len(rows),
        "n_tasks": len(tasks),
        "n_groups": len({task.get("group_id") or task["task_id"] for task in tasks}),
        "n_scored": len(valid),
        "coverage": _round(_rate(len(valid), len(tasks))),
        "invalid_output_rate": _round(_rate(len(invalid), len(rows))),
        "defect_type_accuracy": _round(
            _rate(sum(r["type_correct"] for r in valid), len(valid))
        ),
        "severity_accuracy": _round(
            _rate(sum(r["severity_correct"] for r in valid), len(valid))
        ),
        "action_accuracy": _round(
            _rate(sum(r["action_correct"] for r in valid), len(valid))
        ),
        "exact_accuracy": _round(
            _rate(sum(r["exact_correct"] for r in valid), len(valid))
        ),
        "missed_defect_rate": _round(
            _rate(sum(r["missed_defect"] for r in positives), len(positives))
        ),
        "false_alarm_rate": _round(
            _rate(sum(r["false_alarm"] for r in negatives), len(negatives))
        ),
        "missed_print_kill_rate": _round(
            _rate(sum(r["missed_print_kill"] for r in print_kills), len(print_kills))
        ),
        "inconsistent_rate": _round(
            _rate(sum(not r["consistent"] for r in valid), len(valid))
        ),
        "indeterminate_rate": _round(
            _rate(sum(r["indeterminate"] for r in valid), len(valid))
        ),
        "clean_indeterminate_rate": _round(
            _rate(sum(r["indeterminate"] for r in negatives), len(negatives))
        ),
        "positive_indeterminate_rate": _round(
            _rate(sum(r["indeterminate"] for r in positives), len(positives))
        ),
        "detection": {
            "n_defective": len(positives),
            "n_clean": len(negatives),
            "tpr": _round(tpr),
            "fpr": _round(fpr),
            "youden_j": _round(None if tpr is None or fpr is None else tpr - fpr),
            "balanced_accuracy": _round(
                None if tpr is None or fpr is None else (tpr + 1 - fpr) / 2
            ),
        },
        "confidence": {
            "mean": _round(_rate(sum(r["confidence"] for r in valid), len(valid))),
            "mean_when_exactly_correct": _round(
                _rate(sum(correct_conf), len(correct_conf))
            ),
            "mean_when_wrong": _round(_rate(sum(wrong_conf), len(wrong_conf))),
        },
        "performance": {
            "latency_rows": len(latencies),
            "mean_latency_ms": _round(_rate(sum(latencies), len(latencies))),
            "p50_latency_ms": _round(_percentile(latencies, 0.5)),
            "p95_latency_ms": _round(_percentile(latencies, 0.95)),
            "cost_rows": len(costs),
            "total_cost_usd": _round(sum(costs) if costs else None),
        },
        "per_defect_type": by_class,
        "per_printer": by_printer,
        "per_modality": by_modality,
        "per_group": group_metrics,
        "defect_type_confusion": defect_confusion,
        "action_confusion": action_confusion,
        "unknown_task_ids": sorted(missing_tasks),
    }
    return {"metrics": metrics, "rows": rows}


def grade_files(tasks_path, prediction_paths):
    tasks = load_jsonl(tasks_path)
    reports = {}
    for path in prediction_paths:
        rows = load_jsonl(path)
        model = None
        for row in rows:
            if isinstance(row, dict) and row.get("model"):
                model = row["model"]
                break
        name = model or Path(path).stem
        reports[name] = grade_rows(tasks, rows)
    return reports


def _slice_fmt(value):
    return "n/a" if value is None else f"{value:.3f}"


def markdown_report(reports):
    lines = [
        "# U1 PrintSight Eval report",
        "",
        "| model | scored | exact acc | type acc | action acc | false alarm | missed defect | missed print-kill | inconsistent | Youden J | mean ms | cost USD |",
        "| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |",
    ]
    for model, report in sorted(reports.items()):
        m = report["metrics"]

        def fmt(key, metrics=m):
            value = metrics.get(key)
            return "n/a" if value is None else f"{value:.3f}"

        det = m["detection"]
        j = det.get("youden_j")
        perf = m.get("performance", {})
        mean_ms = perf.get("mean_latency_ms")
        total_cost = perf.get("total_cost_usd")
        lines.append(
            "| {model} | {scored} | {exact} | {type_acc} | {action_acc} | {false_alarm} | {missed} | {missed_pk} | {inconsistent} | {j} | {mean_ms} | {cost} |".format(
                model=model,
                scored=m["n_scored"],
                exact=fmt("exact_accuracy"),
                type_acc=fmt("defect_type_accuracy"),
                action_acc=fmt("action_accuracy"),
                false_alarm=fmt("false_alarm_rate"),
                missed=fmt("missed_defect_rate"),
                missed_pk=fmt("missed_print_kill_rate"),
                inconsistent=fmt("inconsistent_rate"),
                j="n/a" if j is None else f"{j:.3f}",
                mean_ms="n/a" if mean_ms is None else f"{mean_ms:.3f}",
                cost="n/a" if total_cost is None else f"{total_cost:.4f}",
            )
        )
    lines.append("")
    lines.extend(
        [
            "## Group robustness and confidence",
            "",
            "| model | groups | row exact | group-macro exact | all-in-group exact | mean conf correct | mean conf wrong |",
            "| --- | ---: | ---: | ---: | ---: | ---: | ---: |",
        ]
    )
    for model, report in sorted(reports.items()):
        m = report["metrics"]
        group = m.get("per_group", {})
        confidence = m.get("confidence", {})
        row_exact = m.get("exact_accuracy")
        lines.append(
            "| {model} | {groups} | {row_exact} | {group_exact} | {group_all} | {conf_correct} | {conf_wrong} |".format(
                model=model,
                groups=group.get("n_groups_scored", 0),
                row_exact="n/a" if row_exact is None else f"{row_exact:.3f}",
                group_exact=_slice_fmt(group.get("macro_exact_accuracy")),
                group_all=_slice_fmt(group.get("all_rows_exact_rate")),
                conf_correct=_slice_fmt(confidence.get("mean_when_exactly_correct")),
                conf_wrong=_slice_fmt(confidence.get("mean_when_wrong")),
            )
        )
    lines.append("")
    lines.extend(
        [
            "## Printer-domain slices",
            "",
            "| model | printer | n | exact acc | false alarm | missed defect |",
            "| --- | --- | ---: | ---: | ---: | ---: |",
        ]
    )
    for model, report in sorted(reports.items()):
        for printer, row in sorted(report["metrics"].get("per_printer", {}).items()):
            lines.append(
                f"| {model} | {printer} | {row['n']} | {_slice_fmt(row.get('exact_accuracy'))} | {_slice_fmt(row.get('false_alarm_rate'))} | {_slice_fmt(row.get('missed_defect_rate'))} |"
            )
    lines.append("")
    lines.extend(
        [
            "## Modality slices",
            "",
            "| model | modality | n | exact acc | false alarm | missed defect |",
            "| --- | --- | ---: | ---: | ---: | ---: |",
        ]
    )
    for model, report in sorted(reports.items()):
        for modality, row in sorted(report["metrics"].get("per_modality", {}).items()):
            lines.append(
                f"| {model} | {modality} | {row['n']} | {_slice_fmt(row.get('exact_accuracy'))} | {_slice_fmt(row.get('false_alarm_rate'))} | {_slice_fmt(row.get('missed_defect_rate'))} |"
            )
    lines.append("")
    confusion_types = sorted(
        {
            defect_type
            for report in reports.values()
            for truth_row in report["metrics"].get("defect_type_confusion", {}).values()
            for defect_type in truth_row
        }
        | {
            truth_type
            for report in reports.values()
            for truth_type in report["metrics"].get("defect_type_confusion", {})
        }
    )
    if confusion_types:
        lines.extend(
            [
                "## Defect-type confusion",
                "",
                "| model | truth → predicted | " + " | ".join(confusion_types) + " |",
                "| --- | --- | " + " | ".join("---:" for _ in confusion_types) + " |",
            ]
        )
        for model, report in sorted(reports.items()):
            confusion = report["metrics"].get("defect_type_confusion", {})
            for truth_type in sorted(confusion):
                counts = [
                    str(confusion[truth_type].get(pred_type, 0))
                    for pred_type in confusion_types
                ]
                lines.append(f"| {model} | {truth_type} | " + " | ".join(counts) + " |")
        lines.append("")
    lines.extend(
        [
            "## Defect-type slices",
            "",
            "| model | defect type | n | type acc | exact acc |",
            "| --- | --- | ---: | ---: | ---: |",
        ]
    )
    for model, report in sorted(reports.items()):
        for defect_type, row in sorted(
            report["metrics"].get("per_defect_type", {}).items()
        ):
            lines.append(
                f"| {model} | {defect_type} | {row['n']} | {_slice_fmt(row.get('defect_type_accuracy'))} | {_slice_fmt(row.get('exact_accuracy'))} |"
            )
    lines.append("")
    lines.append(
        "Exact accuracy requires defect type, severity, and recommended action all to match the task label. Detection metrics ignore defect naming and measure only whether any defect was flagged. Group-macro exact accuracy averages per-source-group exact accuracy so multi-frame events do not dominate the row-level score; all-in-group exact is stricter and requires every scored row in a group to be exact."
    )
    return "\n".join(lines) + "\n"


def write_report(reports, report_path):
    report_path = Path(report_path)
    report_path.parent.mkdir(parents=True, exist_ok=True)
    report_path.write_text(markdown_report(reports), encoding="utf-8")
    json_path = report_path.with_suffix(".json")
    json_path.write_text(
        json.dumps(
            {k: v["metrics"] for k, v in reports.items()}, indent=2, sort_keys=True
        )
        + "\n",
        encoding="utf-8",
    )
    return json_path
