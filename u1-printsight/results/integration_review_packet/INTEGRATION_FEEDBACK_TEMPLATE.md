# Integration review feedback template

Builder/project:

Reviewer date:

## 1. Can your system export the required decision fields?

- defect_type:
- severity:
- action:
- confidence:
- evidence:
- latency/cost:

If not, which field is conceptually missing or incompatible?

## 2. Input fit

Did the input-only rows contain enough information for your system? What was
missing: video context, telemetry, timestamps, nozzle state, layer height,
toolhead identity, printer state, or something else?

## 3. Vocabulary fit

Which labels feel wrong, too broad, too narrow, or missing entirely? Does the
prediction-only `indeterminate` cannot-tell state solve the right problem?

## 4. Operating-point fit

Are false alarms and missed print-kill interventions the right harm metrics?
How should clean-input inspection cost and positive-input indeterminate
responses be weighted?

## 5. smallest useful integration

What is the smallest artifact you could realistically export: 10 rows, 61 rows,
one incident bundle, a live adapter, or only written feedback?

## 6. blocking criticism

What would make you not use this benchmark in its current form?
