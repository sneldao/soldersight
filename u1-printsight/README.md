# U1 PrintSight Eval

**Which print-failure detector should pause a print — and what does that choice
cost in false alarms, missed failures, latency, and money?**

U1 PrintSight Eval is a deterministic benchmark and verification harness for
camera-based 3D-print failure detection, built for the Snapmaker U1 Innovation
Fund Phase 2. The project measures whether a print-monitoring model can turn a
frame — or a frame plus a reference image and telemetry — into a defect type,
severity, recommended action, confidence, and evidence. The grader is code-based
and deterministic. There is no LLM judge deciding its own benchmark.

**Public pilot: 61 tasks, 42 source groups, six models.**
[Run the Kaggle notebook](https://www.kaggle.com/code/papajams/when-92-accuracy-isn-t-enough-3d-printer-ai) or open the [offline copy](kaggle/printsight.ipynb). Change the cost of a missed pause in section 3. With the other prices fixed at their defaults, Sonnet and Gemini tie at eight unnecessary inspections per missed pause. These are illustrative costs, not measured dollars.

The notebook recomputes metrics from aggregate counts, not individual labels. For row-level evidence see the [six-model report](results/seed_frontier_report.md), [detail comparison](results/seed_detail_ablation_report.md) and [source licenses](tasks/seed/ATTRIBUTION.md). The earlier two-model scorecard below remains the original pilot snapshot. The [Harbor proof of concept](harbor/README.md) covers five tasks, not the entire benchmark.

The applicant reported [submitting to the Kaggle Benchmark Fund](KAGGLE_FUND.md). No funding decision is recorded. Four U1 positives come from one incident. Labels are not independently adjudicated and this is not a validated hardware controller.

[Preview the visual revision](results/kaggle_field_notes.png) · [Independent review plan](outreach/INDEPENDENT_REVIEW.md). Kaggle version 2 ran in 23.3 seconds and rendered all six visuals; see the [publication record](EXTERNAL_ACTIONS.md). Run it offline with Python and Matplotlib. To rebuild from the frozen runs, install `nbformat` and run `python3 u1-printsight/make_kaggle_notebook.py` from the repository root, then use the pinned Ruff formatter. Do not push the private-by-default kernel metadata over the public notebook.

![Seed evidence sheet: U1/SKZ hard negatives and positives with the pilot measurement snapshot](results/seed_evidence_sheet.jpg)

## What exists now

- `u1_printsight/schema.py` — task/output vocabulary and consistency policy,
  including prediction-only `indeterminate`, structured evidence detail,
  telemetry null reasons, and controlled print states added after U1 Doctor
  critique.
- `validate_tasks.py` — task schema, duplicate ID, and asset-existence checks.
- `u1_printsight/grader.py` + `grader.py` — deterministic scoring and report generation.
- `selftest.py` — reference/null/inconsistent grader validation plus offline baseline checks.
- `run_baselines.py` — constant-action and image-difference baselines with cost/latency fields.
- `run_vision.py` — optional OpenAI-compatible vision-model runner with resume, JSON parsing, token/cost capture, and an explicit paid-API acknowledgement flag.
- `make_audit_sheets.py` — reproducible labelled contact sheets for human label review in `results/audit_sheets/`.
- `audit_upstream_coverage.py` — reproducible upstream-pool coverage audit showing why more healthy U1 frames would not solve positive-event diversity.
- `SUBMISSION.md` — consolidated public judge-facing overview for the Innovation Fund submission.
- `COMPETITIVE_POSITIONING.md` — contemporary/prior-art review and claim boundaries used in the submission.
- `INTEGRATION.md` — adapter contract for monitoring tools to export gradeable predictions.
- `examples/monitor-quickstart/` — ten-minute integration walkthrough using a small frozen prediction excerpt and committed example report.
- `VALIDATION_PROTOCOL.md` — planned owner-controlled U1 capture/labeling/evaluation protocol; explicitly not evidence yet.
- `tasks/fixtures/` — four tiny synthetic schematic tasks used only to test the harness.
- `tasks/seed/` — 61 real-image pilot tasks:
  - 22 Snapmaker U1 chamber-camera frames (18 reviewed clean negatives, 4 spaghetti/print-kill frames from one loose-filament event);
  - 39 SKZ platform-camera frames (19 spaghetti, 4 underextrusion, 16 negatives);
  - five real failure-progression reference-frame pairs for the reference-arm pilot.
- `build_seed.py` + `seed_manifest.json` — targeted, pinned reconstruction of the seed corpus without downloading multi-GB dataset archives.
- `make_evidence_assets.py` — reproducible cover/evidence-sheet generation with attribution notices.
- `JUDGES.md` + `scripts/judge_smoke.sh` — five-minute no-key judge verification path that writes only to a temporary directory.
- `results/frozen_evidence_manifest.json` + `verify_frozen_evidence.py` — SHA-256 verification that frozen seed/prediction inputs have not been mutated.
- `analyze_statistics.py` — deterministic group-cluster bootstrap intervals, naive Wilson reference intervals, and paired model comparisons.
- `tasks/seed/scenario_annotations.jsonl` + `analyze_scenarios.py` — manually curated U1 hard-negative scenario tags and sponsor-relevant coverage/error slicing.
- `build_evidence_explorer.py` — portable static no-key HTML evidence explorer with embedded review thumbnails, plus a shareable scorecard image.
- `make_label_audit_packet.py` + `analyze_label_audit.py` — blinded 30-row audit packet generator and agreement/adjudication analyzer.
- `make_integration_review_packet.py` — ten-row input-only packet and adapter skeleton for adjacent-builder critique or export.
- `REFERENCE_ARM.md` + reference ablation tooling — controlled experiment design; schema support exists, but a reference-frame benefit is not claimed before the ablation is run.
- `HARDWARE_ACCEPTANCE_TARGETS.md` — quantified independent-event and scenario targets for owner-controlled U1 validation.
- `EXTERNAL_ACTIONS.md` — explicit approval-gated public/outreach/paid actions; nothing external has been executed silently.
- `results/` — generated fixture/seed reports, frozen hosted-run ledgers, coverage audit, failure-mode analysis, statistics, scenario slices, evidence explorer, and visual evidence assets.

## Quick start

```bash
python3 -m pip install -r u1-printsight/requirements.txt

# Run the five-minute no-key judge smoke path. It writes only to a temporary directory.
bash u1-printsight/scripts/judge_smoke.sh

# Or run the underlying fixture validation directly.
python3 u1-printsight/selftest.py --output-dir /tmp/u1-printsight-selftest

# Validate the licensed real-image seed.
python3 u1-printsight/validate_tasks.py u1-printsight/tasks/seed/tasks.jsonl

# Reproduce the committed combined report from frozen baseline and hosted-run
# ledgers. This does not overwrite evidence or require any paid API key.
python3 u1-printsight/grader.py \
  --tasks u1-printsight/tasks/seed/tasks.jsonl \
  --predictions u1-printsight/results/seed_constant_predictions.jsonl \
                u1-printsight/results/seed_image_diff_predictions.jsonl \
                u1-printsight/results/seed_nemotron-nebius_predictions.jsonl \
                u1-printsight/results/seed_glm-flash-nebius_predictions.jsonl \
  --report /tmp/u1-printsight-seed-report.md

# Optionally regenerate the two offline baseline ledgers in /tmp. Their scoring
# outputs should match, but latency values naturally vary with the local machine.
python3 u1-printsight/run_baselines.py \
  --tasks u1-printsight/tasks/seed/tasks.jsonl \
  --baseline constant-continue \
  --out /tmp/u1-printsight-constant-predictions.jsonl
python3 u1-printsight/run_baselines.py \
  --tasks u1-printsight/tasks/seed/tasks.jsonl \
  --baseline image-diff \
  --out /tmp/u1-printsight-image-diff-predictions.jsonl

# Regenerate group-aware statistical intervals and U1 scenario slices.
python3 u1-printsight/analyze_statistics.py \
  --tasks u1-printsight/tasks/seed/tasks.jsonl \
  --predictions u1-printsight/results/seed_nemotron-nebius_predictions.jsonl \
                u1-printsight/results/seed_glm-flash-nebius_predictions.jsonl \
  --out /tmp/u1-statistics
python3 u1-printsight/analyze_scenarios.py \
  --tasks u1-printsight/tasks/seed/tasks.jsonl \
  --annotations u1-printsight/tasks/seed/scenario_annotations.jsonl \
  --predictions u1-printsight/results/seed_nemotron-nebius_predictions.jsonl \
                u1-printsight/results/seed_glm-flash-nebius_predictions.jsonl \
  --out /tmp/u1-scenarios

# Regenerate the static evidence explorer and shareable scorecard.
python3 u1-printsight/build_evidence_explorer.py

# Regenerate the cover and evidence sheet.
python3 u1-printsight/make_evidence_assets.py

# Regenerate the upstream-pool coverage audit.
python3 u1-printsight/audit_upstream_coverage.py

# Reproduce the small monitor-integration mechanics example. This is a schema
# and report walkthrough, not benchmark evidence.
python3 u1-printsight/grader.py \
  --tasks u1-printsight/tasks/seed/tasks.jsonl \
  --predictions u1-printsight/examples/monitor-quickstart/predictions.jsonl \
  --report /tmp/u1-printsight-monitor-quickstart.md
```

## Current baseline result — pilot seed, not a headline benchmark

From `results/seed_report.md` on 61 pilot tasks:

| model | row exact | group-macro exact | false alarm | missed defect | missed print-kill | Youden J |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| constant-continue | 0.557 | 0.524 | 0.000 | 1.000 | 1.000 | 0.000 |
| image-diff | 0.557 | 0.524 | 0.000 | 0.815 | 0.957 | 0.185 |

This is a floor/self-check, not evidence that print monitoring works. Exact
accuracy is dominated by clean negatives because the constant baseline always
answers clean/continue. The image-difference baseline flags all five paired
failures as changed, but four only as `other/unsafe_unknown/inspect` rather
than print-kill spaghetti; it still misses every unpaired failure by
construction.
The report also includes group-macro exact accuracy, all-in-group exact
accuracy, confidence split by correctness, and defect-type confusion matrices
so several frames from one print event cannot silently dominate the row-level
result.
The slice tables in the same report make the domain imbalance visible: U1 exact
accuracy is 0.818 because 18 of 22 U1 tasks are clean negatives, while SKZ exact
accuracy is only 0.410 because that slice contains most of the defect positives.
That negative result is exactly why the benchmark needs reference coverage and
stronger vision baselines before strong claims are made. Prediction rows also
carry `latency_ms` and `cost_usd`; the JSON/Markdown reports aggregate them so
later vision-model runs cannot hide cost or latency behind accuracy numbers.

## Human label audit

Generate or inspect the review sheets with:

```bash
python3 u1-printsight/make_audit_sheets.py
```

The sheets in `u1-printsight/results/audit_sheets/` intentionally show the current labels, source group, printer domain, and image filename. They are a review aid, not blind evaluation evidence. A first agent-assisted audit pass is recorded in `results/audit_sheets/AUDIT_REVIEW.md`:

- four U1 loose-filament frames were corrected from `stringing/recoverable` to `spaghetti/print_kill` after full-resolution review;
- the seed now has **zero scored cosmetic-stringing examples** even though `stringing` remains in the output vocabulary;
- frame-pair references are failure-progression references, not guaranteed clean templates;
- the original 20-task smoke predictions changed substantially when regraded against the corrected labels, demonstrating why label audit must precede benchmark claims.

Independent human/expert audit is still recommended before strong public claims. Pay particular attention to U1 clean negatives with complex geometry, frame-level conversion of SKZ object-detection labels, and ambiguous sparse/priming geometry.

A blinded audit workflow now exists: `make_label_audit_packet.py` generates a 30-row stratified packet across 25 source groups, with contact sheets, full-resolution audit-ID-renamed images, instructions, and a response template; `analyze_label_audit.py` computes agreement, Cohen's kappa, disagreements, and adjudication inputs. See [`audit/LABEL_AUDIT_PACKET.md`](audit/LABEL_AUDIT_PACKET.md). **No external audit response has been received yet**, so the current labels remain pilot labels.

## Vision-model pilot result — 61-task audited seed

Two approved low-detail vision evaluations have been completed through **Nebius Token Factory** at temperature 0. Run provenance and cost accounting are in `results/seed_nemotron-nebius_run.json` and `results/seed_glm-flash-nebius_run.json`; the combined deterministic report is `results/seed_report.md`; curated failure-mode analysis is in `results/VISION_FAILURE_MODES.md`.

| model | row exact | group-macro exact | type acc | action acc | false alarm | missed defect | missed print-kill | Youden J | mean latency | total cost |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| constant-continue | 0.557 | 0.524 | 0.557 | 0.557 | 0.000 | 1.000 | 1.000 | 0.000 | 0.000 ms | $0.0000 |
| image-diff | 0.557 | 0.524 | 0.557 | 0.574 | 0.000 | 0.815 | 0.957 | 0.185 | 7.930 ms | $0.0000 |
| Nemotron Super VL | 0.836 | 0.804 | 0.836 | 0.852 | 0.029 | 0.185 | 0.217 | 0.785 | 4839.469 ms | $0.1100 |
| GLM-5.3-Flash | 0.754 | 0.708 | 0.836 | 0.918 | 0.176 | 0.037 | 0.000 | 0.786 | 13697.143 ms | $0.0590 |

Both hosted runs completed 61/61 rows with no API or parse errors. The comparison is genuinely useful, but the headline numbers are easy to misread:

- exact accuracy is inflated by 34 clean negatives and 23 spaghetti positives; the seed has only four underextrusion positives and no scored stringing examples;
- row-level exact accuracy still overstates event-level robustness: Nemotron drops to 0.804 group-macro exact (0.786 all-in-group exact), while GLM drops to 0.708 group-macro exact (0.690 all-in-group exact);
- confidence separation is limited: Nemotron mean confidence is 0.932 when exactly correct versus 0.870 when wrong; GLM is 0.793 versus 0.657, so raw confidence should not be treated as a safe abstention threshold without calibration;
- Nemotron was more conservative: only 1/34 clean false alarms, but it missed 5/27 defective tasks and 5/23 print-kill tasks, and it named underextrusion correctly in **0/4** cases;
- GLM was cheaper and much more sensitive: it missed only 1/27 defective tasks and its pause intervention was not missed on any print-kill-labeled task, but it false-alarmed on 6/34 clean negatives and often under-escalated print-kill severity to recoverable, which is why its exact accuracy is lower despite equal defect-type accuracy;
- GLM's mean latency was about 2.8× Nemotron's in this endpoint/configuration;
- both models reached 0.955 exact accuracy on the U1 slice, but that slice is 18/22 clean negatives and all four positives are one physical event, so it is not evidence of broad U1 generalization;
- the five frame-pair tasks use contaminated failure-progression references, so they do not measure the benefit of a clean known-good reference template; controlled stripped-reference tooling now exists in `REFERENCE_ARM.md`, but the paid ablation has not been run and no reference-frame benefit is claimed;
- combined list-price cost was **$0.16902** ($0.109970 Nemotron + $0.059050 GLM), computed from returned token usage and Nebius catalog prices rather than a reconciled invoice. Completion-token usage was high relative to the short visible JSON, consistent with endpoint-side reasoning tokens being billed.

Running a vision model uploads seed images to the configured OpenAI-compatible endpoint and may cost money, so it requires an explicit owner decision even when an API key is already present in the environment.

```bash
python3 -m pip install -r u1-printsight/requirements-vision.txt
EVAL_API_KEY=... python3 u1-printsight/run_vision.py \
  --tasks u1-printsight/tasks/seed/tasks.jsonl \
  --model nvidia/Nemotron-3.5-Super-VL \
  --image-detail low \
  --temperature 0 \
  --base-url https://api.tokenfactory.nebius.com/v1 \
  --out u1-printsight/results/seed_nemotron-nebius_predictions.jsonl \
  --i-understand-paid-api
```

Prediction rows include token usage, latency, cost where the model price is known, raw output, endpoint provenance, and parse errors. Low-detail inference is a screening/comparison arm, not the final resolution or production-monitoring arm.

## Rebuilding the seed corpus

```bash
python3 u1-printsight/build_seed.py
```

The script downloads the upstream 1 MiB label manifest and only the curated
images in `seed_manifest.json` — about **18 MiB across 65 images** — pinned to
upstream revision `4e51f01634fd54ff2a70c9d4158d6e461da83eff`. It verifies each
image SHA-256 against the upstream manifest. Do not replace this with a bulk
archive download; the point is targeted extraction.

## Statistical uncertainty and U1 hard negatives

`results/statistics/statistical_analysis.md` adds deterministic cluster-bootstrap intervals over source groups and paired model comparisons. The key caution is that Nemotron's exact-accuracy advantage over GLM is not statistically decisive on this small seed (difference 0.082, cluster CI approximately -0.030 to 0.209), while the operating-point differences are sharper: Nemotron's false-alarm rate is lower (difference -0.147, CI approximately -0.300 to -0.040) and its missed print-kill rate is worse (difference 0.217, CI approximately 0.062 to 0.409). That strengthens rather than weakens the central claim: the benchmark is about choosing a harm tradeoff, not crowning a single winner.

`results/scenarios/u1_scenario_analysis.md` slices the U1 rows by manually curated hard-negative scenario tags. It shows zero false alarms from either model on 17 tagged clean U1 hard negatives for Nemotron and one GLM false alarm on a high-exposure/low-light row, but it also explicitly marks absent coverage: normal toolchange/parking, prime-tower/purge behavior, and occlusion/motion blur are not present in the pilot. Those absences are hardware-validation targets, not results.

## Upstream coverage audit

Run `python3 u1-printsight/audit_upstream_coverage.py` or read `results/UPSTREAM_COVERAGE_AUDIT.md`. The important result is negative but decision-relevant: the pinned upstream pool has 435 U1 rows, but 421 are healthy, 7 are empty-bed idle frames, and 7 are uncertain. The only multi-candidate failure-like U1 group is one physical loose-filament event; the pool does not contain diverse independently verified U1 failure events. Adding more healthy U1 frames would inflate clean-negative accuracy without solving U1-positive diversity. This is a central reason owner-controlled U1 data collection requires hardware sponsorship.

## Static evidence explorer and integration review

`results/evidence_explorer.html` is a static portable no-key clickable explorer for individual rows: filter false alarms, missed print-kill interventions, U1 hard negatives, defect classes, and scenario tags; inspect the actual image, truth, prediction, confidence, evidence, cost, latency, and provenance. `results/shareable_scorecard.jpg` is the single-image public summary.

For adjacent builders, `make_integration_review_packet.py` creates a ten-row input-only packet plus executable adapter skeleton and feedback template. See [`INTEGRATION_REVIEW.md`](INTEGRATION_REVIEW.md). U1 Doctor author SirStormz provided the first substantive written critique on 2026-12-23; the additive v0.3 schema revision implements the four contract improvements he identified without mutating frozen v0.2 evidence. No builder has yet run the ten-row packet or shipped an adapter, so integration is externally critiqued and improved but not yet externally adopted.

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
  examples. A first audit pass is complete, but independent human/expert audit
  is still recommended before strong public claims.
- The corpus is small, camera-biased, sequence-biased, and not a valid measure
  of real-time printer control performance.

## Scope boundaries

This project is measurement infrastructure. It does not pause or control a
printer, modify firmware, or claim production monitoring readiness. Hardware
validation on a U1 is a separate sponsorship milestone. Contemporary and
prior-art positioning is documented in [COMPETITIVE_POSITIONING.md](COMPETITIVE_POSITIONING.md);
the short version is that PrintSight is an evaluation harness for monitoring
tools, not another monitor and not the first print-defect benchmark.

The consolidated public submission overview is [`SUBMISSION.md`](SUBMISSION.md).
