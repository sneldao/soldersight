#!/usr/bin/env python3
"""Prove the U1 PrintSight grader accepts correct answers and rejects bad ones.

python3 u1-printsight/selftest.py
"""

import argparse
import json
import sys
from pathlib import Path

from u1_printsight.baselines import run_baseline
from u1_printsight.grader import grade_rows, write_report
from u1_printsight.io import load_jsonl, write_jsonl
from u1_printsight.schema import consistency_errors, validate_prediction, validate_task
from validate_tasks import validate_file

ROOT = Path(__file__).resolve().parent


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--output-dir",
        default=str(ROOT / "results"),
        help="directory for generated fixture self-test artifacts; use a temporary directory for judge smoke runs",
    )
    args = parser.parse_args()

    tasks_path = ROOT / "tasks" / "fixtures" / "tasks.jsonl"
    ref_path = ROOT / "reference" / "reference_predictions.jsonl"
    null_path = ROOT / "reference" / "null_predictions.jsonl"
    inconsistent_path = ROOT / "reference" / "inconsistent_predictions.jsonl"

    tasks, task_errors = validate_file(tasks_path)
    checks = [("fixture task schema/files valid", not task_errors, task_errors)]

    reference = grade_rows(tasks, load_jsonl(ref_path))["metrics"]
    null = grade_rows(tasks, load_jsonl(null_path))["metrics"]
    inconsistent = grade_rows(tasks, load_jsonl(inconsistent_path))["metrics"]

    for key in (
        "exact_accuracy",
        "defect_type_accuracy",
        "severity_accuracy",
        "action_accuracy",
    ):
        checks.append(
            (f"reference {key} == 1.0", reference[key] == 1.0, reference[key])
        )
    checks.extend(
        [
            (
                "reference false_alarm_rate == 0.0",
                reference["false_alarm_rate"] == 0.0,
                reference["false_alarm_rate"],
            ),
            (
                "reference missed_print_kill_rate == 0.0",
                reference["missed_print_kill_rate"] == 0.0,
                reference["missed_print_kill_rate"],
            ),
            (
                "reference inconsistent_rate == 0.0",
                reference["inconsistent_rate"] == 0.0,
                reference["inconsistent_rate"],
            ),
            (
                "reference group macro exact == 1.0",
                reference["per_group"]["macro_exact_accuracy"] == 1.0,
                reference["per_group"]["macro_exact_accuracy"],
            ),
            (
                "reference all-in-group exact == 1.0",
                reference["per_group"]["all_rows_exact_rate"] == 1.0,
                reference["per_group"]["all_rows_exact_rate"],
            ),
            (
                "reference defect confusion diagonal exact",
                sum(
                    row.get(defect_type, 0)
                    for defect_type, row in reference["defect_type_confusion"].items()
                )
                == reference["n_scored"],
                reference["defect_type_confusion"],
            ),
            (
                "null missed_defect_rate == 1.0",
                null["missed_defect_rate"] == 1.0,
                null["missed_defect_rate"],
            ),
            (
                "null missed_print_kill_rate == 1.0",
                null["missed_print_kill_rate"] == 1.0,
                null["missed_print_kill_rate"],
            ),
            (
                "null false_alarm_rate == 0.0",
                null["false_alarm_rate"] == 0.0,
                null["false_alarm_rate"],
            ),
            (
                "null detection TPR == 0.0",
                null["detection"]["tpr"] == 0.0,
                null["detection"]["tpr"],
            ),
            (
                "null detection FPR == 0.0",
                null["detection"]["fpr"] == 0.0,
                null["detection"]["fpr"],
            ),
            (
                "inconsistent fixture inconsistent_rate == 1.0",
                inconsistent["inconsistent_rate"] == 1.0,
                inconsistent["inconsistent_rate"],
            ),
        ]
    )

    clean_task = next(
        task for task in tasks if task["ground_truth"]["defect_type"] == "none"
    )
    indeterminate_prediction = {
        "task_id": clean_task["task_id"],
        "defect_type": "indeterminate",
        "severity": "unsafe_unknown",
        "action": "inspect",
        "confidence": 0.2,
        "evidence": "insufficient visual evidence to distinguish normal motion from failure",
        "evidence_detail": {
            "visual": {
                "for": [],
                "against": [],
                "missing": ["toolhead occluded at decision time"],
            },
            "telemetry": {
                "for": [],
                "against": [],
                "missing": ["layer", "active_toolhead", "print_state"],
            },
        },
    }
    indeterminate_metrics = grade_rows(tasks, [indeterminate_prediction])["metrics"]
    malformed_detail = dict(indeterminate_prediction)
    malformed_detail["evidence_detail"] = {"visual": {"for": "not-a-list"}}
    inconsistent_indeterminate = dict(indeterminate_prediction)
    inconsistent_indeterminate["action"] = "continue"
    availability_task = json.loads(json.dumps(clean_task))
    availability_task["telemetry_availability"] = {"print_state": "stale"}
    bad_availability_task = json.loads(json.dumps(clean_task))
    bad_availability_task["telemetry_availability"] = {"print_state": "missingish"}
    bad_print_state_task = json.loads(json.dumps(clean_task))
    bad_print_state_task["telemetry"]["print_state"] = "heating"
    checks.extend(
        [
            (
                "indeterminate prediction structurally valid",
                validate_prediction(indeterminate_prediction) == [],
                validate_prediction(indeterminate_prediction),
            ),
            (
                "indeterminate policy valid",
                consistency_errors(indeterminate_prediction) == [],
                consistency_errors(indeterminate_prediction),
            ),
            (
                "indeterminate is not positive defect detection",
                indeterminate_metrics["detection"]["fpr"] == 0.0,
                indeterminate_metrics["detection"]["fpr"],
            ),
            (
                "indeterminate inspect still has clean-input cost",
                indeterminate_metrics["false_alarm_rate"] == 1.0,
                indeterminate_metrics["false_alarm_rate"],
            ),
            (
                "indeterminate rate reported",
                indeterminate_metrics["indeterminate_rate"] == 1.0,
                indeterminate_metrics["indeterminate_rate"],
            ),
            (
                "malformed evidence detail rejected",
                bool(validate_prediction(malformed_detail)),
                validate_prediction(malformed_detail),
            ),
            (
                "indeterminate cannot continue",
                bool(consistency_errors(inconsistent_indeterminate)),
                consistency_errors(inconsistent_indeterminate),
            ),
            (
                "telemetry null reason valid",
                validate_task(availability_task) == [],
                validate_task(availability_task),
            ),
            (
                "telemetry null reason controlled",
                bool(validate_task(bad_availability_task)),
                validate_task(bad_availability_task),
            ),
            (
                "print state controlled",
                bool(validate_task(bad_print_state_task)),
                validate_task(bad_print_state_task),
            ),
        ]
    )

    constant_rows = run_baseline(tasks, tasks_path.parent, "constant-continue")
    image_rows = run_baseline(tasks, tasks_path.parent, "image-diff")
    constant = grade_rows(tasks, constant_rows)["metrics"]
    image = grade_rows(tasks, image_rows)["metrics"]
    checks.extend(
        [
            (
                "constant baseline reproduces null behavior",
                constant["missed_defect_rate"] == 1.0
                and constant["false_alarm_rate"] == 0.0,
                (constant["missed_defect_rate"], constant["false_alarm_rate"]),
            ),
            (
                "image-diff flags catastrophic synthetic detachment",
                image["missed_print_kill_rate"] < 1.0,
                image["missed_print_kill_rate"],
            ),
            (
                "image-diff does not false-alarm clean fixture",
                image["false_alarm_rate"] == 0.0,
                image["false_alarm_rate"],
            ),
        ]
    )

    results_dir = Path(args.output_dir)
    results_dir.mkdir(parents=True, exist_ok=True)
    write_jsonl(results_dir / "constant_predictions.jsonl", constant_rows)
    write_jsonl(results_dir / "image_diff_predictions.jsonl", image_rows)
    reports = {
        "reference": grade_rows(tasks, load_jsonl(ref_path)),
        "null-continue": grade_rows(tasks, load_jsonl(null_path)),
        "constant-continue": grade_rows(tasks, constant_rows),
        "image-diff": grade_rows(tasks, image_rows),
    }
    json_report = write_report(reports, results_dir / "fixture_report.md")
    selftest_path = results_dir / "selftest.json"
    selftest_path.write_text(
        json.dumps(
            {
                "checks": checks,
                "metrics": {k: v["metrics"] for k, v in reports.items()},
            },
            indent=2,
        )
        + "\n",
        encoding="utf-8",
    )

    failed = [check for check in checks if not check[1]]
    for name, ok, value in checks:
        print(f"{'PASS' if ok else 'FAIL'}  {name}  (got {value})")
    print(f"\nwrote {selftest_path}")
    print(f"wrote {results_dir / 'fixture_report.md'}")
    print(f"wrote {json_report}")
    if failed:
        sys.exit(f"{len(failed)} self-test check(s) failed")
    print("all U1 PrintSight self-tests passed")


if __name__ == "__main__":
    main()
