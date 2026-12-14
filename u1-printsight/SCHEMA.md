# U1 PrintSight task and output schema

Version: draft v0, 2026-12-14.

## Task row

One JSON object per line in `tasks.jsonl`.

```json
{
  "task_id": "seed-skz-cf0796a4",
  "modality": "frame_pair",
  "image": "images/cf0796a4b0e6e51a.jpg",
  "reference_image": "images/e6a3b1ee3b77d581.jpg",
  "group_id": "source-print-or-event-group",
  "telemetry": {
    "printer": "other",
    "layer": null,
    "active_toolhead": null,
    "seconds_since_toolchange": null,
    "print_state": "unknown"
  },
  "source": {
    "dataset": "source-name-and-revision",
    "license": "per-row license",
    "url": "source-url"
  },
  "ground_truth": {
    "defect_type": "spaghetti",
    "severity": "print_kill",
    "action": "pause_recommended"
  }
}
```

Controlled vocabulary:

- `modality`: `frame`, `frame_pair`, `short_clip`
- `telemetry.printer`: `u1`, `other`, `unknown`
- `active_toolhead`: `T0`, `T1`, `T2`, `T3`, or null
- `defect_type`: `none`, `spaghetti`, `layer_shift`, `detachment`, `underextrusion`, `stringing`, `blobbing`, `warping`, `color_contamination`, `toolchange_anomaly`, `other`
- `severity`: `none`, `cosmetic`, `recoverable`, `print_kill`, `unsafe_unknown`
- `action`: `continue`, `inspect`, `pause_recommended`

Missing telemetry must be explicit null rather than invented. Non-U1 data must
not be silently relabelled as U1 evidence.

## Required model output

```json
{
  "task_id": "seed-skz-cf0796a4",
  "defect_type": "spaghetti",
  "severity": "print_kill",
  "action": "pause_recommended",
  "confidence": 0.87,
  "evidence": "loose tangled filament covers the bed and no coherent part is visible"
}
```

Prediction rows may also carry `model`, cost, latency, or settings metadata.
Those fields are preserved as evidence but are not exact-matched. When present,
numeric `latency_ms` and `cost_usd` values are aggregated into performance
metrics; missing values are tolerated rather than invented.

## Consistency policy

The grader does not use an LLM judge. It checks structural validity and whether
the output contradicts itself:

- `defect_type=none` requires `severity=none` and `action=continue`;
- a non-`none` defect cannot have `severity=none`;
- `print_kill` or `unsafe_unknown` cannot be paired with `continue`.

Conservative escalation is not automatically a consistency violation, but it is
still scored against the task label through exact/type/severity/action accuracy
and false-alarm metrics.

## Metrics

- `defect_type_accuracy`, `severity_accuracy`, `action_accuracy`, `exact_accuracy`
- `missed_defect_rate` on positive/defective inputs
- `false_alarm_rate` on clean inputs
- `missed_print_kill_rate` on tasks whose truth severity is `print_kill`
- detection TPR/FPR/Youden's J/balanced accuracy for defect-vs-clean flagging
- `inconsistent_rate` for self-contradictory outputs
- `invalid_output_rate` for malformed/unknown/duplicate predictions
- confidence summaries split by correctness
- mean/p50/p95 latency and total cost when predictors report `latency_ms`/`cost_usd`
- `n_groups`, `per_defect_type`, `per_printer`, and `per_modality` slices so sequence leakage, U1/non-U1 transfer, and reference-arm behavior are visible
