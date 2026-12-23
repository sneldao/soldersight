# U1 PrintSight task and output schema

Version: draft v0.3 additive integration-feedback revision, 2026-12-23.

The frozen pilot seed and prediction ledgers remain valid v0.2 evidence. The
v0.3 additions are backwards-compatible: they clarify uncertainty, evidence
structure, telemetry null reasons, and print-state vocabulary without changing
the frozen labels or requiring existing predictors to be rerun.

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
    "print_state": null
  },
  "telemetry_availability": {
    "layer": "not_available",
    "active_toolhead": "not_available",
    "seconds_since_toolchange": "not_available",
    "print_state": "not_available"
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
- `print_state`: `standby`, `printing`, `paused`, `complete`, `cancelled`,
  `error`, or null. The frozen v0.2 seed used legacy `"unknown"`; new data
  should prefer null plus a `telemetry_availability` reason.
- `telemetry_availability` values: `not_available`, `not_captured`, `stale`,
  `not_applicable`
- ground-truth `defect_type`: `none`, `spaghetti`, `layer_shift`, `detachment`,
  `underextrusion`, `stringing`, `blobbing`, `warping`, `color_contamination`,
  `toolchange_anomaly`, `other`
- prediction-only `defect_type`: all of the above plus `indeterminate`
- `severity`: `none`, `cosmetic`, `recoverable`, `print_kill`, `unsafe_unknown`
- `action`: `continue`, `inspect`, `pause_recommended`

Missing telemetry must be explicit null rather than invented. When the reason
is known, `telemetry_availability` should say whether the value was not
available from the source, not captured, stale, or not applicable. Non-U1 data
must not be silently relabelled as U1 evidence.

## Required model output

```json
{
  "task_id": "seed-skz-cf0796a4",
  "defect_type": "spaghetti",
  "severity": "print_kill",
  "action": "pause_recommended",
  "confidence": 0.87,
  "evidence": "loose tangled filament covers the bed and no coherent part is visible",
  "evidence_detail": {
    "visual": {
      "for": ["tangled loose filament mass", "no coherent part geometry"],
      "against": [],
      "missing": ["nozzle occluded"]
    },
    "telemetry": {
      "for": [],
      "against": [],
      "missing": ["layer", "active_toolhead", "print_state"]
    }
  }
}
```

Prediction rows may also carry `model`, cost, latency, or settings metadata.
Those fields are preserved as evidence but are not exact-matched. When present,
numeric `latency_ms` and `cost_usd` values are aggregated into performance
metrics; missing values are tolerated rather than invented.

`evidence` remains the required short human-auditable string. Optional
`evidence_detail` separates visual and telemetry support into `for`, `against`,
and `missing` lists so a monitoring system can distinguish positive evidence,
counterevidence, and missing inputs rather than compressing all three into one
prose field.

## Indeterminate outputs

`defect_type=indeterminate` is the explicit prediction-only “cannot tell”
answer. It is distinct from `other`, which means the responder believes
something abnormal is present but cannot honestly name the physical type.

An indeterminate prediction must use:

```json
{
  "defect_type": "indeterminate",
  "severity": "unsafe_unknown",
  "action": "inspect"
}
```

The grader does not count indeterminate as positive defect detection. It does
count as a false-alarm-style operational cost on clean inputs because the
monitor would still interrupt the normal continue decision with an inspection.
On positive inputs it counts as a missed defect and, for print-kill truth, as a
missed print-kill intervention. Separate `indeterminate_rate`,
`clean_indeterminate_rate`, and `positive_indeterminate_rate` metrics make the
frequency visible rather than hiding it inside defect names.

## Consistency policy

The grader does not use an LLM judge. It checks structural validity and whether
the output contradicts itself:

- `defect_type=none` requires `severity=none` and `action=continue`;
- `defect_type=indeterminate` requires `severity=unsafe_unknown` and
  `action=inspect`;
- a non-`none`, non-`indeterminate` defect cannot have `severity=none`;
- `print_kill` or `unsafe_unknown` cannot be paired with `continue`.

Conservative escalation is not automatically a consistency violation, but it is
still scored against the task label through exact/type/severity/action accuracy
and false-alarm metrics.

## Metrics

- `defect_type_accuracy`, `severity_accuracy`, `action_accuracy`, `exact_accuracy`
- `missed_defect_rate` on positive/defective inputs
- `false_alarm_rate` on clean inputs
- `missed_print_kill_rate` on tasks whose truth severity is `print_kill`
- detection TPR/FPR/Youden's J/balanced accuracy for defect-vs-clean flagging;
  `indeterminate` is not counted as positive detection
- `indeterminate_rate`, `clean_indeterminate_rate`, and
  `positive_indeterminate_rate`
- `inconsistent_rate` for self-contradictory outputs
- `invalid_output_rate` for malformed/unknown/duplicate predictions
- confidence summaries split by correctness
- mean/p50/p95 latency and total cost when predictors report `latency_ms`/`cost_usd`
- `n_groups`, `per_defect_type`, `per_printer`, and `per_modality` slices so sequence leakage, U1/non-U1 transfer, and reference-arm behavior are visible
