# Vote-window operations plan — December 25 to January 3

Status: prepared for the owner-approved forum, Discord, Reddit, and X
channels. No vote-window posts have been made yet. Validation outreach is
already underway separately. All tactics here are legitimate visibility/
community engagement: no vote trading, no duplicate accounts, no rewards for
votes, and no misleading claims.

Direct voting-card link:

https://app.easypromosapp.com/gallery/3056330/428320/810194477

Important voter friction: the EasyPromos rules described in the competition
require a ballot to include **three distinct projects**. Every voting ask
should mention that voters need to choose two other projects they genuinely
like; do not tell them which unless they ask, and never offer reciprocal votes.

## Objectives

1. Get enough legitimate community visibility to reach the sponsorship top-10
   review shortlist.
2. Convert attention into substantive ecosystem evidence: questions, critique,
   audit volunteers, integration feedback.
3. Make every public claim traceable to the repository within one click.

## Message hierarchy

Lead with the voter benefit and memorable numbers:

> Before AI pauses your U1, measure when it is wrong. In the pilot, one model
> false-alarmed only 1/34 clean frames but missed 5/23 print-kill
> interventions; another caught every print-kill but false-alarmed on 6/34
> clean frames.

Then the artifact:

> open deterministic 61-task / 42-group benchmark; no LLM judge; no-key
> five-minute reproduction; clickable evidence explorer.

Then the sponsorship need:

> public U1 data is overwhelmingly healthy and all current U1 positives are one
> physical event; hardware enables owner-controlled toolchange/purge negatives
> and multiple independent failure events.

Only then limitations:

> pilot labels pending independent audit; small sample; not production-control
> evidence.

## Channel plan

### Snapmaker forum — primary canonical post

Timing: as soon as voting opens.

Purpose: direct voters to EasyPromos, summarize benefits, provide three-project
ballot reminder, and invite technical critique. Include the scorecard image and
direct links to smoke test/explorer/protocol.

### Snapmaker Discord

Timing: voting open, then one careful reminder mid-window if discussion occurs.

Tone: short, not a press release. Ask a real question: “Would you tolerate 6/34
clean false alarms if it meant 0/23 missed print-kill events?” Link to the
evidence explorer rather than only asking for votes.

### Reddit

Do not carpet-post. Check current subreddit rules first.

- r/snapmaker: most relevant if self-promotion rules allow.
- r/3Dprinting: only if the post is framed as a technical evidence/discussion
  post, not vote begging.
- r/LocalLLaMA: emphasize deterministic evaluation, cost/latency, VLM failure
  modes, group leakage, and confidence calibration. Do not lead with voting.

### X / TikTok / YouTube community post

Use the scorecard image or 15–30 second cutdown. One sentence, one question,
one link. The goal is click-through to evidence, not a thread full of boilerplate.

### dev.to / long-form update

Publish only if there is a real technical update to add: statistical intervals,
scenario slicing, audit packet, or integration critique. Otherwise it looks
like repetitive promotion.

## Outreach priorities during voting

The non-public evidence-building asks have already been sent before voting:
CrazyIvan and RepairAndTinker for blind label review, plus U1 Doctor and hanye
for integration critique. U1 Doctor has already returned substantive criticism
and the additive v0.3 schema response is implemented; hanye and the blind
auditors remain pending. During the vote window, the priority is to answer
responses quickly rather than send more cold asks. At most one concise
follow-up is appropriate for high-value nonresponders.

These are not vote asks. They are evidence-building asks. A critical response
is still useful and can be publicly acknowledged with permission.

## Response protocol

Respond quickly and substantively to every question. Suggested answers:

- **“Why not just use a better model?”** Because the benchmark does not assume
  one winner. It measures the false-alarm/missed-intervention operating point,
  cost, latency, confidence, and transfer risk before a model is trusted.
- **“Is 61 tasks enough?”** No. It is a pilot large enough to expose harness
  and operating-point questions, not a final population estimate. The report
  now includes group-aware uncertainty and explicit acceptance targets.
- **“Why sponsorship if you already have U1 frames?”** Public frames are mostly
  healthy and all positives are one event. Owner-controlled capture is needed
  for normal U1 toolchange/purge negatives and multiple independent failures.
- **“Does it control the printer?”** No. It is offline measurement
  infrastructure. Control requires a separate safety design.
- **“Can my monitor use it?”** Yes — point to `INTEGRATION.md`, the ten-minute
  quickstart, and the ten-row input-only review packet.

## Metrics to track daily

- EasyPromos vote position if visible;
- forum views/replies/likes;
- Discord/Reddit comments that contain substantive questions;
- label-audit volunteers;
- integration feedback responses;
- GitHub stars/traffic if available, but do not treat stars as the goal.

## Final-week cadence

- Dec 25: canonical forum voting-open post + Discord short post.
- Dec 26–27: answer questions; publish any substantive audit/integration
  update if received.
- Dec 28–29: one technical post emphasizing evidence explorer/statistics, not a
  naked bump.
- Dec 30–Jan 1: one reminder only if there is new information or a genuine
  question to discuss.
- Jan 2–3: final concise reminder with direct voting link and three-project
  ballot instruction.

If a post gets no engagement, do not keep reposting the same copy. Improve the
artifact or answer a real question instead.
