# Snapmaker U1 submission draft — U1 PrintSight Eval

Form-ready copy for the Phase 2 forum template. This is a **draft**, not a claim of finished implementation. Replace every bracketed slot with measured evidence before posting. Strategy and gates: [snapmaker-u1-innovation-fund.md](snapmaker-u1-innovation-fund.md). Cleaner current post copy is in [FORUM_POST_SNAPMAKER_U1.md](FORUM_POST_SNAPMAKER_U1.md); use that as the paste source after final owner review.

## Administrative answers

### I have read and understood all rules of the Innovation Fund Phase 2

on

### I consent to my project information (username, project cover, summary, etc.) being publicly displayed for review and showcase

on

### Username (for public display)

`[forum username]`

### Project name

**U1 PrintSight Eval**

### Project URL

`https://github.com/sneldao/soldersight/tree/main/u1-printsight`

Canonical package URL. Confirmed on Dec 14: the directory is public on GitHub, and the forum composer accepted the URL and rendered a GitHub preview card in a discarded draft. That does **not** prove the server-side spam filter will accept final submission because no post was submitted; use the existing repo rather than creating a fresh GitHub repo late because new links have triggered the forum spam filter.

### Project cover

Draft asset: `u1-printsight/results/cover_draft.jpg` (1200×630), generated reproducibly by `u1-printsight/make_evidence_assets.py`.

It uses real licensed seed frames, states the pilot limitation on the image, and does not imply that we own or have validated a physical U1. Before posting, inspect the rendered image and keep `u1-printsight/results/EVIDENCE_ASSETS.md` attribution with the repo.

### Project Category

**Software**

Recommended tags: `software`, `U1-Sponsorship`.

### Open Source Status

**Open Source**

Original SolderSight/U1 PrintSight software and documentation are MIT-licensed. Third-party seed images and derived annotations remain under their own per-row licenses, including CC-BY-4.0 and CC-BY-SA-4.0, with attribution and ShareAlike notices preserved in `u1-printsight/tasks/seed/ATTRIBUTION.md`.

### Please specify the open source license used by this project

**MIT for original software/documentation; dataset images/annotations remain under their documented per-row CC licenses**

### Cash Fund or U1 Hardware Sponsorship

**U1 Hardware Sponsorship**

### Originality

**Improvement / optimization based on an existing project**

### If based on an existing project — your independent contribution

U1 PrintSight Eval adapts evaluation methods from my prior SolderSight project: deterministic visual-inspection tasks, reference/no-reference comparisons, false-alarm analysis, correction measurement, and independent verification. SolderSight itself is PCB inspection infrastructure and is **not** being presented as a finished U1 product.

The new contribution for this competition is the additive-manufacturing and U1-specific layer:

- a print-failure task and label schema (`u1-printsight/SCHEMA.md`);
- a licensed pilot seed benchmark of real print frames with clean and defective cases (`u1-printsight/tasks/seed/`);
- a deterministic grader, clean-room selftest, and validators for defect type, severity, recommended action, confidence, consistency, and evidence;
- constant and reference-frame image-difference baselines, plus an OpenAI-compatible vision-model runner that requires explicit paid-API acknowledgement and records cost/latency/raw output;
- group-macro robustness, all-in-group exact scoring, confidence/correctness separation, and defect-type confusion matrices so multi-frame events cannot silently inflate row-level accuracy;
- an upstream coverage audit showing why the available U1 data cannot solve positive-event diversity without owner-controlled capture;
- task metadata for printer domain, capture geometry, label provenance, layer, active toolhead, toolchange windows, and print state;
- a validation protocol for the U1 chamber camera and stock printer behavior (`u1-printsight/VALIDATION_PROTOCOL.md`);
- integration documentation so monitoring projects such as U1 Guardian or U1 PrintGuard can be evaluated rather than duplicated.

### Is it a paid project?

No

## Project Summary draft

**U1 PrintSight Eval is a benchmark and verification harness for camera-based print-failure detection on the Snapmaker U1.**

AI print monitoring is only useful if we can measure when it works. A detector that catches spaghetti but false-alarms on normal toolchanges is not safe to trust with unattended printing. PrintSight treats failure detection as an evaluated manufacturing decision: a frame or short clip, optionally paired with a reference frame and printer telemetry, must produce a defect type, severity, recommended action, confidence, and evidence. A deterministic grader scores the answer against labeled examples — no LLM judge deciding its own benchmark.

The project builds on evaluation methods I developed for SolderSight, a PCB visual-inspection benchmark and triage system. That prior work showed why this measurement layer matters: strong vision models can over-flag clean manufacturing inputs, miss fatal defects, and state high confidence even when wrong. For the U1, the same question is sharper because normal operation includes four toolheads, toolchanges, multicolor material transitions, nozzle parking, prime-tower motion, and chamber-camera lighting shifts.

The initial competition deliverable is a working seed benchmark. The pilot infrastructure exists now:

- a licensed real-image print-failure task corpus, including clean-print negatives — **61 pilot tasks across 42 source groups as of Dec 14**;
- deterministic grader, selftest, and reproduction commands;
- image-only and reference-frame evaluation arms, with telemetry-conditioned arms where data permits;
- constant and image-difference baselines, plus owner-approved full-pilot vision runs for two hosted models;
- false-alarm, missed print-kill, confidence, cost, latency, group-robustness, and confusion-matrix analysis;
- dataset cards with license, source, capture geometry, label provenance, upstream-pool coverage, and U1 domain-mismatch notes;
- a documented first audit pass, including correction of four mislabeled U1 loose-filament rows;
- integration schema for print-monitoring tools.

I am applying for **U1 Hardware Sponsorship** because the missing evidence is specifically owner-controlled U1 evidence. A small number of licensed third-party U1 frames can seed the visual domain, but public datasets cannot establish stock-firmware camera access, live frame timing, repeatable lighting/filament conditions, toolchange artifacts synchronized with telemetry, four-toolhead state, or controlled multicolor failure appearance. With a U1 I would validate the benchmark on stock firmware, build a clean-print negative corpus, record controlled sacrificial failures, and publish a U1-specific version other monitoring projects can test against.

### Ecosystem positioning

This is not a printer-control system and does not modify firmware. It is measurement infrastructure intended to complement monitoring tools such as U1 Guardian, U1 PrintGuard, U1 Doctor, hanye, or vendor detection systems rather than duplicate them. Guardian-like incident video, Doctor-like telemetry bundles, or PrintGuard-like detector outputs can all be adapted into the same gradeable prediction format. U1 Dry Run and Purge Ledger validate aspects of the file/firmware before printing; PrintSight evaluates visual decisions during printing.

It is also not presented as the first print-defect benchmark. Academic datasets and YOLO-style detectors already exist. The narrower contribution here is decision-level evaluation for printer monitoring: defect type, severity, recommended action, consistency, confidence, cost, latency, false alarms, missed print-kill events, reference-frame use, and U1 transfer risk in one reproducible harness. Detailed contemporary/prior-art positioning is in `u1-printsight/COMPETITIVE_POSITIONING.md`.

## Current status section draft

Use this only after replacing bracketed slots with facts. Current verified pilot status as of Dec 14:

- Implemented and reproducible now: task schema, JSONL validator, deterministic grader, clean-room selftest, constant baseline, reference-frame image-difference baseline, dataset card, attribution, provenance, SHA256-pinned seed builder, integration contract, draft evidence assets, and an optional paid-API vision runner. Final submission must add the exact pushed commit hash.
- Pilot seed corpus: **61 real-image tasks across 42 source groups** spanning `none` (34), `spaghetti` (23), and `underextrusion` (4). `stringing` remains in the vocabulary but has **zero scored examples** in this seed; licenses/provenance documented in `u1-printsight/tasks/seed/ATTRIBUTION.md` and `u1-printsight/DATASET_CARD.md`.
- Domain split: **22 upstream-labeled Snapmaker U1 chamber-camera frames** and **39 non-U1 SKZ platform-camera frames**. The U1 rows are visually useful but legacy/unverified upstream and must not be described as owner-controlled validation.
- Reference coverage: **five pilot frame pairs**; the other 56 tasks are single-frame. The reference frames are failure-progression references, not guaranteed clean templates.
- Label audit: two upstream underextrusion rows whose visible frames looked smooth were removed; a poor-first-layer candidate was excluded because the image did not support the label. A first audit pass also corrected four U1 loose-filament rows from recoverable stringing to print-kill spaghetti. This is documented as upstream/pilot label noise, not hidden.
- Measured baseline floor: the constant baseline reaches 0.557 exact accuracy only because clean/continue is the majority class, while missing every defective case; the image-diff baseline also reaches 0.557 exact accuracy with zero false alarms, misses 81.5% of defective cases overall, but detects all five reference-paired failures as changed while usually failing to name the exact defect/severity. These are baseline diagnostics on a small pilot, not evidence that print monitoring is solved.
- Measured vision pilot: `nvidia/Nemotron-3.5-Super-VL` and `zai-org/GLM-5.3-Flash` through Nebius Token Factory each completed 61/61 low-detail tasks with no parse/API errors. Nemotron reached row exact accuracy 0.836 and group-macro exact 0.804, with false alarm 1/34, missed defect 5/27, mean latency 4.839 s, estimated cost $0.109970. GLM reached row exact accuracy 0.754 and group-macro exact 0.708, with false alarm 6/34, missed defect 1/27, mean latency 13.697 s, estimated cost $0.059050. The comparison exposes a real operating tradeoff — conservative precision versus sensitive but noisy detection — rather than a single winner.
- Important failure evidence: Nemotron named underextrusion correctly in 0/4 cases; GLM named it in 2/4 but often under-escalated print-kill severity. Mean confidence was only modestly separated for Nemotron (0.932 exactly correct versus 0.870 wrong) and wider but still uncalibrated for GLM (0.793 versus 0.657). Both models reached 0.955 exact accuracy on the U1 slice, but that slice is mostly clean negatives and all four U1 positives are one physical event, so this is not broad U1 validation.
- Upstream coverage audit: the pinned upstream pool contains 435 U1 rows, but 421 are healthy, 7 empty-bed idle, and 7 uncertain; it does not contain diverse independently verified U1 failure events. This is concrete evidence for why owner-controlled U1 capture is necessary rather than a claim that more public rows would solve the problem.
- Not yet validated: owner-controlled U1 chamber-camera footage, stock firmware camera behavior, U1 telemetry timing, four-toolhead-specific artifacts, broad clean-reference pairing, high-detail inference, additional model families, final-scale corpus quality, cosmetic stringing, and production monitoring readiness.
- Synthetic data: none in the current pilot seed.

## Why hardware sponsorship is needed

A physical U1 is required to validate:

1. owner-controlled chamber-camera viewpoint, resolution, distortion, compression, lighting, live capture quality, and access behavior;
2. frame timing relative to layer changes and toolchanges, synchronized with available telemetry;
3. normal false-alarm triggers: toolhead parking, prime-tower movement, color changes, enclosure lighting, and occlusion;
4. U1 telemetry available through stock or documented interfaces;
5. four-toolhead and multicolor-specific defects;
6. transfer of thresholds learned from non-U1 public datasets.

Planned first six weeks after receiving the printer:

1. stock setup, read-only capture, camera/telemetry inventory;
2. normal single-color and multicolor prints for clean-negative data;
3. controlled non-destructive anomaly capture;
4. controlled sacrificial failure prints;
5. benchmark transfer evaluation on U1 footage;
6. public U1 benchmark release, integration examples, and replication guide.

No deliberate collision, overheating, firmware interference, or safety-system interference is part of the validation plan.

## Evidence reply draft

Keep the main post compact, then add one evidence reply after posting:

1. benchmark card: task counts, classes, source/license table;
2. reproduction block: exact commands and commit hash;
3. baseline/vision table: row and group-macro accuracy, false alarm, missed print-kill, confidence separation, cost, latency, and confusion-matrix link;
4. two or three visual examples, including one clean negative and one difficult failure;
5. known limitations and what real U1 validation will test;
6. explicit invitation for monitoring-project authors to use or critique the schema.

## Pre-posting checklist

- [ ] Project URL points at the existing public repo's U1 package or README section; no last-minute fresh repository unless necessary.
- [ ] License decision is final and consistent across form/repo.
- [ ] Originality is marked **Improvement / optimization based on an existing project**.
- [ ] README states what is proven now vs awaiting U1 validation.
- [ ] Grader selftest passes from a clean checkout.
- [ ] No unlicensed images are redistributed.
- [ ] No downloaded dataset bulk is committed accidentally.
- [ ] No private API keys or dataset URLs with credentials are present.
- [ ] Cover image does not imply a physical U1 we do not have.
- [ ] Post is submitted by Dec 21 if possible, and no later than Dec 22 except for organizer/link blockage.
