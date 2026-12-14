# U1 PrintSight Eval

A deterministic benchmark and verification harness for camera-based 3D-print
failure detection, built for the Snapmaker U1 Innovation Fund Phase 2.

The project measures whether a print-monitoring model can turn a frame — or a
frame plus a reference image and telemetry — into a defect type, severity,
recommended action, confidence, and evidence. The grader is code-based and
deterministic. There is no LLM judge deciding its own benchmark.

**Status, 2026-12-14:** working pre-hardware pilot infrastructure. The schema,
validator, deterministic grader, self-test, constant baseline, image-difference
baseline, synthetic fixtures, and a **61-task licensed real-image seed corpus
across 42 source groups** exist. This passes the minimum scale gate for a
carefully documented pilot, but it is not the target final-scale benchmark, has
not been validated on owner-controlled U1 hardware, and has no vision-model
baseline results yet.

## What exists now

- `u1_printsight/schema.py` — task/output vocabulary and consistency policy.
- `validate_tasks.py` — task schema, duplicate ID, and asset-existence checks.
- `u1_printsight/grader.py` + `grader.py` — deterministic scoring and report generation.
- `selftest.py` — reference/null/inconsistent grader validation plus offline baseline checks.
- `run_baselines.py` — constant-action and image-difference baselines with cost/latency fields.
- `run_vision.py` — optional OpenAI-compatible vision-model runner with resume, JSON parsing, token/cost capture, and an explicit paid-API acknowledgement flag.
- `make_audit_sheets.py` — reproducible labelled contact sheets for human label review in `results/audit_sheets/`.
- `INTEGRATION.md` — adapter contract for monitoring tools to export gradeable predictions.
- `VALIDATION_PROTOCOL.md` — planned owner-controlled U1 capture/labeling/evaluation protocol; explicitly not evidence yet.
- `tasks/fixtures/` — four tiny synthetic schematic tasks used only to test the harness.
- `tasks/seed/` — 61 real-image pilot tasks:
  - 22 Snapmaker U1 chamber-camera frames (18 reviewed clean negatives, 4 stringing/loose-filament examples from one event);
  - 39 SKZ platform-camera frames (19 spaghetti, 4 underextrusion, 16 negatives);
  - five real reference-frame pairs for the reference-arm pilot.
- `build_seed.py` + `seed_manifest.json` — targeted, pinned reconstruction of the seed corpus without downloading multi-GB dataset archives.
- `make_evidence_assets.py` — reproducible draft cover/evidence-sheet generation with attribution notices.
- `results/` — generated fixture and seed baseline reports plus draft visual evidence assets.

## Quick start

```bash
python3 -m pip install -r u1-printsight/requirements.txt

# Validate the synthetic fixtures and prove the grader accepts/rejects correctly.
python3 u1-printsight/selftest.py

# Validate the licensed real-image seed.
python3 u1-printsight/validate_tasks.py u1-printsight/tasks/seed/tasks.jsonl

# Reproduce offline baseline predictions and metrics.
python3 u1-printsight/run_baselines.py \
  --tasks u1-printsight/tasks/seed/tasks.jsonl \
  --baseline constant-continue \
  --out u1-printsight/results/seed_constant_predictions.jsonl
python3 u1-printsight/run_baselines.py \
  --tasks u1-printsight/tasks/seed/tasks.jsonl \
  --baseline image-diff \
  --out u1-printsight/results/seed_image_diff_predictions.jsonl
python3 u1-printsight/grader.py \
  --tasks u1-printsight/tasks/seed/tasks.jsonl \
  --predictions u1-printsight/results/seed_constant_predictions.jsonl \
                u1-printsight/results/seed_image_diff_predictions.jsonl \
  --report u1-printsight/results/seed_report.md

# Regenerate the draft cover and evidence sheet.
python3 u1-printsight/make_evidence_assets.py
```

## Current baseline result — pilot seed, not a headline benchmark

From `results/seed_report.md` on 61 pilot tasks:

| model | exact acc | false alarm | missed defect | missed print-kill | Youden J |
| --- | ---: | ---: | ---: | ---: | ---: |
| constant-continue | 0.557 | 0.000 | 1.000 | 1.000 | 0.000 |
| image-diff | 0.557 | 0.000 | 0.815 | 0.947 | 0.185 |

This is a floor/self-check, not evidence that print monitoring works. Exact
accuracy is dominated by clean negatives because the constant baseline always
answers clean/continue. The image-difference baseline flags all five paired
failures as changed, but four only as `other/unsafe_unknown/inspect` rather than
print-kill spaghetti; it still misses every unpaired failure by construction.
The slice tables in the same report make the domain imbalance visible: U1 exact
accuracy is 0.818 because 18 of 22 U1 tasks are clean negatives, while both
baselines miss all U1 stringing examples; SKZ exact accuracy is only 0.410
because that slice contains most of the defect positives. That negative result
is exactly why the benchmark needs reference coverage and stronger vision
baselines before strong claims are made. Prediction rows also carry
`latency_ms` and `cost_usd`; the JSON/Markdown reports aggregate them so later
vision-model runs cannot hide cost or latency behind accuracy numbers.

## Human label audit

Generate or inspect the review sheets with:

```bash
python3 u1-printsight/make_audit_sheets.py
```

The sheets in `u1-printsight/results/audit_sheets/` intentionally show the current labels, source group, printer domain, and image filename. They are a review aid, not blind evaluation evidence. Before public benchmark claims, a human owner/expert should inspect every row and record disagreements in the relevant `ground_truth.review_note` or remove unsupported rows. Pay particular attention to:

- U1 clean negatives with complex geometry or nearly empty plates;
- whether the four U1 loose-filament frames should remain `stringing/recoverable/pause_recommended`;
- frame-level conversion of SKZ object-detection labels, especially underextrusion and early-print negatives.

## Vision-model smoke result — 20-task sample only

A first paid vision smoke run has been completed through **Nebius Token Factory** with `nvidia/Nemotron-3.5-Super-VL`, low image detail, temperature 0, and one attempt per task. Run provenance and cost accounting are in `results/seed_nemotron-nebius_smoke_run.json`; matched baseline comparison is in `results/seed_smoke20_report.md`.

| model | exact acc | type acc | action acc | false alarm | missed defect | missed print-kill | Youden J | mean latency | total cost |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| constant-continue | 0.400 | 0.400 | 0.400 | 0.000 | 1.000 | 1.000 | 0.000 | 0.001 ms | $0.0000 |
| image-diff | 0.400 | 0.400 | 0.400 | 0.000 | 0.750 | 1.000 | 0.250 | 8.838 ms | $0.0000 |
| Nemotron smoke | 0.550 | 0.600 | 0.750 | 0.000 | 0.333 | 0.333 | 0.667 | 4326.695 ms | $0.0358 |

This is a small stratified smoke sample — **8 clean and 12 defective tasks**, not a full-corpus benchmark claim. It is still useful evidence:

- all 8 clean negatives were correctly left as `none/continue` in this sample, but that is too few examples to support a false-alarm claim;
- spaghetti detection was partly successful (type accuracy 4/6), including some print-kill cases;
- all sampled U1 loose-filament/stringing examples were detected as abnormal but overcalled as `spaghetti/print_kill` rather than `stringing/recoverable`;
- underextrusion was missed or renamed in all 3 sampled cases, often because intentional lattice/priming geometry looked plausible at low detail;
- some spaghetti cases were missed when loose extrusion resembled intentional straight lines;
- the run returned 43,909 prompt tokens and 25,152 completion tokens. Completion token usage is high even though final JSON is short, consistent with endpoint-side reasoning tokens being billed; estimated list-price cost was **$0.035811 total**, not an independently reconciled invoice.

Running a vision model uploads seed images to the configured OpenAI-compatible endpoint and may cost money, so it requires an explicit owner decision even when an API key is already present in the environment.

```bash
python3 -m pip install -r u1-printsight/requirements-vision.txt
python3 u1-printsight/run_vision.py \
  --tasks u1-printsight/tasks/seed/tasks.jsonl \
  --model nvidia/Nemotron-3.5-Super-VL \
  --sample-limit 20 \
  --image-detail low \
  --temperature 0 \
  --out u1-printsight/results/seed_nemotron-nebius_smoke_predictions.jsonl \
  --i-understand-paid-api
```

The sample is deterministic and class/printer/modality-stratified. Prediction rows include token usage, latency, cost where the model price is known, raw output, and parse errors. Do not run all 61 tasks until the smoke rows and failures have been reviewed; low-detail inference is a plumbing/screening arm, not the final resolution arm.

## Rebuilding the seed corpus

```bash
python3 u1-printsight/build_seed.py
```

The script downloads the upstream 1 MiB label manifest and only the curated
images in `seed_manifest.json` — about **18 MiB across 65 images** — pinned to
upstream revision `4e51f01634fd54ff2a70c9d4158d6e461da83eff`. It verifies each
image SHA-256 against the upstream manifest. Do not replace this with a bulk
archive download; the point is targeted extraction.

## Data status and license boundaries

Read [DATASET_CARD.md](DATASET_CARD.md) and
[tasks/seed/ATTRIBUTION.md](tasks/seed/ATTRIBUTION.md) before reusing data.

The seed images are real, not synthetic, but the current labels are a pilot:

- U1 rows are CC BY 4.0 material from Alex Ultra. Their original labels were
  legacy/unverified; the current labels come from agent-assisted visual pilot
  review for this benchmark and are not expert human confirmation.
- SKZ rows are CC BY-SA 4.0 material from Das Kunststoff-Zentrum (SKZ),
  redistributed through the Alex-Ultra collection. Their upstream object-level
  annotations are preserved in provenance. Frame-level severity/action labels
  are benchmark judgments, not upstream ground truth.
- Upstream labels are noisy at frame level. Rows whose visible image did not
  support the defect label were removed or excluded; see the dataset card for
  examples. Final human audit is still required.
- The corpus is small, camera-biased, sequence-biased, and not a valid measure
  of real-time printer control performance.

## Scope boundaries

This project is measurement infrastructure. It does not pause or control a
printer, modify firmware, or claim production monitoring readiness. Hardware
validation on a U1 is a separate sponsorship milestone.

Strategy and submission copy live in:

- [`../docs/snapmaker-u1-innovation-fund.md`](../docs/snapmaker-u1-innovation-fund.md)
- [`../docs/SUBMISSION_SNAPMAKER_U1.md`](../docs/SUBMISSION_SNAPMAKER_U1.md)
