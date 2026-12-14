# Forum post copy — U1 PrintSight Eval

This is clean copy for the Phase 2 submission form/post. It has **not** been posted. Replace the two remaining bracketed slots only after final owner review: forum username and exact evidence-freeze commit hash.

---

## I have read and understood all rules of the Innovation Fund Phase 2

on

## I consent to my project information (username, project cover, summary, etc.) being publicly displayed for review and showcase

on

## Username (for public display)

`[forum username]`

## Project name

**U1 PrintSight Eval**

## Project URL

`https://github.com/sneldao/soldersight/tree/main/u1-printsight`

## Project cover

Upload `u1-printsight/results/cover_draft.jpg`.

## Project Category

**Software**

Recommended tags: `software`, `U1-Sponsorship`

## Project Summary

**U1 PrintSight Eval is a benchmark and verification harness for camera-based print-failure detection on the Snapmaker U1.**

AI print monitoring is only useful if we can measure when it works. A detector that catches spaghetti but false-alarms on normal toolchanges is not safe to trust with unattended printing. PrintSight treats failure detection as an evaluated manufacturing decision: a frame or frame pair, plus telemetry when available, must produce a defect type, severity, recommended action, confidence, and evidence. A deterministic grader scores the answer — no LLM judge deciding its own benchmark.

The working pilot is already public:

- **61 licensed real-image tasks across 42 source groups**: 34 clean negatives, 23 spaghetti positives, and 4 underextrusion positives;
- **22 Snapmaker U1 chamber-camera frames** plus 39 licensed non-U1 SKZ platform-camera frames used for defect diversity;
- deterministic validator, grader, selftest, constant baseline, image-difference baseline, provenance, attribution, audit sheets, and reproduction commands;
- decision-level metrics: false alarms, missed defects, missed print-kill interventions, group-macro robustness, confidence separation, confusion matrices, latency, and cost;
- two completed low-detail hosted vision-model evaluations, 61/61 rows each with no parse/API errors;
- documented label audit and documented coverage gaps rather than inflated claims.

Measured pilot result, using Nebius Token Factory at temperature 0 with low image detail:

| model | row exact | group-macro exact | false alarms | missed defects | mean latency | estimated cost |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| constant baseline | 0.557 | 0.524 | 0/34 | 27/27 | ~0 s | $0 |
| image-diff baseline | 0.557 | 0.524 | 0/34 | 22/27 | 0.008 s | $0 |
| Nemotron Super VL | 0.836 | 0.804 | 1/34 | 5/27 | 4.839 s | $0.109970 |
| GLM-5.3-Flash | 0.754 | 0.708 | 6/34 | 1/27 | 13.697 s | $0.059050 |

> Composer note, remove before posting: attach or embed `u1-printsight/results/seed_evidence_sheet.jpg` here so the hard-negative/positive visual evidence is visible without opening the repository.

This is a real operating tradeoff, not a simple winner. Nemotron was more conservative and exact but missed more defective frames and named underextrusion correctly in 0/4 cases. GLM was cheaper and rarely missed abnormal states, but it false-alarmed on more hard negatives and often under-escalated severity. Mean confidence was only modestly separated for Nemotron (0.932 when exactly correct versus 0.870 when wrong) and wider but still uncalibrated for GLM (0.793 versus 0.657), so confidence is not yet a safe unattended-pause threshold.

The most important negative result is about coverage. The pinned upstream pool contains 435 U1 rows, but 421 are healthy, 7 are empty-bed idle frames, and 7 are uncertain. The only multi-candidate failure-like U1 group is one physical loose-filament event; there are no diverse independently verified U1 failure events. Adding more healthy public frames would mostly inflate clean-negative accuracy. That is why owner-controlled U1 evidence is the bottleneck.

## How this fits the U1 ecosystem

This is not another monitoring daemon, printer-control system, or firmware modification. It is measurement infrastructure intended to complement projects such as U1 Guardian, U1 Doctor, U1 PrintGuard, hanye, and vendor monitoring systems.

- Guardian-like incident clips can become benchmark inputs.
- Doctor-like telemetry/incident bundles can become context for telemetry-conditioned tasks.
- PrintGuard- or hanye-like detector outputs can be exported as JSONL and graded against the same tasks.
- U1 Dry Run and Purge Ledger validate aspects of the file/firmware before printing; PrintSight evaluates visual decisions during printing.

It is also not presented as the first print-defect dataset or benchmark. Academic datasets and YOLO-style detectors already exist. The narrower contribution is decision-level evaluation for printer monitoring: defect type, severity, recommended action, consistency, confidence, cost, latency, false alarms, missed print-kill events, reference-frame use, group leakage, and U1 transfer risk in one reproducible harness.

## What another U1 builder can use today

- reuse the 61-task corpus and provenance as a smoke test before trusting a new detector prompt or model;
- export monitor decisions in the `INTEGRATION.md` JSONL format and grade them without sharing private telemetry;
- compare false-alarm versus missed-print-kill operating points instead of quoting a single accuracy number;
- use the confusion matrices and failure-mode notes to see where current hosted vision models break;
- use the upstream coverage audit as evidence when designing new U1 data capture rather than assuming public data already covers the machine.

## Why I need U1 Hardware Sponsorship

I do not own or control a U1. Licensed third-party U1 frames are enough to seed the visual domain, but they cannot establish the evidence this project actually needs:

1. owner-controlled chamber-camera viewpoint, exposure, compression, lighting, and live capture timing;
2. stock-firmware camera access behavior;
3. frame timing relative to layer changes and four-toolhead toolchanges;
4. normal false-alarm triggers such as nozzle parking, prime-tower movement, enclosure lighting, occlusion, and multicolor transitions;
5. U1 telemetry available through stock or documented interfaces;
6. controlled clean-print negatives and sacrificial failure examples across more than one physical event;
7. transfer of thresholds learned from non-U1 public datasets.

First six weeks after receiving a U1:

1. stock setup, read-only capture, camera/telemetry inventory;
2. normal single-color and multicolor prints for clean-negative data;
3. controlled non-destructive anomaly capture;
4. controlled sacrificial failure prints;
5. benchmark transfer evaluation on U1 footage;
6. public U1 benchmark release, integration examples, and replication guide.

No deliberate collision, overheating, firmware interference, or safety-system interference is part of the validation plan.

## Current limitations, stated plainly

- Labels are agent-assisted pilot labels after one documented audit pass, not independent expert truth.
- The U1 slice is mostly clean negatives; all four U1 positives are frames from one physical loose-filament event.
- Cosmetic stringing is in the output vocabulary but has zero scored examples in this seed.
- Only five reference-frame pairs exist, and their references are failure-progression references rather than guaranteed clean templates.
- Underextrusion coverage is only four examples and remains the hardest class.
- Low-detail hosted vision inference is a screening arm, not production resolution.
- No owner-controlled U1 hardware validation exists yet.
- These results do not prove that any model is safe for unattended printer control.

## Evidence and reproduction

Repository: `https://github.com/sneldao/soldersight/tree/main/u1-printsight`

Important files:

- `README.md` — quick start, measured pilot table, limitations;
- `results/seed_report.md` — deterministic metrics, group robustness, confidence, latency/cost, slices, confusion matrices;
- `results/VISION_FAILURE_MODES.md` — curated error analysis;
- `results/UPSTREAM_COVERAGE_AUDIT.md` — why public U1 data cannot solve positive-event diversity;
- `DATASET_CARD.md` and `tasks/seed/ATTRIBUTION.md` — provenance, licenses, label-noise boundaries;
- `COMPETITIVE_POSITIONING.md` — contemporary and prior-art positioning;
- `INTEGRATION.md` — prediction format for monitoring tools;
- `VALIDATION_PROTOCOL.md` — planned owner-controlled U1 validation protocol.

Evidence-freeze commit: `[exact commit hash at posting]`

If you are building a U1 monitoring, diagnostics, capture, or print-farm tool, I would especially value criticism of the prediction schema and failure taxonomy. The goal is not to replace those projects; it is to give all of us a shared way to test whether detection decisions are accurate, calibrated, cheap enough, and safe to act on.

## Open Source Status

**Open Source**

## Please specify the open source license used by this project

MIT for original software/documentation. Third-party seed images and derived annotations remain under their documented per-row licenses, including CC-BY-4.0 and CC-BY-SA-4.0, with attribution and ShareAlike notices preserved.

## Cash Fund or U1 Hardware Sponsorship

**U1 Hardware Sponsorship**

## Originality

**Improvement / optimization based on an existing project**

## If based on an existing project — your independent contribution

U1 PrintSight Eval adapts evaluation methods from my prior SolderSight project: deterministic visual-inspection tasks, reference/no-reference comparisons, false-alarm analysis, correction measurement, and independent verification. SolderSight itself is PCB inspection infrastructure and is not being presented as a finished U1 product.

The new contribution for this competition is the additive-manufacturing and U1-specific layer: the print-failure schema, licensed real-image seed corpus, deterministic grader/selftest, upstream coverage audit, group-robustness and confusion analysis, baseline and hosted vision evaluations, integration contract, and owner-controlled U1 validation protocol.

## Is it a paid project?

No
