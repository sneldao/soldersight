# U1 PrintSight integration contract

U1 PrintSight Eval is not a monitoring daemon. It is a measurement harness that
can evaluate monitoring systems once they export predictions in a common JSONL
format.

The intended integration path for tools such as U1 Guardian, U1 PrintGuard, or
future U1 monitoring software is:

1. run the monitor on the same task image/frame-pair inputs;
2. map the monitor's decision into the controlled vocabulary in
   [SCHEMA.md](SCHEMA.md);
3. write one prediction object per task;
4. grade the file with `grader.py`;
5. publish or inspect the resulting false-alarm, missed-defect, confidence,
   cost, and latency slices.

For a concrete walkthrough, see the
[ten-minute monitor integration quickstart](examples/monitor-quickstart/README.md).
It grades a small frozen `image-diff` prediction excerpt, explains how to read
the resulting operating-point report, and includes a minimal adapter template.

## Prediction JSONL example

```json
{"task_id":"seed-skz-cf0796a4","model":"example-monitor-v1","defect_type":"spaghetti","severity":"print_kill","action":"pause_recommended","confidence":0.91,"evidence":"loose tangled filament mass around nozzle","latency_ms":430.2,"cost_usd":0.0041}
```

Required fields:

- `task_id`
- `defect_type`
- `severity`
- `action`
- `confidence` in `[0, 1]`
- `evidence` as a short human-auditable string

Recommended optional fields:

- `model` — stable model/system name used in reports;
- `latency_ms` — end-to-end inference latency for that frame or pair;
- `cost_usd` — marginal API/model cost for that prediction, or `0.0` for local deterministic code;
- `settings` — prompt, threshold, model version, or adapter version;
- `raw_output` — implementation-specific detail for audit, not used for exact matching;
- `evidence_detail` — optional structured visual/telemetry evidence split into
  `for`, `against`, and `missing` lists. The short `evidence` string remains
  required so every row stays human-auditable.

## Mapping guidance

Adapters should not invent certainty:

- use `defect_type=other` when the detector believes something abnormal is
  present but cannot honestly name the physical type;
- use `defect_type=indeterminate`, `severity=unsafe_unknown`, and
  `action=inspect` when the system cannot tell whether enough evidence exists
  at all — for example occlusion, motion blur, missing telemetry, or a stale
  frame. Do not use `other` for this epistemic “cannot tell” state;
- use `severity=unsafe_unknown` when severity cannot be determined safely;
- use `action=inspect` for ambiguous but non-benign states;
- use `pause_recommended` only when the system would actually recommend interruption;
- do not map every anomaly to `spaghetti` merely because it is the most common seed class.

The grader separately scores exact defect/severity/action correctness and
binary defect detection. A conservative detector can therefore receive credit
for noticing a defect while still being penalized for vague or incorrect exact
classification.

## Reference frames and telemetry

For `frame_pair` tasks, the adapter receives both images. The reference frame
is not guaranteed defect-free; provenance says exactly what is known. A system
that cannot use references should say so and may degrade gracefully to
single-frame inference.

Telemetry fields are explicit nulls when unavailable. Adapters must not fabricate
layer, toolhead, or print-state values. Task rows may use optional
`telemetry_availability` metadata to distinguish `not_available`,
`not_captured`, `stale`, and `not_applicable`; this distinction matters because
a stale receipt time, a missing camera frame, and a field the printer never
exposes are not equivalent evidence.

`print_state` uses the controlled values `standby`, `printing`, `paused`,
`complete`, `cancelled`, `error`, or null. The frozen v0.2 seed contains legacy
`"unknown"` values; new integrations should use null plus a null reason rather
than inventing state. A `printing` state alone does not prove plastic is being
deposited, and running totals such as retry/switch counts must be interpreted
as deltas rather than absolute health indicators.

U1-specific telemetry validation is a hardware sponsorship milestone.

## Grading

```bash
python3 u1-printsight/grader.py \
  --tasks u1-printsight/tasks/seed/tasks.jsonl \
  --predictions path/to/monitor_predictions.jsonl \
  --report path/to/monitor_report.md
```

The generated `.json` report includes per-defect, per-printer, per-modality,
per-group robustness, defect-type confusion, confidence, cost, and latency
slices. A monitoring tool should report those rather than a single accuracy
number.

## Boundary

PrintSight does not pause printers, modify firmware, or certify production
monitoring. Integration is for measurement only. Any real printer-control use
requires separate safety design and owner-controlled U1 validation.
