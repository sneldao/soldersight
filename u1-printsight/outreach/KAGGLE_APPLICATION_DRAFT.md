# Kaggle Benchmark Fund — application draft

Historical drafting notes, not the final form text. Use the
[reviewed text fields](kaggle_form_values_backup.json) for the
[partnership application](https://services.google.com/fb/forms/kagglebenchmarkpartnership/).
The backup omits email, form selections and acknowledgements; it is not a receipt.

Source analysis: [`../KAGGLE_FUND.md`](../KAGGLE_FUND.md)

## Free-text answers — drafted

### Links demonstrating evaluation expertise

> github.com/sneldao/soldersight — two deterministic evaluation artifacts:
> (1) `u1-printsight/`: a 61-task vision benchmark for 3D-print failure
> detection with frozen evidence ledgers, reproducible deterministic grading,
> statistical group-robustness analysis, and an externally critiqued schema;
> (2) the SolderSight PCB-inspection eval work in the same monorepo. Both use
> exact-match deterministic grading with no LLM-as-judge.

### Benchmark summary (the core free-text answer)

> PrintSight measures whether vision-language models can supervise physical
> manufacturing — specifically, whether they correctly identify print-kill
> failures, recoverable defects, and healthy-but-unusual geometry in live
> FFF 3D-printer camera frames, at an operating point a print farm could
> actually deploy.
>
> The capability is economically real and currently unmeasured: printers are
> increasingly multi-day unattended machines, and every major VLM vendor's
> models are being embedded into monitoring products today with no public
> measurement of either failure direction. The two error directions are
> asymmetric in cost — a false alarm wastes machine-hours and trains operators
> to disable the system; a missed print-kill forfeits the print and creates
> fire risk — so the benchmark reports the full operating point rather than
> collapsing it into one accuracy number.
>
> The pilot has now been run against six VLMs including current frontier
> flagships (run 2026-12-25, frozen ledgers in the repo). The findings cut
> both ways in exactly the way a useful benchmark should:
>
> - **Mid-tier open VLMs fail structurally and asymmetrically**: one missed
>   5/23 print-kill interventions while almost never false-alarming; another
>   caught every print-kill but false-alarmed on 18% of healthy frames.
>   Single-number accuracy ranks the first model better — for deployment it
>   is merely *differently wrong*.
> - **Frontier models compress the tradeoff but do not close it**: the best
>   flagship (Gemini 4 Neon) reached zero false alarms and zero missed
>   print-kills on detection — yet still scored only 0.869 exact accuracy
>   because defect-type and severity diagnosis remain wrong even when
>   detection is right, and it is 4-5x slower (23 s/frame) than alternatives,
>   which matters for always-on monitoring. Claude Sonnet 5.6 leads exact
>   accuracy at 0.918 but still missed 1/23 print-kills. No evaluated model
>   is deployable-blind; the measurement remains necessary at the frontier.
> - **The pilot is visibly saturating for detection while exact diagnosis
>   still discriminates** — precisely the saturation dynamic the fund exists
>   to stay ahead of. Scaling to harder tasks (temporal sequences, hard
>   negatives, multi-event progressions, private holdout) is the proposed
>   work.
>
> Grading is fully deterministic (exact-match over a versioned schema; no
> LLM-as-judge). Evidence is frozen and reproducible: predictions, run
> provenance, and cost accounting are committed ledgers. The public pilot
> has been externally critiqued and revised once already.

### Task count & splits

> Target: 500+ tasks across at least 6 failure classes (spaghetti, stringing,
> underextrusion, detachment, blobbing, clean hard-negatives), multiple
> printers/cameras/materials, single-frame and temporal frame-pair/group
> modalities. Split: the existing validated 61-task seed plus a portion of
> new collection as the public split (~30%); a large private holdout (~70%)
> of newly collected, never-published frames with hardware-controlled ground
> truth.

### Prior exposure answer (yes-branch explanation)

> The current 61-task pilot seed is public on GitHub, and its upstream frames
> were already public in a HuggingFace dataset before this project began. It
> is offered as the *public* split only. All tasks planned for the private
> holdout split will be newly collected, never-published data — funded
> collection is the core of this proposal. No part of the benchmark has been
> sold or licensed to any AI model developer.

### Exclusivity scope & commercial terms

> Open to discussing leaderboard/platform exclusivity for the private holdout
> benchmark. The pre-existing public pilot seed (already public prior to any
> Kaggle discussions) should remain public as the benchmark's open split;
> we see this as an asset — it demonstrates methodology and allows community
> scrutiny — rather than a conflict.

### Data ownership

> Mixed: the current public pilot is built from licensed third-party sources
> (CC BY 4.0 / CC BY-SA 4.0, attribution preserved in provenance ledgers).
> All newly collected holdout data — print-farm partnerships, controlled
> failure induction on owned hardware, contributor network — will be owned
> outright or collected under agreements granting the necessary rights.

### Budget rationale — DECIDED 2026-12-25: ~$55k, costed as follows

> **$25k — controlled failure data collection.** The core asset: a
> never-published holdout corpus with hardware-controlled ground truth.
> Controlled failure induction runs (spaghetti, detachment, underextrusion,
> first-layer and adhesion failures) across multiple machines, materials and
> lighting conditions; filament and consumables; machine time; operator hours
> for staging, monitoring and capture. Physical data collection is slow and
> unglamorous — precisely why it is under-supplied and precisely what funding
> is for.
>
> **$12k — independent expert adjudication.** Multiple expert annotators per
> item with measured inter-rater agreement, disagreement resolution, and
> documented adjudication trails. This is what turns pilot labels into
> gold-standard ground truth, and the single largest scientific-credibility
> upgrade over the existing seed.
>
> **$13k — benchmark engineering.** Full Harbor packaging at scale, temporal
> and multi-frame task types, harness hardening, public/private split
> infrastructure, leaderboard validation support.
>
> **$5k — evaluation runs and contingency.** Frontier-model evaluation passes
> as new models release (inference benefits from the fund reduce this need);
> contingency for hardware replacement and collection setbacks.
>
> Typical-partnership range $20k–$100k understood; a per-task pricing
> structure consistent with fund guardrails is expected.

## Answers that are facts, not drafting choices

- Harbor format: **proof of concept complete 2026-12-25** — 5 representative
  tasks packaged in canonical Harbor layout, lint-clean, oracle=1.0/nop=0.0
  verified on Modal (`harbor/README.md`). Honest form answer: "Containerized
  (e.g., Docker), not yet Harbor" undersells it; a working port exists and
  full packaging is mechanical scaling work. Recommend answering
  "Containerized, not yet Harbor" with the POC described in the summary, or
  completing full packaging before submitting if time allows
- Maturity: Stage 3 — Testing; the frontier-VLM pilot run (GPT/Gemini/Claude
  vision through the existing harness) is the planned upgrade evidence
- Target capability: Multimodal (vision)
- PII/PHI: No
- Timeline: Less than 6 months
- Funding/IP encumbrance: No

## Owner decisions — RESOLVED 2026-12-25

1. **Organization identity** — DECIDED: apply as an **individual** (Udi
   Ngethe). Form org-type answer: "Other" (individual researcher/builder).
   trustfall.xyz may be referenced as the project home in narrative text but
   the applicant is the individual.
2. **Budget number** — DECIDED: **~$55k**, costed breakdown above.
3. Whether/how to mention the Snapmaker U1 Innovation Fund entry — still open,
   recommendation: one sentence in the summary as third-party validation in
   progress (community-nominated evidence of ecosystem demand).
4. Timeline — currently drafted as "Less than 6 months". Defensible if
   controlled induction runs machines in parallel; 6–12 months is the safer
   answer if collection slips. Minor open choice — confirm at submission time.
4. ~~Frontier-VLM pilot run~~ — DONE 2026-12-25: claude-opus-5-6,
   claude-sonnet-5-6, gemini-4-neon, gpt-6-2-astra run through the frozen
   harness via the Neon AI Gateway (total cost $2.07; both Claudes were in
   a free-inference promotion). Ledgers: `results/seed_*-neon_predictions.jsonl`,
   combined report `results/seed_frontier_report.md`. These are post-freeze
   extension evidence for the application, NOT part of the frozen Snapmaker
   submission metrics.
