# U1 PrintSight Eval — Snapmaker Innovation Fund submission

**Track:** U1 Hardware Sponsorship · **Category:** Software · **Status:** working pre-hardware pilot, updated 2026-12-23

**Forum submission:** [posted 2026-12-14](https://forum.snapmaker.com/t/u1-printsight-eval-test-print-failure-ai-before-unattended-printing/44960)

**45-second film (unlisted YouTube):** https://www.youtube.com/watch?v=V3Bf7kFQegA — real U1 chamber frames and seed evidence on screen; all numbers match `results/seed_report.md`. The same MP4 is attached to the forum thread.

## The decision problem

**The sensitive model caught every print-kill intervention — but false-alarmed on 6 of 34 clean frames. The more precise model false-alarmed only once — but missed 5 of 23 print-kill interventions. Which one should pause your printer?**

U1 PrintSight Eval exists because “the AI detected something” is not a measurement. It is a deterministic benchmark and verification harness for camera-based print-failure detection. A frame or frame pair, plus telemetry when available, must produce a defect type, severity, recommended action, confidence, and evidence. Code scores the answer; no LLM judge grades its own benchmark.

The goal is not to replace print monitors. It is to give monitoring projects and advanced users a shared way to measure false alarms, missed print-kill interventions, confidence quality, cost, latency, reference-frame use, group leakage, and U1 transfer risk before trusting unattended detection.

## What exists now

- **61 licensed real-image tasks across 42 source groups:** 34 clean negatives, 23 spaghetti positives, and 4 underextrusion positives.
- **22 Snapmaker U1 chamber-camera frames** plus 39 licensed non-U1 SKZ platform-camera frames used for defect diversity.
- Task schema, JSONL validator, deterministic grader, clean-room selftest, constant baseline, reference-frame image-difference baseline, integration contract, validation protocol, provenance, attribution, dataset card, audit sheets, and reproduction commands.
- Two completed low-detail hosted vision evaluations through Nebius Token Factory at temperature 0: **61/61 rows each, with no parse/API errors**.
- Group-macro and all-in-group exact scoring, confidence split by correctness, defect-type confusion matrices, printer-domain and modality slices, cost/latency reporting, and an upstream coverage audit.
- A five-minute no-key judge smoke path (`bash u1-printsight/scripts/judge_smoke.sh`) that verifies SHA-256 frozen-evidence hashes and writes only to a temporary directory.
- Deterministic group-cluster bootstrap intervals and paired model-comparison uncertainty in `results/statistics/statistical_analysis.md`.
- Manual U1 hard-negative scenario tags and coverage/error slices in `results/scenarios/u1_scenario_analysis.md`; the absent scenarios are explicit hardware-validation targets.
- A portable static no-key evidence explorer (`results/evidence_explorer.html`) and shareable scorecard (`results/shareable_scorecard.jpg`).
- A blinded 30-row independent label-audit packet generator/scorer and a ten-row input-only adjacent-builder integration-review packet. Blind-audit requests are awaiting reviewer responses. U1 Doctor author SirStormz returned the first substantive integration critique on 2026-12-23, and the additive v0.3 schema revision implements the four contract improvements he identified without mutating frozen v0.2 evidence.
- Controlled stripped-reference ablation tooling. Because that experiment has not yet been run, reference-frame support is schema/evaluation plumbing rather than a demonstrated benefit.

## Measured pilot

Low image detail, temperature 0, Nebius Token Factory. Exact accuracy requires defect type, severity, and recommended action all to match.

| model | row exact | group-macro exact | all-in-group exact | false alarms | missed defects | missed print-kill intervention | mean latency | estimated cost |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| constant baseline | 0.557 | 0.524 | 0.524 | 0/34 | 27/27 | 23/23 | ~0 s | $0 |
| image-diff baseline | 0.557 | 0.524 | 0.524 | 0/34 | 22/27 | 22/23 | 0.008 s | $0 |
| Nemotron Super VL | 0.836 | 0.804 | 0.786 | 1/34 | 5/27 | 5/23 | 4.839 s | $0.109970 |
| GLM-5.3-Flash | 0.754 | 0.708 | 0.690 | 6/34 | 1/27 | 0/23 | 13.697 s | $0.059050 |

This is an operating-point tradeoff, not a simple winner. Nemotron was more conservative and exact, but named underextrusion correctly in 0/4 cases and turned 3 spaghetti rows clean. GLM detected every spaghetti row as abnormal, though it shifted 2 to blobbing, and it false-alarmed 6 clean rows as stringing, underextrusion, or detachment.

Confidence is not yet a safe unattended-pause threshold. Mean confidence for Nemotron was 0.932 when exactly correct versus 0.870 when wrong; GLM was 0.793 versus 0.657. There is signal, especially for GLM, but not enough separation to treat raw confidence as calibrated.

The new group-aware uncertainty analysis makes the evidence more precise rather than more inflated. Nemotron's exact-accuracy advantage over GLM is not statistically decisive on this small correlated seed (difference **0.082**, cluster bootstrap 95% CI approximately **-0.030 to 0.209**). The harm split is clearer: Nemotron's false-alarm rate is lower (difference **-0.147**, CI approximately **-0.300 to -0.040**) while its missed print-kill rate is worse (difference **0.217**, CI approximately **0.062 to 0.409**). This is exactly the operating-point measurement the benchmark exists to expose.

U1 scenario slicing adds a sponsor-relevant negative result: across 17 tagged clean U1 hard negatives, Nemotron had zero false alarms and GLM had one, on a high-exposure/high-contrast row. But normal toolchange/parking, prime-tower/purge behavior, and occlusion/motion blur are **absent** from the public pilot data. Those are not hidden caveats; they are explicit first hardware-validation targets.

Both hosted models reached 0.955 row exact accuracy on the small U1 slice, but that is **not** broad U1 validation: most U1 rows are clean negatives, and all four U1 positives are frames from one physical loose-filament event.

## What another U1 builder can use today

- Smoke-test a detector prompt or model against the frozen 61-task corpus before trusting it.
- Follow the [`examples/monitor-quickstart/`](examples/monitor-quickstart/README.md) walkthrough to grade a small frozen prediction excerpt and inspect the resulting operating-point report.
- Export monitor decisions in the [`INTEGRATION.md`](INTEGRATION.md) JSONL format and grade them locally without sharing private telemetry; the v0.3 contract distinguishes abnormal-but-untyped `other` from prediction-only `indeterminate` (“cannot tell”), supports structured visual/telemetry evidence, and records why telemetry is null.
- Compare false-alarm versus missed-print-kill operating points instead of quoting a single accuracy number.
- Use the confusion matrices and failure-mode notes to see where current hosted vision models break.
- Use the upstream coverage audit when designing new U1 data capture rather than assuming public data already covers the machine.
- Inspect individual rows in the static evidence explorer instead of trusting aggregate metrics.
- Review the ten-row input-only integration packet or return criticism of the schema; negative integration feedback is useful ecosystem evidence.

## Why U1 Hardware Sponsorship is needed

Public data cannot finish the job. In the pinned upstream pool, 435 rows are U1 frames, but 421 are healthy, 7 are empty-bed idle frames, and 7 are uncertain. The only multi-candidate failure-like U1 group is one physical loose-filament event. Adding more healthy public frames would mostly inflate clean-negative accuracy rather than create diverse U1 failure evidence.

Owner-controlled hardware is needed to measure or produce:

1. stock-firmware camera access, image quality, compression, exposure, and live capture timing;
2. frame timing relative to layer changes and four-toolhead toolchanges;
3. clean-print negatives covering normal parking, prime-tower motion, enclosure lighting, occlusion, and multicolor transitions;
4. U1 telemetry available through stock or documented interfaces;
5. controlled non-destructive anomalies and sacrificial failure examples across more than one physical event;
6. transfer of thresholds learned from non-U1 public datasets.

Planned first six weeks after receiving a U1:

1. stock setup, read-only capture, camera/telemetry inventory, and safety boundary;
2. normal single-color and multicolor prints for clean-negative data;
3. controlled non-destructive anomaly capture;
4. controlled sacrificial print-kill failure capture and labeling;
5. benchmark transfer evaluation on U1 footage;
6. public U1 benchmark release, integration examples, limitations, and replication guide.

Quantified acceptance targets are now explicit in [`HARDWARE_ACCEPTANCE_TARGETS.md`](HARDWARE_ACCEPTANCE_TARGETS.md): the important unit is independent physical events or print groups, not inflated frame counts. The first credible U1 version targets multiple independent events per key defect class, clean multicolor/toolchange and prime/purge negatives, blind human label review, group-aware uncertainty, and reference-conditioned versus reference-stripped evaluation.

No deliberate collision, overheating, firmware interference, or obstruction of safety systems is part of the validation plan.

## Ecosystem and prior-art position

PrintSight is not another monitoring daemon, printer-control system, or firmware modification. It is measurement infrastructure intended to complement projects such as U1 Guardian, U1 Doctor, U1 PrintGuard, hanye, U1 Dry Run, U1 Spool Sentry, U1 RescueDeck, and vendor monitoring systems.

- Guardian-like incident clips can become benchmark inputs.
- Doctor-like telemetry bundles can become context for telemetry-conditioned tasks. U1 Doctor's author has already supplied concrete telemetry availability/misinterpretation criticism, now reflected in the v0.3 schema.
- PrintGuard- or hanye-like detector outputs can be exported as JSONL and graded against the same tasks.
- Dry Run, Purge Ledger, and Spool Sentry validate aspects of the file/firmware/spool before printing; PrintSight evaluates visual decisions during printing.
- RescueDeck-like systems decide what to do after a failure is known; PrintSight evaluates whether detection/action outputs were correct in the first place.

PrintSight is also not presented as the first print-defect dataset or benchmark. Academic datasets and YOLO-style detectors already exist. The narrower contribution is reproducible decision-level evaluation for printer monitoring, with U1 transfer risk treated as a first-class question. Detailed positioning: [`COMPETITIVE_POSITIONING.md`](COMPETITIVE_POSITIONING.md).

## Current limitations

- Labels are agent-assisted pilot labels after one documented audit pass, not independent expert truth. A blinded 30-row audit packet and scoring harness now exist, but no external audit response has been received yet.
- The U1 slice is mostly clean negatives; all four U1 positives are one physical loose-filament event.
- Cosmetic stringing is in the output vocabulary but has zero scored examples in this seed.
- Only five reference-frame pairs exist, and their references are failure-progression references rather than guaranteed clean templates. Controlled stripped-reference tooling exists, but the paid ablation has not been run; no reference-frame benefit is claimed.
- Underextrusion coverage is only four examples and remains the hardest class.
- Low-detail hosted inference is a screening arm, not production resolution.
- No owner-controlled U1 hardware validation exists yet.
- These results do not prove that either hosted model is safe for unattended printer control.

## Evidence index

- [`README.md`](README.md) — package overview, quick start, measured status.
- [`results/seed_report.md`](results/seed_report.md) — deterministic metrics, slices, group robustness, confidence, confusion matrices, cost, and latency.
- [`results/frozen_evidence_manifest.json`](results/frozen_evidence_manifest.json) — SHA-256 manifest for frozen seed/prediction inputs.
- [`results/VISION_FAILURE_MODES.md`](results/VISION_FAILURE_MODES.md) — curated error analysis.
- [`results/UPSTREAM_COVERAGE_AUDIT.md`](results/UPSTREAM_COVERAGE_AUDIT.md) — why public U1 data cannot solve positive-event diversity.
- [`DATASET_CARD.md`](DATASET_CARD.md) and [`tasks/seed/ATTRIBUTION.md`](tasks/seed/ATTRIBUTION.md) — provenance, licenses, and label-noise boundaries.
- [`SCHEMA.md`](SCHEMA.md) — task/output schema.
- [`INTEGRATION.md`](INTEGRATION.md) — prediction format for monitoring tools.
- [`examples/monitor-quickstart/`](examples/monitor-quickstart/README.md) — small offline integration walkthrough and example report.
- [`VALIDATION_PROTOCOL.md`](VALIDATION_PROTOCOL.md) — owner-controlled U1 validation protocol.
- [`HARDWARE_ACCEPTANCE_TARGETS.md`](HARDWARE_ACCEPTANCE_TARGETS.md) — quantified independent-event and scenario targets.
- [`JUDGES.md`](JUDGES.md) — five-minute no-key judge verification path.
- [`results/statistics/statistical_analysis.md`](results/statistics/statistical_analysis.md) — cluster-bootstrap intervals and paired model comparison.
- [`results/scenarios/u1_scenario_analysis.md`](results/scenarios/u1_scenario_analysis.md) — U1 hard-negative scenario coverage and errors.
- [`results/evidence_explorer.html`](results/evidence_explorer.html) — static portable row-level evidence explorer.
- [`audit/LABEL_AUDIT_PACKET.md`](audit/LABEL_AUDIT_PACKET.md) — blind independent label-audit workflow.
- [`INTEGRATION_REVIEW.md`](INTEGRATION_REVIEW.md) — adjacent-builder critique/export packet and the first U1 Doctor schema review.
- [`REFERENCE_ARM.md`](REFERENCE_ARM.md) — controlled reference-frame ablation plan and claim boundary.
- [`EXTERNAL_ACTIONS.md`](EXTERNAL_ACTIONS.md) — remaining owner-approved public/outreach/paid actions.

The hosted-model prediction rows are frozen ledgers, so reproducing the deterministic report does not require a paid API key. The two offline baselines can be regenerated locally; their classification outputs should match while latency naturally varies by machine.

## License and originality

Original software and documentation are MIT-licensed. Third-party seed images and derived annotations remain under their documented per-row licenses, including CC-BY-4.0 and CC-BY-SA-4.0, with attribution and ShareAlike notices preserved in [`tasks/seed/ATTRIBUTION.md`](tasks/seed/ATTRIBUTION.md).

This is an improvement/adaptation of evaluation methods from the prior SolderSight PCB-inspection project. The new contribution is the additive-manufacturing and U1-specific layer: print-failure schema, licensed real-image seed corpus, deterministic grader/selftest, upstream coverage audit, group-robustness and confusion analysis, baseline and hosted vision evaluations, externally critiqued integration contract, and owner-controlled U1 validation protocol.

The project is not a paid product.
