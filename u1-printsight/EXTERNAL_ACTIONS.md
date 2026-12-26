# External actions requiring owner approval

Status: mixed. The gallery/forum correction, two integration-review requests,
and two blind label-audit requests were posted on 2026-12-23. On 2026-12-24 the
organizer applied the revised card brief; the targeted audit requests were
withdrawn after a community objection to cold-tagging (apology posted, open
invitation stands). Nothing has been purchased.

This file exists so the remaining frontrunner actions are explicit rather than
accidentally implied by the repository.

## 1. Gallery/forum copy correction — brief applied by organizer; title tweak requested

**Action taken:** posted the prepared gallery-card correction in the original
forum submission topic and tagged `@Zoe_M` on 2026-12-23, then edited that
reply to embed the frozen pilot scorecard inline and update the proposed copy
after the first external integration critique:
<https://forum.snapmaker.com/t/u1-printsight-eval-test-print-failure-ai-before-unattended-printing/44960/9>

**Cost:** free.

**Why:** moves the user benefit and measured numbers into the first voter-facing
screen, fixes meaningful captions/alt text, and asks whether the visible
category/tag can correctly say Software rather than “Workflow; Open Source.”

**Organizer response 2026-12-24:** Zoe_M applied the revised card brief
(verified in the live card metadata: benefit-first copy, pilot numbers, GitHub
link). She noted a 50-character title limit; the entry title still displays as
plain "U1 PrintSight Eval". A concise follow-up requested the title
"U1 PrintSight Eval — measure print-failure AI" (45 characters) if still
possible before the freeze:
<https://forum.snapmaker.com/t/u1-printsight-eval-test-print-failure-ai-before-unattended-printing/44960/15>

**Remaining dependency:** possible title update; the original forum post
opening has not been rewritten (staff-only edit).

## 2. Small paid reference-frame ablation — skipped for now

**Owner decision:** skip for now on 2026-12-23. The harness and exact commands
remain prepared if this becomes useful after the freeze.

**Action if later approved:** run five frame-pair tasks for two models with
references stripped, then publish the comparison even if negative.

**Estimated cost:** approximately **$0.014** at the same Nebius list-price
basis as the frozen runs (five rows × Nemotron + five rows × GLM). Actual billed
cost can differ; use a hard expectation of **under $0.05**, not zero.

**Blocker:** the current shell does not contain a Nebius Token Factory key. It
only contains an OpenAI-compatible gateway key for a different endpoint. For a
clean controlled comparison, the stripped arm should use the same provider and
model slugs as the frozen reference-conditioned ledgers.

**Exact prepared commands:** [`REFERENCE_ARM.md`](REFERENCE_ARM.md).

## 3. Optional v0.3 seed expansion — not recommended before freeze

**Action:** add upstream SKZ row `037406031a782df2` as one additional
independent underextrusion event, then run one row for each model.

**Estimated incremental inference cost:** approximately **$0.003** at the same
Nebius list-price basis; actual billed cost can differ.

**Why deferred:** the image is visually plausible but upstream marks it
`not_independently_reviewed`; the v0.2 frozen evidence package is cleaner and
more credible if left unchanged immediately before the deadline. The documented
candidate remains available for a visible v0.3 experiment after the freeze or
after blind audit feedback.

Details: [`SEED_EXPANSION_CANDIDATES.md`](SEED_EXPANSION_CANDIDATES.md).

## 4. Send blind label-audit packet — targeted requests withdrawn after community objection

**Action taken:** posted a public blind-audit request to CrazyIvan in the
PrintSight thread on 2026-12-23, with the packet attached:
<https://forum.snapmaker.com/t/u1-printsight-eval-test-print-failure-ai-before-unattended-printing/44960/10>

Because the submission deadline is close, also posted a transparent fallback/
second-reviewer request to RepairAndTinker:
<https://forum.snapmaker.com/t/u1-printsight-eval-test-print-failure-ai-before-unattended-printing/44960/11>
If both respond, independent agreement/disagreement is additional validation
evidence rather than duplicated effort.

**Cost:** free except reviewer time.

**Safety check performed:** the ZIP contains instructions, blind assets,
contact sheets, audit-ID-renamed images, and attribution. It does not contain
the maintainer key, task JSONL, provenance, or ground truth.

**Community objection 2026-12-24:** CrazyIvan publicly objected to being
cold-tagged without prior interest in the project ("you must not target
people"; a general request for volunteers would have been acceptable). Both
targeted requests were withdrawn with a public apology:
<https://forum.snapmaker.com/t/u1-printsight-eval-test-print-failure-ai-before-unattended-printing/44960/14>

**Lesson recorded:** do not cold-tag individual forum members for favors or
reviews, regardless of their expertise. Open invitations posted generally are
the acceptable norm in this community.

**Remaining dependency:** none active. The packet in post 10 remains public for
anyone independently interested, but no further individual audit requests will
be sent. If a volunteer ever completes blind labels, do not send the maintainer
key until they explicitly agree to adjudicate after returning blind labels;
even then prefer publishing blind responses first.

## 5. Send adjacent-builder review packet — first critique received; hanye response pending

**Action taken:** posted concrete integration-review requests with the
input-only packet on 2026-12-23:

- U1 Doctor: <https://forum.snapmaker.com/t/u1-doctor-owner-readable-evidence-for-every-u1-error-local-read-only/44124/11>
- hanye, answering their local grading/license/schema/deadline questions: <https://forum.snapmaker.com/t/u1-sponsorship-hanye-local-first-print-farm-monitoring-console/43823/7>

**Cost:** free except builder time.

**Safety check performed:** the input-only rows omit `ground_truth` and strip
upstream/benchmark label metadata. The sendable ZIP excludes
`maintainer_answer_key.jsonl` and includes attribution.

**Response received:** SirStormz replied with substantive U1 Doctor telemetry
and vocabulary criticism on 2026-12-23:
<https://forum.snapmaker.com/t/u1-doctor-owner-readable-evidence-for-every-u1-error-local-read-only/44124/12>
The additive v0.3 schema revision implements the four requested contract
improvements without mutating frozen v0.2 evidence; see
[`INTEGRATION_REVIEW.md`](INTEGRATION_REVIEW.md). An implementation summary and
scope acknowledgement was posted back to SirStormz:
<https://forum.snapmaker.com/t/u1-doctor-owner-readable-evidence-for-every-u1-error-local-read-only/44124/13>

**Remaining dependency:** hanye response. PrintGuard already had a prior
general integration comment, so no additional packet follow-up has been sent
there yet. Written criticism is enough; a ten-row export is a bonus.

## 6. Vote-window posting — only after voting opens

**Pre-window visibility action taken 2026-12-24:** quote-posted Orchestrator's
"current stack" Christmas prompt from the owner's personal X account
(@UNgethe), tagging @useOrchestrator, @cognition, and @nebiusai with the
shareable scorecard image and GitHub link — no vote mention, dev-audience
framing:
<https://x.com/UNgethe/status/2136223274988089397>

**Action:** execute the channel plan in [`VOTE_CAMPAIGN.md`](VOTE_CAMPAIGN.md)
using drafts in [`outreach/VOTE_POST_DRAFTS.md`](outreach/VOTE_POST_DRAFTS.md).

**Cost:** free.

**Compliance boundary:** no multi-accounting, vote trading, rewards, or copy-paste
spam. Every ask should mention that valid ballots require three distinct project
choices and encourage voters to choose the other two independently.

## 7. Optional Show HN retry — low priority

A Hacker News Show HN can be retried only after the repository is polished and
public copy updated. It should be technical, not vote-begging. This is lower
priority than the gallery correction, audit outreach, and integration critique.

## 8. Kaggle Benchmark Fund — strategy captured, application in preparation

**Research completed 2026-12-25.** The $5M Kaggle Benchmark Fund (with Google
DeepMind, launched 2026-12-08, rolling applications, decisions in the new
year) is an active opportunity and PrintSight fits priority area 4 (Physical
Engineering — Spatial & Hardware). Full analysis, the verbatim application-form
questions with our positions, the Harbor packaging requirements, the
private-holdout contamination constraint, and the action plan live in
[`KAGGLE_FUND.md`](KAGGLE_FUND.md).

Key strategic consequences:

- HuggingFace publication of the seed is on hold until application strategy
  is settled (Kaggle exclusivity preference; upstream frames are already
  public on HF anyway)
- the private holdout split must be newly collected, never-published data —
  that is what funding would pay for
- immediate evidence work: frontier-VLM pilot run + Harbor format proof of
  concept

**Status:** application not yet drafted; owner decisions needed on
organization identity and budget.

## 2026-12-25 — dev.to credibility article published

- URL: https://dev.to/papajams/your-printers-ai-smoke-detector-false-alarms-18-of-the-time-or-misses-1-in-5-fires-pick-one-jnp
- Account: papajams (dev.to)
- Title: "Your printer's AI smoke detector false-alarms 18% of the time — or misses 1 in 5 fires. Pick one."
- Smoke-detector allegory framing; hero illustration (Manus), operating-point chart, confidence-calibration chart
- Tags: #3dprinting #ai #machinelearning #llm (note: "benchmarks" does not exist as a dev.to tag — substituted #llm)
- AI disclosure set to "Some AI (AI-assisted)" — honest middle option
- Zero vote/contest content by design — credibility asset for Kaggle Benchmark Fund application and general distribution
- Editor automation notes: dev.to tag widget needs insertText + ArrowDown + Enter with highlight verification per tag; NEVER press Backspace in tag input (deletes selected pills); cover image via hidden #cover-image-input file input

## 2026-12-25 — X vote post from @UNgethe (quote of stack post)

- URL: https://x.com/UNgethe/status/2136515631994556789
- Quote-post of the Dec 24 Orchestrator stack post (2136223274988089397)
- Text: "new writeup: the AI watching your 3D printer can cry wolf or sleep through the fire — we measured both on real frames, frontier models included <devto> @snapmaker innovation fund voting closes jan 3 — a vote would mean a lot 🎁 <vote link>"
- Includes dev.to article link + easypromos vote card deep link; tags @snapmaker
- Note: ego browser was logged into @thisyearnofear; X multi-account switcher used to switch to @UNgethe (no credentials needed — all five user accounts are linked in the switcher)
- X composer notes: quote composer uses plain textarea "Add a comment"; Repost menu -> Quote flow; paste via keyboard.paste works

## 2026-12-25 — Kaggle Benchmark Fund application PRE-FILLED (not submitted)

- Form: https://services.google.com/fb/forms/kagglebenchmarkpartnership/ — open in ego-browser task space "kaggle fund application" (tab must stay open; form has no save state)
- All fields filled except: email + confirm email (unknown — owner must add) and reCAPTCHA/Submit (owner completes after review)
- Pre-filled identity: Udi Ngethe, "Independent researcher / benchmark builder", org "Independent — trustfall.xyz", https://trustfall.xyz, type Other
- Key answers: exclusivity open-to-discussing; encumbrance No; prior exposure Yes + honest details; ownership Mixed; capability Multimodal + trust/uncertainty calibration; maturity Stage 3; Harbor "Yes, already in Harbor format" (POC-verified judgment call); PII No; budget 55000; timeline <6mo; both ack checkboxes pre-checked
- Visually verified: org type, exclusivity, encumbrance, prior exposure, ownership, benchmark name, summary, Harbor, PII, budget, timeline. Click-confirmed but not visually verified: capability checkboxes, maturity, ack checkboxes (page screenshot rendering went flaky)
- Full field values backed up in outreach/kaggle_form_values_backup.json — re-fill is scripted (~3 min) if the tab dies

## Kaggle Benchmark Fund application and public notebook

- The applicant reported submitting the partnership form. The text backup is not a Google receipt.
- [When 92% Accuracy Isn't Enough: 3D Printer AI](https://www.kaggle.com/code/papajams/when-92-accuracy-isn-t-enough-3d-printer-ai) is public under `papajams`. Kaggle version 1 (`388179133`) ran successfully in 18.9 seconds on CPU with internet off. All three charts rendered.
- The public notebook uses aggregate scoring statistics, not frame labels or individual predictions. The separate row-level replay remains private: SKZ-derived annotations retain CC BY-SA 4.0 and are not offered under Kaggle's notebook license.
- Local kernel metadata defaults to private. Use the Kaggle editor to update the public notebook; do not push the private defaults over it.
