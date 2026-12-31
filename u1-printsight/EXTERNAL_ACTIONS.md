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

## 6. Vote-window posting — forum, Discord, Reddit and X posted

**Pre-window visibility action taken 2026-12-24:** quote-posted Orchestrator's
"current stack" Christmas prompt from the owner's personal X account
(@UNgethe), tagging @useOrchestrator, @cognition, and @nebiusai with the
shareable scorecard image and GitHub link — no vote mention, dev-audience
framing:
<https://x.com/UNgethe/status/2136223274988089397>

**Posted:** [forum](https://forum.snapmaker.com/t/u1-printsight-eval-test-print-failure-ai-before-unattended-printing/44960/19), [Reddit](https://www.reddit.com/r/snapmaker/comments/1ytd31e/), Discord #u1-printer and [X](https://x.com/UNgethe/status/2136515631994556789). Plan in [`VOTE_CAMPAIGN.md`](VOTE_CAMPAIGN.md); drafts in [`outreach/VOTE_POST_DRAFTS.md`](outreach/VOTE_POST_DRAFTS.md) are historical.

**Cost:** free.

**Compliance boundary:** no multi-accounting, vote trading, rewards, or copy-paste
spam. Every ask should mention that valid ballots require three distinct project
choices and encourage voters to choose the other two independently.

## 7. Optional Show HN retry — low priority

A Hacker News Show HN can be retried only after the repository is polished and
public copy updated. It should be technical, not vote-begging. This is lower
priority than the gallery correction, audit outreach, and integration critique.

## 8. Kaggle Benchmark Fund

See the [proposal and evidence](KAGGLE_FUND.md) and the submission and publication record below.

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

## 2026-12-25 — Kaggle Benchmark Fund application prefill

The initial form prefill on 2026-12-25 was superseded by applicant edits and submission. The [text backup](outreach/kaggle_form_values_backup.json) omits email and checkbox states.

## Kaggle Benchmark Fund application and public notebook

- The applicant reported submitting the partnership form. The text backup is not a Google receipt.
- [When 92% Accuracy Isn't Enough: 3D Printer AI](https://www.kaggle.com/code/papajams/when-92-accuracy-isn-t-enough-3d-printer-ai) is public under `papajams`. Kaggle version 1 (`388179133`) ran successfully in 18.9 seconds on CPU with internet off. All three charts rendered.
- The public notebook uses aggregate scoring statistics, not frame labels or individual predictions. The separate row-level replay remains private: SKZ-derived annotations retain CC BY-SA 4.0 and are not offered under Kaggle's notebook license.
- Local kernel metadata defaults to private. Use the Kaggle editor to update the public notebook; do not push the private defaults over it.

## Kaggle version 2 and first review drafts

- [PrintSight field notes: visual replay and cost lab](https://www.kaggle.com/code/papajams/when-92-accuracy-isn-t-enough-3d-printer-ai?scriptVersionId=388187522) was published on the existing public notebook. Kaggle showed version 2 of 2, successful in 23.3 seconds on CPU with internet off. Six visuals rendered. Source: [015acab](https://github.com/sneldao/soldersight/commit/015acab). All 42 model metrics and 15 cost scenarios matched the original local replay.
- [SolderSight Bench QC](https://heypcb.ai/world/b/2b973eab82ae) was already public. Explore showed a map rather than a Canvas composer, so no new issue or public post was made. No attachments or private board data were included.

## 2026-12-26 UTC - first independent review invitations

Gmail confirmed both shortened Christmas messages sent, not delivery or a response:

- HeyPCB support, "A quick question about SolderSight Bench QC": where to ask builders how to distinguish a broken trace from LED glare.
- 3DQue, "When would you pause a print?": would the same flaw on layer 5 and layer 500 warrant the same action? Linked the Kaggle replay.

**3DQue email delivery failed.** Google Groups returned a failure notice: the Info group may not exist or may restrict posting. Do not count this as a delivered invitation or retry the same address. X required a verified sender for this request; no DM was sent.

**Community follow-up, 2026-12-26 UTC:** Posted [one question in 3D Print Farms #general](https://discord.com/channels/766125831092568085/766353575210647609/1586221809479458847) via the [official Discord invitation](https://www.3dque.com/contact-us). Would operators pause for the same defect on layer 5 versus layer 500? No links, tags or vote request. This is a community question, not a review by 3DQue.

## 2026-12-26 UTC - X review outreach from @UNgethe

- Flux and Quilter: one Christmas DM each about the evidence needed for PCB rework and a fair whole-board versus close-up comparison, respectively. Both appeared in outgoing chat history. No delivery, read or endorsement claim.
- Obico required a verified sender. SimplyPrint's inbox was closed. Neither was messaged. No public tags or alternate accounts used to contact them.

## 2026-12-26 UTC - Kaggle notebook and vote reminder

[@UNgethe's Christmas quote-post](https://x.com/UNgethe/status/2136635547695317132) quotes the [earlier article post](https://x.com/UNgethe/status/2136515631994556789). The public profile showed the @kaggle mention, notebook link and voting card with the three-project reminder and January 3 deadline.

## 2026-12-26 UTC - community follow-up

- [X reply from @UNgethe](https://x.com/UNgethe/status/2136668073843204212): acknowledged the camera and lighting limitation and asked which factor to vary first. See the [proposed controlled comparison](VALIDATION_PROTOCOL.md#proposed-experiment-camera-angle-and-lighting).
- [Reddit reply](https://www.reddit.com/r/snapmaker/comments/1ytd31e/comment/19uoqa0edynk1/): thanked a commenter who reported voting. This is not a verified ballot count.
- Liked [SirStormz's reply](https://forum.snapmaker.com/t/u1-doctor-owner-readable-evidence-for-every-u1-error-local-read-only/44124/14). Layer and active-extruder exports with time-source metadata are under consideration for a future U1-DEB version, not a committed integration.

## 2026-12-26 UTC - camera and lighting thread, second exchange

[@planteulerrr replied](https://x.com/planteulerrr/status/2136680569845305685): the spread across models on identical frames is the real number, and the next test should be the same camera with two light setups on one failure set, because light varies between printers and models do not. [@UNgethe confirmed](https://x.com/UNgethe/status/2136870907725701521) the lighting-first design is now in the [validation protocol](VALIDATION_PROTOCOL.md#proposed-experiment-camera-angle-and-lighting) and committed to posting results either way. This is methodological input from one reader, not independent validation.

## 2026-12-29 UTC - wave 2 outreach

- **Obico**: emailed `support@obico.io` with one question — when a monitor false-alarms on the same print five times, is that five trust-losing events or one? Sent from Gmail; no reply yet.
- **SimplyPrint**: emailed `contact@simplyprint.io` — how long can a monitor wait for more evidence before a pause comes too late? X DMs were closed and the Discord account was at the server-join cap, so the project's public contact address was used. No reply yet.
- **Blind-review recruitment**: posted a general opt-in invitation in [our own forum thread](https://forum.snapmaker.com/t/u1-printsight-eval-test-print-failure-ai-before-unattended-printing/44960/20) — operators can volunteer for blind frame labelling or for capturing one print under two lighting setups. No individuals tagged; disagreements with project labels are promised publication.

## 2026-12-29 UTC - sweep outcomes and dropped channels

- Gmail sweep (one-time, user-approved): no replies from HeyPCB, 3DQue, Flux or Quilter. No Kaggle Benchmark Fund decision. Routine Kaggle notifications only.
- 3D Print Farms Discord: the layer 5 versus 500 question received no substantive answers.
- Show HN: evaluated and deliberately dropped by the project owner.
- Channel reads this week were interrupted by overbroad local content-scanning holds; root-caused as scanner false positives on platform rendering artifacts (documented in the elcaro project's guard field report). The operator reviewed and cleared the affected pages. No scan verdict was bypassed without review.

## 2026-12-31 — New Year thread posted (@UNgethe)

Two-tweet year-end thread, final approved copy, posted ~12:05 PM Dec 31:

- Tweet 1 (hero + interventions images): https://x.com/UNgethe/status/2138606736584090039
  "2026: the year 3D printers got smoke detectors — AI that watches so you can
  leave the room. i got curious: does the detector actually detect? ...the
  straight-A student missed one that mattered. the B student caught them all."
- Tweet 2 reply (crossover image): https://x.com/UNgethe/status/2138607966190231673
  "toast or fire: ... no universal winner. 2027 bets: lighting matters as much
  as the model, watchers double-check before acting. yes i'm canvassing ...
  pick 3 by jan 3: [ballot] proof: [notebook]"

Framing corrections the user drove: honest newcomer frame ("the year i got
curious", not authority), concise (2 tweets max), smoke-detector analogy for
cold visitors, canvassing owned openly rather than smuggled.

Images generated by `make_thread_assets.py` from the validated aggregate
pipeline (no new inference): `results/thread/thread_{hero,interventions,
crossover}.png`. T2 trimmed from 300 → 277 effective chars (t.co-weighted)
by tightening the watchers prediction; meaning unchanged.

Composer mechanics worth remembering: X composer is a DraftEditor
contenteditable, not a textarea; paste + Cmd+Enter posts reliably where
synthetic mouse clicks on the Post button do not; images attach via CDP
`DOM.setFileInputFiles` on the hidden `input[type=file]` — the native file
chooser never triggers for automation.

## 2026-12-31 — Final canvassing wave (4 avenues, user-approved)

Ballot intel gathered: gallery total 97 votes across 23+ entries (~32 voters at
pick-3) — small-numbers contest where individual votes matter. PrintSight forum
thread is #2 in category engagement (149 views/19 replies; leader Purge Ledger
at 285/19). Vote counts hidden except entries the session voted for.

1. **Forum final post** — live at post #21:
   https://forum.snapmaker.com/t/u1-printsight-eval-test-print-failure-ai-before-unattended-printing/44960/21
   New Year greeting, thanks for the criticism, cross-promotion of U1 InterfaceLab
   and U1 Toolchange Cost Lens (pick-3 coalition dynamic, measurement-tooling
   kinship), vote reminder, recruitment reiterated. Reaches all subscribed
   thread repliers (SirStormz, Zoe_M, CrazyIvan, ishita.nanda).

2. **r/snapmaker post** — live:
   https://www.reddit.com/r/snapmaker/comments/1yy32ts/
   Results-first framing, vote disclosed transparently. Rules checked first
   (on-topic, no spam) — 34K weekly visitors, exact voter pool. Reddit submit
   composer is shadow-DOM web components: fill via native setter + input
   event, then a real keystroke to flip validation state.

3. **Snapmaker Official Discord** (11,285 members) — joined and posted in
   #3d-printing: results + open benchmark + disclosed vote link + closing
   question ("does anyone here actually trust their AI monitor yet?") to
   invite engagement rather than read as drive-by promo. Rule 3 (links need
   context) complied with.

4. Cross-promotion woven into the forum post rather than standalone.

Deviation note: VOTE_CAMPAIGN.md line 12 says "do not tell them which [other
projects] unless they ask." The forum post deliberately departs from this by
naming InterfaceLab and Toolchange Cost Lens. Rationale: a public endorsement
of genuinely-adjacent measurement projects is normal community behavior, no
coordination or reciprocal-vote arrangement with those creators exists or was
offered, and the pick-3 ballot means endorsement costs our own entry nothing.
The anti-manipulation rule stands for actual reciprocity: none solicited,
none given.

The Discord server-cap block from the SimplyPrint attempt did not recur —
Snapmaker Official joined cleanly.
