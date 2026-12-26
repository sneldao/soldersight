# Vote-window posts — owner-approved channel set

Status: voting opened 2026-12-25. Posted on 2026-12-25: forum canonical post
(https://forum.snapmaker.com/t/u1-printsight-eval-test-print-failure-ai-before-unattended-printing/44960/19),
r/snapmaker (https://www.reddit.com/r/snapmaker/comments/1ytd31e/), and Discord
#u1-printer in Snapmaker Official (Christmas-nudge variant). The [X quote post](https://x.com/UNgethe/status/2136515631994556789) is live. The drafts below are historical; targeted audit invitations were withdrawn.

Operational note: the Discourse composer UI intermittently renders as a broken
empty shell. Reliable workaround used for post 19: POST /posts as JSON
({raw, topic_id, nested_post: true}) via page-context fetch with the
X-CSRF-Token meta value, authenticated by the logged-in browser session. Vote mechanics now confirmed live: the entry pins
first at the deep link, ballots require exactly 3 entries, then CONTINUE and
account verification; one ballot per verified account.

Direct vote card:

https://app.easypromosapp.com/gallery/3056330/428320/810194477

Canonical repository:

https://github.com/sneldao/soldersight/tree/main/u1-printsight

Important voter friction: a valid ballot appears to require **three distinct
project choices**. Never offer vote trading, rewards, or instructions to use
multiple accounts. Encourage voters to choose two other projects they genuinely
support.

## Pre-posting channel checklist

- **Forum:** use the existing `papa` login. Post in the PrintSight submission
  thread. Embed the scorecard image with the markdown shown below.
- **Discord:** confirm the correct Snapmaker server/channel and current
  self-promotion norms before posting. Keep it conversational; do not paste
  the forum essay.
- **Reddit:** read current subreddit rules immediately before posting. Prefer
  r/snapmaker for the competition post and r/LocalLLaMA for the technical
  evaluation post. Do not carpet-post the same copy.
- **X:** attach `results/shareable_scorecard.jpg` as native media rather than
  relying on link previews. Use the alt text below.

## Snapmaker forum voting-open post

```markdown
Voting is now open for the Innovation Fund gallery. If you think U1 owners should be able to measure print-failure AI before trusting it, here is my entry:

**#44960 — U1 PrintSight Eval**
https://app.easypromosapp.com/gallery/3056330/428320/810194477

![Frozen 61-task / 42-group pilot evidence scorecard showing the clean-frame false-alarm versus missed print-kill tradeoff](https://raw.githubusercontent.com/sneldao/soldersight/main/u1-printsight/results/shareable_scorecard.jpg)

The short version: in the frozen pilot, one model false-alarmed only **1/34** clean frames but missed **5/23** print-kill interventions; another caught every print-kill intervention but false-alarmed on **6/34** clean frames. PrintSight exists to make that tradeoff measurable before unattended printing.

The project is open and reproducible: deterministic grader, 61 licensed real-image tasks across 42 groups, five-minute no-key smoke test, group-aware statistical intervals, U1 hard-negative scenario slicing, interactive evidence explorer, externally critiqued integration contract, blind label-audit packet, and owner-controlled U1 validation protocol.

Validation is active rather than finished: blind label-review requests are out to two independent community reviewers. U1 Doctor author SirStormz has already returned substantive integration criticism, and the additive v0.3 schema response is implemented publicly; hanye and the blind auditors remain pending. Negative criticism will continue to be published transparently.

Important voting note: a valid ballot appears to require **three distinct project votes**. There are many strong entries, so please choose two others you genuinely think deserve support.

And if you do not want to vote for this, technical criticism is still welcome — especially from people building monitoring, incident capture, or failure-recovery tools. The benchmark only becomes useful if the ecosystem challenges it.
```

## Discord short post

```text
Voting is open for the Snapmaker Innovation Fund. My entry is #44960 U1 PrintSight Eval: an open deterministic benchmark that measures whether print-failure AI false-alarms on clean frames or misses print-kill events before you trust it unattended.

Pilot tradeoff: Nemotron 1/34 clean false alarms but 5/23 missed print-kills; GLM 0/23 missed print-kills but 6/34 clean false alarms. Which tradeoff would you accept?

Vote card: https://app.easypromosapp.com/gallery/3056330/428320/810194477
Repo/evidence: https://github.com/sneldao/soldersight/tree/main/u1-printsight

Note: ballots need 3 distinct project choices, so please pick two other entries you genuinely like too.
```

## r/snapmaker post draft

Check the current subreddit rules and self-promotion norms before using this.

```markdown
Title: I built an open benchmark to measure when print-failure AI is wrong before it pauses a Snapmaker U1

I’m working on U1 PrintSight Eval, an open deterministic benchmark for camera-based print-failure decisions. The question is not “did the model detect something?” but what decision it would have made: defect type, severity, recommended action, confidence, latency, and cost.

In the frozen 61-task / 42-source-group pilot, the two hosted vision models landed on very different operating points:

- Nemotron Super VL: 0.836 exact accuracy, only 1/34 clean-frame false alarms, but 5/23 missed print-kill interventions
- GLM-5.3-Flash: 0.754 exact accuracy, 0/23 missed print-kill interventions, but 6/34 clean-frame false alarms

The point is not to crown a winner from 61 rows. It is to make the false-alarm versus missed-intervention tradeoff measurable before anyone trusts unattended monitoring. The repo includes the licensed seed corpus, deterministic grader, five-minute no-key smoke test, frozen prediction ledgers, group-aware statistical intervals, U1 hard-negative scenario slices, an interactive evidence explorer, and a hardware validation protocol.

Important limitations: labels are still pilot labels pending independent blind review, and all four current U1 positives come from one physical loose-filament event. Public U1 data is overwhelmingly healthy, which is exactly why owner-controlled hardware validation is needed. One encouraging ecosystem sign: U1 Doctor's author has already reviewed the integration contract critically, and the additive v0.3 schema revision implements his cannot-tell/structured-evidence/null-reason/print-state feedback without mutating frozen evidence.

Repo: https://github.com/sneldao/soldersight/tree/main/u1-printsight

This is also my Snapmaker Innovation Fund entry (#44960). If you think the project is useful, the vote card is https://app.easypromosapp.com/gallery/3056330/428320/810194477 — ballots appear to require three distinct project choices, so please support two other entries you genuinely like as well. Either way, technical criticism is welcome.
```

## r/LocalLLaMA technical post draft

This should be primarily technical. Do not lead with voting.

```markdown
Title: Evaluating vision-language print-failure detectors without an LLM judge: false alarms vs missed print-kill events

I built a small deterministic benchmark for camera-based 3D-print failure detection and ran two hosted VLMs through it. The interesting result is not “which model is smarter” but the operating-point tradeoff:

- Nemotron Super VL: 0.836 exact, 1/34 clean false alarms, 5/23 missed print-kill interventions, mean 4.8s, $0.11
- GLM-5.3-Flash: 0.754 exact, 6/34 clean false alarms, 0/23 missed print-kill interventions, mean 13.7s, $0.059

The harness scores defect type, severity, action, confidence, latency, and cost on 61 licensed real-image tasks across 42 source groups. It uses code-based grading, frozen prediction ledgers, group-aware bootstrap intervals, scenario slicing, and a static evidence explorer — no LLM judge.

The uncertainty analysis also changed the conclusion shape: Nemotron’s exact-accuracy advantage over GLM is not statistically decisive on this small correlated seed (difference 0.082, cluster bootstrap 95% CI approximately -0.030 to 0.209), but the harm split is clearer. Nemotron false-alarmed less often while missing more print-kill interventions.

The data is small and imperfect: labels are agent-assisted pending independent blind audit, and all U1 positives come from one physical event. But even this pilot shows why one accuracy number is not enough when the harm of a false alarm differs from the harm of missing a print-kill failure. The integration schema has also already improved through external criticism: U1 Doctor's author prompted a backwards-compatible v0.3 revision adding a prediction-only indeterminate/cannot-tell state, structured visual/telemetry evidence, telemetry null reasons, and controlled print states.

Repo: https://github.com/sneldao/soldersight/tree/main/u1-printsight

Happy to answer technical questions about cluster leakage, confidence separation, reference-frame evaluation, or why the current reference-arm evidence is intentionally not overclaimed. It is also entered in the Snapmaker Innovation Fund as #44960; vote card: https://app.easypromosapp.com/gallery/3056330/428320/810194477
```

## X post draft

Attach `results/shareable_scorecard.jpg` as native media.

```text
Before AI pauses your U1, measure when it is wrong.
Pilot: one VLM false-alarmed 1/34 clean frames but missed 5/23 print-kills; another caught all print-kills but false-alarmed 6/34.
Open benchmark: https://github.com/sneldao/soldersight/tree/main/u1-printsight
Vote #44960: https://app.easypromosapp.com/gallery/3056330/428320/810194477
```

Suggested alt text for the attached image:

```text
Frozen 61-task / 42-group U1 PrintSight pilot scorecard. Nemotron Super VL scored 0.836 exact accuracy with 1/34 clean false alarms but 5/23 missed print-kill interventions. GLM-5.3-Flash scored 0.754 exact accuracy with 0/23 missed print-kill interventions but 6/34 clean false alarms.
```

## Mid-window technical reminder draft

Use only if there is real discussion or a substantive validation update. Do not
post as a naked bump.

```markdown
One technical detail in #44960 U1 PrintSight Eval that may be useful even if you do not vote for it: exact accuracy is not the safety metric.

In the frozen pilot, Nemotron’s exact-accuracy advantage over GLM is not statistically decisive on the small correlated seed, but the harm split is clearer: fewer clean false alarms came at the cost of more missed print-kill interventions. That is why the benchmark reports false alarms, missed print-kill interventions, group-aware uncertainty, confidence separation, latency, and cost instead of one leaderboard number.

Evidence explorer/report: https://github.com/sneldao/soldersight/tree/main/u1-printsight
Vote card: https://app.easypromosapp.com/gallery/3056330/428320/810194477
```

## Final reminder draft

```markdown
Final voting reminder for #44960 U1 PrintSight Eval:
https://app.easypromosapp.com/gallery/3056330/428320/810194477

If unattended print monitoring matters to you, the project is open measurement infrastructure for the central safety tradeoff: clean-frame false alarms versus missed print-kill interventions. Everything inspectable: frozen ledgers, deterministic grader, statistics, scenario slices, evidence explorer, audit packet, and validation protocol.

Remember that a valid ballot requires three distinct project choices — please support two other entries you genuinely like as well.
```
