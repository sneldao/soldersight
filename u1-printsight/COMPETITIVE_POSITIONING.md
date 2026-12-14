# Competitive and prior-art positioning

Snapshot: 2026-12-14. This is not a ranking of other Innovation Fund entries and not a claim that any of them are weak. The purpose is to define where U1 PrintSight Eval fits, what it must not claim, and which evidence standards strong contemporaries have set.

## Innovation Fund contemporaries

| project | track | what their public post demonstrates | relationship to PrintSight |
| --- | --- | --- | --- |
| [U1 Guardian](https://forum.snapmaker.com/t/u1-guardian-see-how-and-why-a-print-failed-with-video-of-the-error/44563) | Cash / software | Real-U1 rolling camera capture around failures, timelines/logs, 2,599 observed toolchanges and 12 failures over 10 days | Complementary capture source. Guardian records incidents; PrintSight measures whether detector outputs on frames/clips are correct, calibrated, costly, or safe to act on. |
| [U1 Doctor](https://forum.snapmaker.com/t/u1-doctor-owner-readable-evidence-for-every-u1-error-local-read-only/44124) | Cash / software | Read-only validated U1 sessions, provenance-labelled timelines, 413 error-code decoder, extensive tests, explicit synthetic-data boundaries | Complementary evidence/telemetry layer. PrintSight should be able to consume incident bundles or telemetry context, but its scored artifact is the visual defect/action decision. |
| [U1 PrintGuard](https://forum.snapmaker.com/t/u1-printguard-local-monitoring-and-intelligent-diagnostics-for-snapmaker-u1/44805) | U1 Sponsorship / software | Early prototype, synthetic-data demonstration, five tests, explicit statement that physical U1 compatibility is unvalidated | Closest monitoring-adjacent sponsorship entry. PrintSight should not duplicate its incident-timeline product; the distinct contribution is a transparent evaluation harness that can test PrintGuard-like outputs. |
| [hanye print-farm console](https://forum.snapmaker.com/t/u1-sponsorship-hanye-local-first-print-farm-monitoring-console/43823) | U1 Sponsorship / software | Production-oriented fleet console, camera walls, AI/YOLO failure detection, inventory/order management, real farm usage claims | Complementary deployment target. hanye is an operational console; PrintSight is a measurement layer that could evaluate its failure-detection adapter rather than replace fleet management. |
| [U1 Dry Run](https://forum.snapmaker.com/t/u1-dry-run-test-a-sliced-file-on-the-real-u1-firmware-no-printer-needed/43986) | Cash / software | Runs sliced G-code through real U1 firmware in batch/CI, reproducible reports, unit/end-to-end tests, public replication and same-day bug correction | Sets the technical evidence bar. It validates geometry/firmware behavior before printing; PrintSight validates visual decisions during printing. Different failure surface, same philosophy of reproducible evidence. |
| [U1 Purge Ledger](https://forum.snapmaker.com/t/u1-purge-ledger-what-each-colour-change-costs-on-the-u1-read-from-the-sliced-g-code-no-printer-needed/44126) | U1 Sponsorship / software | Precise G-code measurements, real-file worked example, correction of its own first analysis, Dry Run time validation, tests | Complementary pre-print cost analysis. It measures what toolchanges should cost in the file; PrintSight measures whether visible print execution is going wrong. |
| [U1 Spool Sentry](https://forum.snapmaker.com/t/u1-spool-sentry-will-your-four-loaded-spools-survive-this-print/44944) | Cash / software | Concise pre-print question, exact CLI example, material-density calculation, exit code, 7/7 tests, compact honest limits | Adjacent decision tooling. It validates spool sufficiency before printing; PrintSight evaluates visual defect/action decisions during printing. |
| [U1 RescueDeck](https://forum.snapmaker.com/t/cash-fund-u1-rescuedeck-your-print-just-failed-at-68-restart-or-rescue-it/44951) | Cash / software | Transparent failure decision layer, deterministic math, failure-mode matrix, 18 tests, explicit no-hardware limits, careful positioning relative to adjacent projects | Adjacent decision tooling. RescueDeck decides restart/rescue after a failure is known; PrintSight evaluates whether visual detection/action outputs were correct in the first place. Its explicit ecosystem positioning is a useful model. |
| [U1 Scan Studio](https://forum.snapmaker.com/t/u1-scan-studio-3d-scanning-with-the-snapmaker-u1s-own-camera-and-a-printed-turntable/44474) | Cash / software | Complete real-hardware workflow, safety checks, quantitative timing/hardware requirements, polished app | Not a competitor in function, but a high bar for concrete user value and real-hardware validation. PrintSight must be explicit that owner-controlled validation is still missing. |
| [U1 CalLab](https://forum.snapmaker.com/t/u1-callab-one-print-calibration-suite-for-all-four-u1-toolheads-pressure-advance-retraction-temperature-xy-offset-with-a-built-in-g-code-safety-validator/44921) | Cash / software | Generated calibration artifacts, G-code safety validator, conservative limits, 31 tests, clear no-hardware caveat | Similar evidence posture: useful artifact before hardware, honest validation boundary. PrintSight should match that standard. |
| [Layer Intervalometer](https://forum.snapmaker.com/t/layer-intervalometer-your-own-camera-takes-the-u1s-timelapse-one-picture-per-layer/44766) | Cash / hardware mod | Concrete camera triggering hardware/software, per-layer capture, failure logging, install path | Potential future capture complement: repeatable layer-aligned images are exactly the kind of reference data a visual benchmark needs. |

## Community-vote reality

The sponsorship field is not only monitoring/infrastructure. Entries such as maker-platform tools, assistive/prosthetic devices, educational print plans, cosplay parts, and visual multicolor utilities may be easier for a broad community audience to understand than evaluation infrastructure. PrintSight should not pretend otherwise. Its best response is not scope inflation; it is to lead with visual evidence, concrete measured tradeoffs, and a short “what another U1 builder can use today” section. The technical committee can evaluate depth, but the public post still needs a visible artifact and immediate reuse value.

## External prior art that constrains originality claims

PrintSight is **not** the first print-defect dataset or benchmark:

- Academic work such as [LayerWatch](https://github.com/SEilermann/LayerWatch) benchmarks layer-wise visual defect detection with object-detection training/validation pipelines, geometry and appearance shifts, mAP/precision/recall-style metrics.
- Public FDM image datasets and YOLO-style detectors cover classes such as spaghetti, stringing, zits, blobs, and under/over-extrusion. Some report held-out detector metrics.
- Production monitoring systems such as OctoEverywhere Gadget, Obico, and printer-vendor detection features already watch camera feeds and can alert or pause. Their public materials generally do not expose a shared, reproducible decision-level benchmark across cost, latency, false alarms, missed print-kill events, reference frames, and U1-specific hard negatives.

The defensible niche is narrower and more useful:

1. **decision-level evaluation**, not just detection mAP — defect type, severity, recommended action, consistency, confidence, cost, and latency;
2. **operating-point analysis** — false alarms on clean frames versus missed print-kill failures, including group-macro robustness and confusion matrices;
3. **reference/no-reference arms** — measuring whether a prior frame or reference image actually helps;
4. **U1-specific transfer risk** — chamber-camera framing, four toolheads, toolchange/parking artifacts, multicolor prints, and firmware/telemetry timing;
5. **monitor integration** — a common output schema so monitoring tools can be compared rather than duplicated.

## What the review changed before posting

The contemporary review exposed three things that needed strengthening before submission:

- Row-level accuracy can overstate performance when several frames come from one print event, so the grader now reports group-macro exact accuracy, all-in-group exact accuracy, confidence split by correctness, and defect-type confusion matrices in `results/seed_report.md`.
- The upstream data pool needed a documented coverage audit. `results/UPSTREAM_COVERAGE_AUDIT.md` shows why more healthy U1 frames would inflate the pilot without solving positive-event diversity.
- The submission must position PrintSight as complementary evaluation infrastructure for monitoring projects, not as another monitor and not as the first print-defect benchmark.

## Claims to avoid

- Do not claim production readiness, broad defect coverage, or owner-controlled U1 validation.
- Do not claim cosmetic-stringing recognition: the current seed has zero scored cosmetic-stringing examples.
- Do not claim superiority to Guardian, Doctor, PrintGuard, hanye, or vendor monitoring systems; none of those systems has been run through this harness yet.
- Do not claim that a high U1-slice score means broad U1 validation: the U1 positives are four frames from one physical failure event and most U1 rows are clean negatives.
