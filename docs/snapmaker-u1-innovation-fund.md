# Snapmaker U1 Innovation Fund — priority submission plan

Owner decision, Dec 14 2026: **this is the priority Snapmaker submission.** The owner does **not** have access to a Snapmaker U1, so the only plausible track is **U1 Hardware Sponsorship**. Cash Fund is not appropriate unless real U1 access appears before submission.

This file is the binding strategy. The form-ready draft lives in [SUBMISSION_SNAPMAKER_U1.md](SUBMISSION_SNAPMAKER_U1.md). Nothing here is evidence that the U1 project has already been implemented; it is the scope and gate for building it.

## 1. Deadline and rules that shape the project

Authoritative starting point: [Phase 2 submission category rules](https://forum.snapmaker.com/t/read-first-about-the-innovation-fund-phase-2-project-submission-category/43732).

- Forum submissions close **2026-12-24 23:59 UTC**. As of Dec 14 UTC, there are about **10.5 days** left.
- Final score: **80% technical committee + 20% community vote**.
- Only the **top 10 U1 Hardware Sponsorship** projects by community vote enter deep technical review.
- Judging dimensions: project innovation, technical depth/explainability, completeness, and U1 ecosystem contribution.
- Hardware Sponsorship is explicitly for idea-stage projects where the entrant has no U1 available for validation. That is our exact situation.
- Hardware sponsorship may have shipping/logistics restrictions.
- The written completeness criterion says validated on physical U1 hardware. That is in tension with the sponsorship track's purpose. We must not hide this: submit a working pre-hardware benchmark, then present a concrete U1 validation protocol rather than claiming validation we do not have.
- Public forum posts are the default. Unlisted/private sponsorship entries miss the community vote and regular review queue, so privacy is not attractive here.
- Multiple distinct submissions are allowed, but Clawdy is only a fallback. Do not split effort into two full builds.
- New GitHub repositories less than 24 hours old and some hosted domains have triggered the forum spam filter. Default implementation location is therefore the existing public `sneldao/soldersight` repository under a new top-level `u1-printsight/` package; do not create a fresh repository unless the owner explicitly wants a split. Create/check the forum account early and aim to post by **Dec 21** because the vote may already be open; treat Dec 22 as the latest safe logistics date, not the target.

Dates are inconsistent across Snapmaker pages for parts of the voting window. Treat **Dec 24 23:59 UTC** as the hard operational deadline and verify the vote date only after the post is live.

## 2. Submission thesis

Working title: **U1 PrintSight Eval**.

> A deterministic benchmark and verification harness for camera-based U1 print-failure detection — measuring whether AI monitoring actually works before users trust it with unattended prints.

The submission should be **evaluation infrastructure**, not another print monitor.

Existing monitoring projects collect frames, telemetry, logs, or incident clips. What the ecosystem lacks is a reproducible way to answer:

- Does the detector catch real failures?
- How often does it false-alarm on clean prints?
- Does a reference frame or expected-layer comparison help?
- Does telemetry reduce uncertainty?
- What does each check cost in latency, tokens, or money?
- Can a second verifier catch a model whose words contradict its own evidence?

That is the exact discipline SolderSight already built for PCB inspection. The Snapmaker entry is a domain port plus new U1-specific infrastructure, not a rebrand.

## 3. Position against the current field

Forum scrape on Dec 14 UTC after the first review pass: approximately **110 non-pinned submissions**, with **66 Cash Fund**, **33 U1 Sponsorship**, and 11 untagged/other. Counts will change before deadline.

Relevant competitors and complements are now documented in detail in [`../u1-printsight/COMPETITIVE_POSITIONING.md`](../u1-printsight/COMPETITIVE_POSITIONING.md). The compressed version:

| Project | What it demonstrates | Our position |
| --- | --- | --- |
| [U1 Guardian](https://forum.snapmaker.com/t/u1-guardian-see-how-and-why-a-print-failed-with-video-of-the-error/44563) | Real-U1 rolling failure clips/logs; 2,599 observed toolchanges and 12 failures | Complement/system under test. Guardian captures incidents; PrintSight measures whether detector decisions are accurate, calibrated, costly, and safe to act on. |
| [U1 Doctor](https://forum.snapmaker.com/t/u1-doctor-owner-readable-evidence-for-every-u1-error-local-read-only/44124) | Validated read-only U1 evidence sessions, 413-code decoder, provenance-labelled timelines, extensive tests | Complement. Its telemetry/incident evidence can become context or tasks if licensing/consent permit. |
| [U1 PrintGuard](https://forum.snapmaker.com/t/u1-printguard-local-monitoring-and-intelligent-diagnostics-for-snapmaker-u1/44805) | Early local monitoring/diagnostics prototype, synthetic demo, explicit no-hardware caveat | Closest adjacent sponsorship entry. It is a monitoring product; we are evaluation infrastructure that can test PrintGuard-like outputs. |
| [hanye](https://forum.snapmaker.com/t/u1-sponsorship-hanye-local-first-print-farm-monitoring-console/43823) | Production-oriented print-farm console with camera walls and AI/YOLO detection claims | Deployment complement. PrintSight does not replace fleet operations; it can evaluate detection adapters. |
| [U1 Dry Run](https://forum.snapmaker.com/t/u1-dry-run-test-a-sliced-file-on-the-real-u1-firmware-no-printer-needed/43986) | Real U1 firmware batch validation, reproducible reports, public replication/bug correction | Sets the technical-evidence bar. It validates file/firmware geometry before printing; PrintSight validates visual decisions during printing. |
| [U1 Purge Ledger](https://forum.snapmaker.com/t/u1-purge-ledger-what-each-colour-change-costs-on-the-u1-read-from-the-sliced-g-code-no-printer-needed/44126) | Precise G-code measurements, correction of its own first analysis, tests, Dry Run validation | Complementary pre-print cost analysis and a strong example of transparent measured claims. |
| [U1 Scan Studio](https://forum.snapmaker.com/t/u1-scan-studio-3d-scanning-with-the-snapmaker-u1s-own-camera-and-a-printed-turntable/44474) | Complete real-hardware U1-camera scanning workflow with quantitative details | Not functionally competitive, but it sets a high bar for concrete user value and real-hardware validation. |

No visible entry is primarily a decision-level benchmark for vision-based print-failure detection. That remains the whitespace, but external academic print-defect benchmarks exist; do not claim to be the first print-defect benchmark. The defensible niche is U1-oriented decision/operating-point evaluation, not generic object detection.

## 4. Reusable SolderSight assets — and what must be new

Reusable prior art from this repository:

- deterministic task/grader/selftest structure from `eval/`;
- reference-vs-no-reference evaluation discipline;
- measured false-alarm and missed-defect analysis;
- cost/latency/confidence reporting;
- corrections-to-instructions adaptation as a measurable comparison lane;
- independent verifier/policy-gate pattern;
- honest negative-result posture: if vision models are unreliable, show the numbers instead of hiding them.

These are methods, not a finished U1 product. The new contribution must be explicit:

1. U1 print-failure task schema and label vocabulary.
2. Licensed seed dataset/benchmark for additive-manufacturing frames.
3. Deterministic grader and selftest for the new domain.
4. Baseline detectors and reference/telemetry ablations.
5. U1-specific metadata model: layer, active toolhead, toolchange window, temperatures, print state, camera viewpoint.
6. U1 validation protocol for stock firmware, chamber camera, and Moonraker-compatible telemetry.
7. Documentation and examples that let other monitoring tools be evaluated.

Because the core builds on prior SolderSight work, the originality field must be **Improvement / optimization based on an existing project**, not “Original New Idea.” Misrepresenting this would create exactly the kind of originality dispute Phase 1 attracted.

## 5. Non-goals

Do not scope the first submission as:

- a real-time monitoring daemon;
- a system that pauses or controls the printer;
- a firmware modification;
- a cloud-only SaaS;
- a general PCB-inspection demo with “U1” added to the title;
- a claim that generated synthetic data proves real-world accuracy;
- a competitor replacement for U1 Guardian, U1 PrintGuard, or U1 Doctor.

Read-only integration examples are acceptable. Printer control is out of scope.

## 6. Benchmark design

### Task input

Each task should be small and inspectable:

```json
{
  "task_id": "u1ps_seed_0001",
  "modality": "frame_pair",
  "image": "images/u1ps_seed_0001/current.jpg",
  "reference_image": "images/u1ps_seed_0001/reference.jpg",
  "telemetry": {
    "printer": "other",
    "layer": 42,
    "active_toolhead": null,
    "seconds_since_toolchange": null,
    "print_state": "printing"
  },
  "source": {
    "dataset": "source-name",
    "license": "verified-license",
    "url": "source-url"
  }
}
```

`modality` is one of `frame`, `frame_pair`, or `short_clip`. `printer` is `u1`, `other`, or `unknown`; non-U1 seed data must not be silently treated as U1 evidence. `active_toolhead` is `T0`–`T3` or null, and telemetry fields may be null when the source dataset cannot establish them.

### Required model output

```json
{
  "defect_type": "stringing",
  "severity": "cosmetic",
  "action": "inspect",
  "confidence": 0.72,
  "evidence": "fine strands between separated features; object remains attached"
}
```

Allowed defect types: `none`, `spaghetti`, `layer_shift`, `detachment`, `underextrusion`, `stringing`, `blobbing`, `warping`, `color_contamination`, `toolchange_anomaly`, `other`. Allowed severities: `none`, `cosmetic`, `recoverable`, `print_kill`, `unsafe_unknown`. Allowed actions: `continue`, `inspect`, `pause_recommended`.

The first version should grade `defect_type`, `severity`, and `action` deterministically. Confidence is analyzed, not exact-matched. Evidence is retained for verifier analysis, not judged by an LLM as part of the score.

### Evaluation arms

1. **No reference:** frame/clip only.
2. **Temporal reference:** current frame plus a prior clean/reference frame when available.
3. **Telemetry-conditioned:** image plus layer/toolhead/print-state context.
4. **Human correction lane, optional:** after one operator correction, does the detector improve measurably on a held-out slice?

The important comparison is not one model's leaderboard score. It is whether reference evidence and telemetry reduce false alarms and missed print-kill failures.

### Baselines

Minimum credible baseline set:

- deterministic image-diff / change-detection baseline;
- one frontier vision model;
- one lower-cost or local vision model if practical;
- constant-action baseline (`continue`) to expose class imbalance.

Each result must report accuracy, false-alarm rate on clean inputs, missed print-kill rate, cost, latency, and confidence behavior. Small-sample uncertainty must be visible rather than hidden.

**Pilot vision evidence, Dec 14:** after the first label audit, `nvidia/Nemotron-3.5-Super-VL` and `zai-org/GLM-5.3-Flash` each completed all 61 low-detail pilot tasks through Nebius Token Factory with no API/parse failures. Nemotron reached row exact accuracy 0.836, group-macro exact 0.804, false alarm 1/34, missed defect 5/27, mean latency 4.839 s, and estimated list-price cost **$0.109970**. GLM reached row exact accuracy 0.754, group-macro exact 0.708, false alarm 6/34, missed defect 1/27, mean latency 13.697 s, and estimated cost **$0.059050**. The comparison exposes a useful operating tradeoff — conservative precision versus sensitive but noisy detection — rather than a single winner. Nemotron named underextrusion correctly in 0/4 cases; GLM named it in 2/4 but often under-escalated print-kill severity. Mean confidence separation remains limited (Nemotron 0.932 exactly correct versus 0.870 wrong; GLM 0.793 versus 0.657), so confidence is not yet a safe abstention threshold. Both reached 0.955 exact accuracy on the U1 slice, but that slice is mostly clean negatives and all four positives are one physical event, so it is **not** broad U1 validation or production-readiness evidence.

The earlier 20-task Nemotron smoke run is now mainly label-audit evidence: regrading the unchanged predictions after correcting four U1 loose-filament rows changed exact accuracy from 0.550 to 0.700. That improvement came from fixing benchmark truth, not from improving the model.

## 7. Dataset and licensing strategy

Dataset quality and licensing are the highest-risk part of the build.

**Pilot secured on Dec 14.** The first seed corpus uses the public [`Alex-Ultra/3d-cli-print-monitoring-frames`](https://huggingface.co/datasets/Alex-Ultra/3d-cli-print-monitoring-frames) collection at pinned revision `4e51f01634fd54ff2a70c9d4158d6e461da83eff`. It is valuable because it combines:

- CC-BY-4.0 Snapmaker U1 chamber-camera frames — visually U1-specific, but legacy/unverified upstream and therefore only usable after explicit review/disclosure;
- CC-BY-SA-4.0 SKZ platform-camera frames with upstream defect annotations — not U1-domain, but licensed and useful for spaghetti/underextrusion/negative diversity.

The current package builds a **61-task pilot seed across 42 source groups** by targeted download (~18 MiB, not a dataset-archive bulk download), preserves hashes/provenance/licenses, and labels the remaining uncertainty honestly in `u1-printsight/DATASET_CARD.md`. This passes the initial licensing gate and the minimum scale gate for a carefully documented pilot. A first agent-assisted audit pass is complete and corrected four U1 loose-filament rows to print-kill spaghetti, but independent expert review, cosmetic-stringing coverage, and defect/domain diversification are still missing.

A new upstream coverage audit (`u1-printsight/results/UPSTREAM_COVERAGE_AUDIT.md`) strengthens the hardware-sponsorship case: the pinned pool has 435 U1 rows, but 421 are healthy, 7 are empty-bed idle frames, and 7 are uncertain. It does not contain diverse independently verified U1 failure events. Adding more healthy rows would inflate clean-negative accuracy rather than solve U1-positive diversity. The two unused `u1-fail-a` frames are near-duplicates of the same physical event, not new event diversity.

Backup/expansion sources:

- Zenodo additive-manufacturing defect dataset: CC-BY, but approximately **48 GB** in full. Do **not** bulk-download it. If used, selectively extract a small stratified subset with owner approval.
- Hugging Face nozzle-camera defect dataset: large, many files; the SKZ redistribution used above has clearer per-row provenance than using the original archive blindly.
- Roboflow print-failure datasets: useful class coverage, but dataset licensing/API terms must be verified before redistribution.
- Minds-R-Lab 3D printing defect dataset: small repository, but no license was visible in the initial check; do not use unless permission/license is explicit.
- Public videos/forum images: do not scrape or redistribute without permission.
- Synthetic/rendered frames: useful for controlled ablations, but must be labeled synthetic and cannot be the sole evidence.

Acceptance gates:

1. Every image has a traceable source and license or explicit permission.
2. Clean/okay cases are included, not just obvious catastrophic failures.
3. At least one print-kill class and one subtle/cosmetic class are included.
4. The final seed corpus is stratified and small enough to audit — target **150–300 tasks** if label quality can be maintained; treat **60+ carefully documented tasks** as the minimum credible public benchmark. The current 61-task seed meets that scale minimum and has one documented audit pass, but still needs defect/domain diversification and ideally independent expert review.
5. Redistribution is separate from download scripts; do not commit assets the license does not permit us to redistribute. CC-BY-SA assets and derived annotations must retain ShareAlike notices rather than being absorbed into the repo's eventual code license.
6. Dataset cards name viewpoint, printer type, lighting, capture geometry, labeling method, label provenance, group leakage risks, and known domain mismatch with the U1 chamber camera.
7. U1 legacy/unverified frames cannot become scored truth merely because the upstream dataset calls them healthy; each inclusion needs explicit review status and limitation language.

The initial licensing gate and 60-task minimum scale gate are now passed at pilot scale. The remaining Dec 16 gate is diversity and independent auditability: either improve reference/negative coverage, cosmetic/subtle defect breadth, and independent review, or narrow the public claims to the working pilot rather than inflating it.

## 8. U1 Hardware Sponsorship justification

The hardware request must be specific. Licensed third-party U1 frames give us a small static visual prior, but they do not establish owner-controlled camera behavior, telemetry, timing, or repeatable failure conditions. A U1 is still needed to validate things public datasets cannot establish:

- actual owner-controlled chamber-camera viewpoint, resolution, exposure, distortion, compression, lighting, and live capture timing;
- camera access behavior on stock firmware;
- frame timing relative to layer and toolchange events;
- four-toolhead failure modes and toolchange/parking anomalies;
- multicolor and multi-material visual artifacts;
- Moonraker/stock-firmware telemetry fields available without modifying the printer;
- false alarms caused by normal U1 toolchanges, nozzle parking, prime tower motion, and enclosure lighting;
- whether benchmark thresholds transfer from non-U1 datasets to real U1 footage.

### Validation plan after receiving a U1

First six weeks, modeled on what sponsorship entrants are already proposing:

1. **Week 1:** stock setup, camera capture, telemetry inventory, safety/read-only boundary.
2. **Week 2:** record normal single-color and multicolor prints; build clean-print negative corpus.
3. **Week 3:** controlled non-destructive anomaly cases: detached object, paused print, partial occlusion, lighting shifts, toolchange windows.
4. **Week 4:** controlled print-kill failures in sacrificial prints; label and audit all clips.
5. **Week 5:** run benchmark arms against U1 footage; compare transfer from public datasets.
6. **Week 6:** publish U1-specific benchmark version, integration examples, limitations, and replication guide.

No unsafe failure induction: no deliberate collisions, overheating, firmware interference, or obstruction of safety systems.

## 9. Build plan through the deadline

Today is Dec 14 UTC. This schedule assumes the owner can put real time into the project; if not, narrow rather than fake completeness.

| Date | Deliverable |
| --- | --- |
| Dec 14 | **Done:** package boundary created; schema/validator/grader/selftest implemented; constant and image-diff baselines running with cost/latency fields; 61-task licensed real-image pilot seed across 42 groups built with provenance, attribution, label-noise notes, and five reference pairs; integration contract, draft cover/evidence sheet, audit sheets, and optional paid-API vision runner added. Owner approved MIT for original software/docs with per-row CC data notices. Forum check completed: no existing browser session; signup starts with email-only continue/verification, while login supports password, one-time email code, Discourse ID, or passkey. Owner-approved 20-task Nebius/Nemotron vision smoke completed successfully and the exposed temporary API key was revoked afterward. Later the same day, the owner completed forum login; the GitHub project URL rendered a preview card in a discarded draft; the first label-audit pass corrected four U1 rows; full 61-task Nemotron and GLM comparison runs completed with combined estimated list-price cost $0.16902; the fresh temporary Nebius key was revoked afterward and the local temporary key file/vision environment were removed. A contemporary/prior-art review then led to group-macro/all-in-group scoring, confidence-separation reporting, defect-type confusion matrices, competitive positioning, and an upstream coverage audit. **Still open:** independent/expert label review, final submission username/details, and final posting decision. |
| Dec 15 | Independent owner/expert spotcheck of pilot labels using `u1-printsight/results/audit_sheets/`, especially complex U1 negatives, sparse/priming hard negatives, underextrusion frame conversion, and CC-BY-SA handling. Expand reference pairs, cosmetic stringing, and hard negatives only where visual evidence and licensing are defensible. |
| Dec 16 | **Audit/diversity gate.** The 60-task scale minimum is already met. Improve defect breadth and reference/negative coverage; do not expand toward 150+ if that would reintroduce frame-level label noise. Freeze task schema and label vocabulary. |
| Dec 17 | Visual evidence review, failure-example selection, cover-image finalization, and label-policy freeze. No additional paid vision run without explicit owner approval. |
| Dec 18 | Reference-arm analysis, per-modality/per-source interpretation, integration examples, and explicit negative-result analysis where references are absent or contaminated. |
| Dec 19 | **Reproducibility gate:** another person must be able to run the grader, seed validation, baselines, and report generation without private state. Paid vision rows are frozen evidence, not something every reproducer must rerun. |
| Dec 20 | Reference/telemetry ablations where data permits; integration examples for monitoring tools. |
| Dec 21 | README, user guide, dataset card, validation protocol, limitations, screenshots/figures. Submission copy updated with real metrics only. **Initial forum post target** once the minimum benchmark is reproducible. |
| Dec 22 | **Latest safe posting date.** Fix link/account problems, answer questions, and add one concise evidence reply. No scope expansion. |
| Dec 23 | Answer community questions and correct mistakes. No new features. |
| Dec 24 | Final small edits before 23:59 UTC. No new features. |

## 10. Scoring narrative

### Project innovation

The innovation is not “AI watches a print.” It is a measurement layer that treats print-failure detection as an evaluated, adversarial, evidence-driven manufacturing judgment. Reference-aware evaluation and independent verification are the differentiators.

### Technical depth and explainability

The project must expose task schema, grader logic, failure classes, ablations, telemetry assumptions, camera-domain limits, and exact reproduction commands. Every number needs a script and a frozen prediction ledger.

### Completeness

Before hardware, completeness means a working benchmark with docs/tests/selftest and a reproducible seed corpus — not a claimed production monitor. The submission must explicitly separate:

- proven now on licensed non-U1/synthetic data;
- planned validation on U1 hardware;
- unknown until hardware arrives.

### U1 ecosystem contribution

The artifact is reusable by other U1 developers: a task schema, dataset card, grader, baselines, validation protocol, and integration contract. It can strengthen Guardian/PrintGuard-style projects rather than duplicate them.

## 11. Distribution and community-vote posture

The top-10 sponsorship cutoff makes visibility matter, but do not astroturf or overpromise. The best community posture is useful participation:

- publish early;
- openly disclose derivative status and pre-hardware limits;
- offer the benchmark as a test harness for existing monitoring projects;
- ask specific technical questions about U1 camera/telemetry behavior;
- reply with measured results, not hype;
- credit datasets, prior monitoring projects, and U1 community observations.

No mass DMing, vote manipulation, or negative campaigning.

## 12. Abort and fallback gates

Abort or narrow this submission if any gate fails:

1. No properly licensed seed corpus by Dec 16.
2. Grader/selftest not reproducible offline by Dec 19.
3. No meaningful U1-specific thesis beyond relabeled PCB inspection.
4. Benchmark results are too weak or too thin to explain honestly.
5. Forum/repo/link logistics cannot produce a public post by Dec 23.
6. The build threatens higher-priority commitments without producing a reusable artifact.

Fallback is Clawdy's print pipeline, documented in the separate Clawdy repository as `docs/SNAPMAKER_U1_FALLBACK.md`. That is a local cross-project reference, not part of the U1 PrintSight implementation. Do not run both as full builds; the fallback is a contingency only.

## 13. Decisions still open

- Final project name: **U1 PrintSight Eval** is available in the visible submission titles as of Dec 14, but recheck before posting.
- Exact project URL: `https://github.com/sneldao/soldersight/tree/main/u1-printsight` is public and rendered a GitHub preview card in a discarded forum draft; final server-side posting acceptance is still untested because no post was submitted.
- Final public-display username and whether the owner wants any final manual/expert label spotcheck before posting.
- Corpus redistribution default: small curated images and provenance live in-repo with per-row licenses/attribution; bulky or uncertain sources stay behind download scripts.
- Whether to approve any additional high-detail or third-model comparison run; the current evidence is low-detail Nemotron plus GLM on the 61-task pilot and is sufficient for the initial submission if cost/time need to be conserved.
- Whether to approach U1 Guardian/U1 Doctor/PrintGuard authors after posting to offer the harness as a complement.
