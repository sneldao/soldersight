# Judge quickstart — five minutes, no key, no hardware

## What this proves

U1 PrintSight Eval is a deterministic decision benchmark for camera-based
3D-print failure detection. The frozen pilot evidence shows an actionable
operating-point tradeoff:

- **Nemotron Super VL:** 0.836 row exact accuracy, **1/34 clean-frame false alarms**, but **5/23 missed print-kill interventions**.
- **GLM-5.3-Flash:** 0.754 row exact accuracy, **0/23 missed print-kill interventions**, but **6/34 clean-frame false alarms**.

The benchmark exists so monitoring builders do not have to choose that tradeoff
from anecdotes or a single accuracy number.

## Fastest verification path

From the repository root:

```bash
python3 -m pip install -r u1-printsight/requirements.txt
bash u1-printsight/scripts/judge_smoke.sh
```

Expected runtime on a normal laptop: under one minute. The smoke path:

1. validates the synthetic fixture tasks;
2. proves the deterministic grader accepts correct answers and rejects null,
   inconsistent, duplicate, and policy-violating behavior;
3. verifies SHA-256 hashes for the frozen seed/prediction evidence inputs;
4. validates all 61 licensed seed tasks and referenced image assets;
5. regrades frozen prediction ledgers into a temporary report;
6. checks the six most important frozen metrics against expected values;
7. writes only to a temporary directory and removes it unless
   `KEEP_SMOKE_OUTPUT=1` is set.

No API key, network access, printer, hosted inference, or repository write is
required. The prediction ledgers are frozen evidence inputs; the deterministic
grader is what is being reproduced.

To inspect the output after a run:

```bash
KEEP_SMOKE_OUTPUT=1 bash u1-printsight/scripts/judge_smoke.sh
```

The command prints the kept temporary directory. Start with
`seed_report.md` there, then compare it with the committed
`results/seed_report.md`.

## What to look at first

1. [`SUBMISSION.md`](SUBMISSION.md) — benefit, measured pilot, hardware need,
   limitations, and evidence index.
2. [`results/frozen_evidence_manifest.json`](results/frozen_evidence_manifest.json) — SHA-256 manifest for frozen evidence inputs.
3. [`results/seed_report.md`](results/seed_report.md) — frozen deterministic
   metrics, slices, confusion matrices, cost, latency, and confidence.
4. [`results/evidence_explorer.html`](results/evidence_explorer.html) — static
   clickable evidence explorer for individual false alarms and missed
   interventions.
5. [`results/VISION_FAILURE_MODES.md`](results/VISION_FAILURE_MODES.md) —
   curated qualitative error analysis.
6. [`results/UPSTREAM_COVERAGE_AUDIT.md`](results/UPSTREAM_COVERAGE_AUDIT.md) —
   negative audit showing why public U1 data cannot finish validation.
7. [`INTEGRATION.md`](INTEGRATION.md) and
   [`examples/monitor-quickstart/README.md`](examples/monitor-quickstart/README.md)
   — how another monitoring system exports decisions for grading.

## What not to misread

- This is a **61-task pilot**, not a final population estimate.
- U1 exact accuracy is dominated by clean negatives; all four U1 positives come
  from one physical loose-filament event.
- Labels are agent-assisted pilot labels pending independent audit. The audit
  packet in [`audit/LABEL_AUDIT_PACKET.md`](audit/LABEL_AUDIT_PACKET.md) is part
  of the current validation plan.
- Five `frame_pair` tasks exercise schema and plumbing, but their references
  are failure-progression frames rather than clean known-good templates. They
  do **not** yet prove a reference-frame accuracy benefit.
- The benchmark measures decision quality on frames; it does not pause printers
  or certify unattended control.

## Optional deeper checks

The full commands are in [`README.md`](README.md). The most useful additions
beyond the smoke path are:

```bash
python3 u1-printsight/analyze_statistics.py \
  --tasks u1-printsight/tasks/seed/tasks.jsonl \
  --predictions u1-printsight/results/seed_nemotron-nebius_predictions.jsonl \
                u1-printsight/results/seed_glm-flash-nebius_predictions.jsonl \
  --out /tmp/u1-stats

python3 u1-printsight/analyze_scenarios.py \
  --tasks u1-printsight/tasks/seed/tasks.jsonl \
  --annotations u1-printsight/tasks/seed/scenario_annotations.jsonl \
  --predictions u1-printsight/results/seed_nemotron-nebius_predictions.jsonl \
                u1-printsight/results/seed_glm-flash-nebius_predictions.jsonl \
  --out /tmp/u1-scenarios
```

Optional hosted-model reruns upload images and may cost money. They are not
part of judging the frozen evidence and require an explicit owner approval plus
`--i-understand-paid-api`; see `run_vision.py`.
