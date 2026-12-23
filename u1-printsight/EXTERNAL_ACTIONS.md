# External actions requiring owner approval

Status: prepared, not executed. Nothing below has been posted, sent, uploaded,
or purchased. This file exists so the remaining frontrunner actions are explicit
rather than accidentally implied by the repository.

## 1. Gallery/forum copy correction — recommended before freeze

**Action:** post the prepared gallery-card correction in the original forum
submission topic and tag `@Zoe_M`, using the exact draft in
[`PUBLIC_COPY.md`](PUBLIC_COPY.md).

**Cost:** free.

**Why:** moves the user benefit and measured numbers into the first voter-facing
screen, fixes meaningful captions/alt text, and asks whether the visible
category/tag can correctly say Software rather than “Workflow; Open Source.”

## 2. Small paid reference-frame ablation — high value if credentials exist

**Action:** run five frame-pair tasks for two models with references stripped,
then publish the comparison even if negative.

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

## 4. Send blind label-audit packet — needs recipient choice

**Action:** send `results/label_audit/u1_label_audit_packet.zip` to one trusted
3D-printing reviewer, together with the draft in
[`outreach/LABEL_AUDIT_REQUEST.md`](outreach/LABEL_AUDIT_REQUEST.md).

**Cost:** free except reviewer time.

**Safety check performed:** the ZIP contains instructions, blind assets,
contact sheets, audit-ID-renamed images, and attribution. It does not contain
the maintainer key, task JSONL, provenance, or ground truth.

**Owner choice needed:** recipient and channel. Do not send the maintainer key.

## 5. Send adjacent-builder review packet — needs recipient choice

**Action:** contact one or two adjacent builders — strongest first candidates
are U1 Guardian, U1 Doctor, U1 PrintGuard, hanye, or RescueDeck — using drafts
in [`outreach/INTEGRATION_REVIEW_DRAFTS.md`](outreach/INTEGRATION_REVIEW_DRAFTS.md)
and the packet ZIP.

**Cost:** free except builder time.

**Safety check performed:** the input-only rows omit `ground_truth` and strip
upstream/benchmark label metadata. The sendable ZIP excludes
`maintainer_answer_key.jsonl` and includes attribution.

**Owner choice needed:** recipient and whether contact is public forum reply,
Discord DM, or another channel. Written criticism is enough; a ten-row export is
a bonus.

## 6. Vote-window posting — only after voting opens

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
