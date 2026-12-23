#!/usr/bin/env python3
"""Compare a returned blind audit CSV with the maintainer key."""

import argparse
import csv
import json
from collections import Counter, defaultdict
from pathlib import Path

FIELDS = ["defect_type", "severity", "action"]


def read_csv(path):
    with Path(path).open(newline="", encoding="utf-8") as handle:
        return {row["audit_id"]: row for row in csv.DictReader(handle)}


def kappa(items):
    """Cohen's kappa for paired category lists [(truth, audit), ...]."""
    if not items:
        return None
    n = len(items)
    agree = sum(a == b for a, b in items) / n
    truth_counts = Counter(a for a, _ in items)
    audit_counts = Counter(b for _, b in items)
    expected = sum(
        truth_counts[k] / n * audit_counts[k] / n
        for k in set(truth_counts) | set(audit_counts)
    )
    if expected == 1:
        return None
    return (agree - expected) / (1 - expected)


def fmt(value):
    return "n/a" if value is None else f"{value:.3f}"


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--key", required=True, help="maintainer_key/audit_key.csv")
    parser.add_argument("--responses", required=True, help="returned blind CSV")
    parser.add_argument("--out", required=True)
    args = parser.parse_args()

    key = read_csv(args.key)
    responses = read_csv(args.responses)
    missing = sorted(set(key) - set(responses))
    extra = sorted(set(responses) - set(key))
    common = sorted(set(key) & set(responses))
    rows = []
    for audit_id in common:
        truth = key[audit_id]
        response = responses[audit_id]
        row = {
            "audit_id": audit_id,
            "task_id": truth["task_id"],
            "group_id": truth["group_id"],
            "printer": truth["printer"],
            "notes": response.get("notes", ""),
        }
        for field in FIELDS:
            row[f"truth_{field}"] = truth[f"truth_{field}"]
            row[f"audit_{field}"] = response.get(field, "").strip()
            row[f"{field}_agree"] = row[f"audit_{field}"] == row[f"truth_{field}"]
        row["exact_agree"] = all(row[f"{field}_agree"] for field in FIELDS)
        rows.append(row)

    metrics = {
        "n_key": len(key),
        "n_responses": len(responses),
        "n_common": len(common),
    }
    for field in FIELDS + ["exact"]:
        if field == "exact":
            flags = [row["exact_agree"] for row in rows]
        else:
            flags = [row[f"{field}_agree"] for row in rows]
        metrics[f"{field}_agreement"] = sum(flags) / len(flags) if flags else None
    metrics["defect_type_kappa"] = kappa(
        [(row["truth_defect_type"], row["audit_defect_type"]) for row in rows]
    )
    metrics["missing_audit_ids"] = missing
    metrics["extra_audit_ids"] = extra

    confusion = defaultdict(Counter)
    for row in rows:
        confusion[row["truth_defect_type"]][row["audit_defect_type"]] += 1
    corrections = [row for row in rows if not row["exact_agree"]]

    out = Path(args.out)
    out.mkdir(parents=True, exist_ok=True)
    (out / "label_audit_analysis.json").write_text(
        json.dumps(
            {
                "metrics": metrics,
                "defect_type_confusion": {k: dict(v) for k, v in confusion.items()},
                "disagreements": corrections,
            },
            indent=2,
            sort_keys=True,
        )
        + "\n",
        encoding="utf-8",
    )
    lines = [
        "# Independent label-audit analysis",
        "",
        f"Responses scored: **{len(common)}/{len(key)}** audit rows.",
        "",
        "| measure | agreement |",
        "| --- | ---: |",
    ]
    for field in FIELDS + ["exact"]:
        lines.append(
            f"| {field.replace('_', ' ')} | {fmt(metrics[f'{field}_agreement'])} |"
        )
    lines.extend(
        [
            f"| defect-type Cohen's kappa | {fmt(metrics['defect_type_kappa'])} |",
            "",
            "## Disagreements requiring adjudication",
            "",
            "| audit | task | truth | auditor | notes |",
            "| --- | --- | --- | --- | --- |",
        ]
    )
    for row in corrections:
        truth = "/".join(row[f"truth_{field}"] for field in FIELDS)
        audit = "/".join(row[f"audit_{field}"] for field in FIELDS)
        lines.append(
            f"| {row['audit_id']} | {row['task_id']} | {truth} | {audit} | {row.get('notes','').replace('|','/')} |"
        )
    if not corrections:
        lines.append("| none | — | — | — | — |")
    lines.extend(
        [
            "",
            "Disagreement is not automatically auditor error. Each row should be adjudicated visually; if the benchmark label changes, frozen predictions must be regraded and the label-sensitivity report updated.",
        ]
    )
    md = out / "label_audit_analysis.md"
    md.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"wrote {md}")
    print(f"wrote {out / 'label_audit_analysis.json'}")


if __name__ == "__main__":
    main()
