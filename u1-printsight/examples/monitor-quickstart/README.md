# Ten-minute monitor integration quickstart

This example shows the mechanics of connecting a print-monitoring tool to U1
PrintSight Eval. It is **not benchmark evidence**: `predictions.jsonl` is a
six-row excerpt copied unchanged from the frozen `image-diff` baseline ledger,
deliberately mixing clean rows, unpaired failures, and frame-pair failures so
the scoring behavior is visible.

## 1. Inspect the input contract

Each benchmark row in [`../../tasks/seed/tasks.jsonl`](../../tasks/seed/tasks.jsonl)
provides a task ID, image path, optional reference image, source-group ID,
telemetry fields, and the pilot label. A monitor or adapter should use the task
ID, image/reference image, and telemetry as input; it must not inspect
`ground_truth` when producing its own predictions.

From the repository root:

```bash
python3 - <<'PY'
import json
from pathlib import Path

rows = [json.loads(line) for line in Path('u1-printsight/tasks/seed/tasks.jsonl').read_text().splitlines()]
print(json.dumps(rows[0], indent=2))
PY
```

For real integrations, remove or ignore `ground_truth` inside the adapter. The
label is for grading after predictions are written.

## 2. Inspect valid prediction rows

```bash
cat u1-printsight/examples/monitor-quickstart/predictions.jsonl
```

Every row has the required decision fields:

- `task_id`
- `defect_type`
- `severity`
- `action`
- `confidence` in `[0, 1]`
- `evidence` as a short auditable explanation

The excerpt also carries optional `model`, `latency_ms`, `cost_usd`, and
implementation-specific diagnostic fields. Optional fields are preserved for
analysis but are not exact-matched.

## 3. Grade the example

From the repository root:

```bash
python3 u1-printsight/grader.py \
  --tasks u1-printsight/tasks/seed/tasks.jsonl \
  --predictions u1-printsight/examples/monitor-quickstart/predictions.jsonl \
  --report /tmp/u1-printsight-monitor-quickstart.md
```

This writes both `/tmp/u1-printsight-monitor-quickstart.md` and the adjacent
`.json` report. The committed copies in this directory —
[`example_report.md`](example_report.md) and
[`example_report.json`](example_report.json) — are only a convenience preview of
that command.

## 4. Read the output as an operating-point question

The tiny excerpt scores exact accuracy of only `0.333` even though it does not
false-alarm on either clean row. That is useful rather than embarrassing:

- exact correctness requires defect type, severity, and action all to match;
- the unpaired U1 spaghetti and underextrusion rows are missed because the
  image-difference baseline has no reference image for them;
- the two frame-pair spaghetti rows are flagged as `other/unsafe_unknown` with
  `inspect`, so detection improves but they still count as missed print-kill
  interventions because the monitor would not recommend pausing;
- printer, modality, group robustness, confidence, and confusion slices make it
  harder to hide those operating tradeoffs behind one accuracy number.

That is the intended integration question: not merely “did the model notice a
change?”, but “what would this monitoring system have done, and what would that
decision cost?”

## 5. Adapt a real monitor

A minimal adapter is usually a function that maps each monitor-specific decision
into the controlled vocabulary:

```python
def adapt_decision(task, decision, latency_ms):
    """Map one monitor-specific decision into the PrintSight vocabulary."""
    if decision["state"] == "ok":
        return {
            "task_id": task["task_id"],
            "model": "my-monitor-v1",
            "defect_type": "none",
            "severity": "none",
            "action": "continue",
            "confidence": float(decision["confidence"]),
            "evidence": decision["reason"][:240],
            "latency_ms": latency_ms,
            "cost_usd": 0.0,
        }
    if decision["state"] == "spaghetti":
        return {
            "task_id": task["task_id"],
            "model": "my-monitor-v1",
            "defect_type": "spaghetti",
            "severity": "print_kill",
            "action": "pause_recommended",
            "confidence": float(decision["confidence"]),
            "evidence": decision["reason"][:240],
            "latency_ms": latency_ms,
            "cost_usd": 0.0,
        }
    return {
        "task_id": task["task_id"],
        "model": "my-monitor-v1",
        "defect_type": "indeterminate",
        "severity": "unsafe_unknown",
        "action": "inspect",
        "confidence": min(float(decision["confidence"]), 0.7),
        "evidence": f"unmapped monitor state {decision['state']}: {decision['reason'][:180]}",
        "latency_ms": latency_ms,
        "cost_usd": 0.0,
    }
```

Mapping guidance:

- use `other/unsafe_unknown/inspect` when the monitor believes something is
  abnormal but cannot honestly name the physical defect type;
- use `indeterminate/unsafe_unknown/inspect` when the monitor cannot tell
  whether sufficient evidence exists at all (occlusion, stale frame, missing
  telemetry, or an unmapped monitor state);
- use `pause_recommended` only when the monitor would actually recommend
  interrupting the print;
- preserve raw monitor output in optional `raw_output` or diagnostic fields if
  useful, but keep `evidence` short and human-auditable;
- do not treat confidence as calibrated merely because it is a number between
  zero and one — the report separates confidence for correct and wrong rows so
  that assumption can be checked;
- do not tune against `ground_truth` and then present the result as independent
  validation.

Once the adapter works on the excerpt, run it over all 61 seed tasks and grade
the complete prediction ledger. For meaningful comparison, freeze the monitor
version/settings and publish the prediction JSONL plus report rather than only
quoting a summary metric.

## Boundary

This quickstart measures decisions offline. It does not pause a printer,
certify a monitoring system, or validate U1-specific production behavior. Those
require separate safety design and owner-controlled hardware validation.
