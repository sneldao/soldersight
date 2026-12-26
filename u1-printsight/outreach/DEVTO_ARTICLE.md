# dev.to article — v2 (allegory-driven rewrite)

Historical draft. [Published article](https://dev.to/papajams/your-printers-ai-smoke-detector-false-alarms-18-of-the-time-or-misses-1-in-5-fires-pick-one-jnp). For current claims use the [six-model report](../results/seed_frontier_report.md): zero missed pauses is not perfect detection, and latency was not measured under matched conditions.

---

TITLE OPTIONS:

1. The smoke detector problem: we measured the AI that watches your 3D printer
2. Your printer's AI smoke detector false-alarms 18% of the time — or misses 1 in 5 fires. Pick one.
3. Nobody tests the smoke detector: benchmarking the AI that watches your 3D printer

(recommendation: #2 — it's the tradeoff in one sentence, and "pick one" is the hook)

---

BODY:

Every kitchen smoke detector owner knows the two ways it can fail.

It can shriek at burnt toast at 7am until you rip the batteries out in
frustration — congratulations, you now have no smoke detector. Or it can
stay politely silent while something actually burns, in which case you never
had one either. The whole point of the device lives in the gap between those
two failure modes, and yet when you buy one, the box tells you almost nothing
about either.

Now here's the 2026 version: vision-language models are being wired up to
watch 3D printers and pause them when a print fails. The printer is a robot
that heats plastic to 250°C and runs unattended for days. The AI is the
smoke detector. And just like the smoke detector, it can fail in exactly two
directions:

- **cry wolf** — pause a healthy print at 3am. Cost: your machine time, your
  patience, and eventually your trust. Ten false alarms in, users disable
  the feature forever;
- **sleep through the fire** — watch a spaghetti catastrophe extrude itself
  into a plastic birds' nest and serenely classify it as fine. Cost: the
  whole print, the plate, sometimes the nozzle — rarely, worse.

The uncomfortable part: essentially nobody shipping these systems publishes
either number. So we built a measuring device for the measuring device —
**U1 PrintSight Eval**, an open, deterministic benchmark — and pointed it at
real vision models on real failure frames. What came back is a lesson in why
"accuracy" is the wrong question.

[HERO ILLUSTRATION: split-panel — smoke detector over a kitchen stove on the
left, camera watching a 3D printer mid-spaghetti-failure on the right]

## 61 frames, frozen evidence, and no LLM grading itself

The benchmark is 61 frame tasks in 42 groups: chamber-camera frames from a
Snapmaker U1, plus licensed frames from a public print-monitoring dataset for
defect diversity. Each task shows the model a frame (sometimes a frame pair)
and demands structured output: defect type, severity, recommended action,
confidence, evidence. A deterministic grader scores it against audited,
frozen labels.

Three design rules carry the weight:

**Nothing fuzzy is allowed into scoring.** No LLM-as-judge, no embedding
similarity, no "close enough." The grader is exact-match logic over a
versioned schema. If the truth is `spaghetti` and the model says `stringing`,
that's a wrong answer with a measurable consequence, not a philosophical
debate about filament morphology.

**Evidence is frozen and reproducible.** Predictions, run provenance, cost
accounting — all committed ledgers. Re-run the grader, get bit-identical
reports. When external critique improved our schema mid-project, the frozen
metrics stayed frozen; the improvement was purely additive. Evals that can be
quietly edited after the fact aren't evidence, they're marketing.

**Report the operating point, not the leaderboard number.** Collapsing false
alarms and missed fires into one accuracy figure is like rating a smoke
detector "92% correct" — it tells you nothing about which way it fails. We
report both directions separately.

## The mirror image

Here is the pilot table — six vision-language models, same 61 frames,
same deterministic grader. Read it in two bands, because the frontier
flagships and the mid-tier open models are telling different parts of the
story:

[CHART 1: the operating-point chart — false-alarm rate vs missed-print-kill
rate per model]

| model | exact acc | false alarms on clean frames | missed print-kill events | mean latency |
| --- | ---: | ---: | ---: | ---: |
| Gemini 4 Neon | 0.869 | **0/34 (0%)** | **0/23 (0%)** | 22.9 s |
| Claude Sonnet 5.6 | **0.918** | 1/34 (3%) | 1/23 (4%) | 4.9 s |
| GPT-6.2 Astra | 0.869 | 1/34 (3%) | 1/23 (4%) | 4.3 s |
| Claude Opus 5.6 | 0.852 | 2/34 (6%) | 1/23 (4%) | 5.1 s |
| Nemotron-3.5-Super-VL | 0.836 | 1/34 (3%) | **5/23 (22%)** | 4.8 s |
| GLM-5.3-Flash | 0.754 | **6/34 (18%)** | 0/23 (0%) | 13.7 s |

Read this the way a print-farm operator would:

**Nemotron is the smoke detector that sleeps through fires.** Almost never
cries wolf — but it let more than one in five print-kill moments sail past.
It looked at frames containing tangled clumps of loose filament and called
them clean because the straight extrusion lines "looked like priming
behavior." If accuracy is all you read (0.836, the higher number!) this is
the model you'd ship. It is also the model that fails at the one job the
system exists for.

**GLM is the smoke detector that shrieks at toast.** It caught *every single
print-kill event* — zero misses — but false-alarmed on nearly one in five
healthy frames, mostly by looking at intentional sparse geometry (thin
lattice towers, deliberate single-wall structures) and diagnosing "stringing"
or "detachment." Ship this one and your users unplug it within a month.

Neither is deployable. And which one is *closer* to deployable has nothing to
do with their accuracy ranking — it depends entirely on whether you run fifty
machines (misses are catastrophic, false alarms are staffing overhead) or one
printer in your garage (false alarms are the death of the feature). The
benchmark's job isn't to crown a winner; it's to force this question into the
open before the printer is unattended.

**Now look at the frontier rows — this is where it gets interesting.** The
flagships compress the tradeoff enormously: missed print-kills drop from
Nemotron's 22% to around 4%. Gemini 4 Neon even posts a perfect detection
record on the pilot — zero false alarms, zero missed fires. Time to declare
victory? Not quite, and the reasons are exactly why measurement has to keep
up with models:

- Gemini's exact accuracy is only 0.869 — same as GPT-6.2 Astra. It detects
  everything and cries wolf never, but still misnames defect types or
  misjudges severity on the way to action. Detection is nearly solved at the
  frontier; *diagnosis* is not.
- It takes 23 seconds per frame — five times slower than Sonnet. For an
  always-on monitor watching a farm of printers, latency is a deployment
  parameter, not a footnote.
- Claude Sonnet 5.6 has the best exact accuracy of the panel (0.918) and
  *still* missed one print-kill in twenty-three. Four percent sounds small
  until you price it: at fifty printers running nights, that is a failure
  the system was built to catch walking through the door every few weeks.
- And the meta-lesson: the pilot is already saturating for detection at the
  frontier. Benchmarks that don't grow harder stop measuring — which is why
  the next version needs temporal sequences, nastier hard negatives, and a
  private holdout the models have never seen.

[CHART 2: confidence-when-right vs confidence-when-wrong, or severity
under-escalation visual]

## What the frames taught us

Building this was itself an education in how dirty real-world eval data is:

**Public labels lie.** Source labels turned out to be wrong, uncertain, or
misaligned with what the frame actually shows often enough that per-frame
audit was unavoidable. Any benchmark scraped together without that
adjudication inherits the errors invisibly — and then reports them as model
mistakes.

**There is no clean reference.** We tried giving models an earlier frame of
the same print as a reference point. But real reference frames come from
failure *progressions* — several already contain loose, disordered material.
Production systems never compare against a clean template; they compare
against whatever the camera saw an hour ago, which may already be failing.
The eval has to represent that, so ours does.

**The eval lives in the hard negatives.** Intentional sparse geometry —
thin towers, lattice work, priming lines — is the single most valuable task
category, because it's exactly what separates a monitor from a noise machine.
Almost every false alarm either model produced came from this geometry.

**Confidence is a hint, not a threshold.** Nemotron averaged 0.93 confidence
when right vs 0.87 when wrong; GLM 0.79 vs 0.66. Real signal — nowhere near
enough to build an uncalibrated "only pause when confident" policy on, which
is exactly what several shipped products do.

**Even correct detection decays on the way to action.** GLM frequently
spotted the right failure, then under-escalated: spaghetti correctly
detected, pause correctly recommended — but severity filed as `recoverable`
rather than `print_kill`. Whether that matters depends entirely on what the
machine does with the severity field. Which is why the schema separates
type, severity, and action rather than fusing them into one verdict.

## Why this pattern generalizes

3D printing is the instance, not the point. The pattern is every physical
process a vision model is being asked to supervise — CNC, laser cutting,
laboratory automation, assembly lines, agricultural robots. In all of them:
the cost matrix is asymmetric; single-number leaderboards actively mislead;
deterministic grading is the only scoring that survives scrutiny; and frozen
evidence is what makes external critique possible. (Our best schema
improvement came from a builder in an adjacent project telling us four
things our output format couldn't represent.)

## What happens next

The pilot is deliberately small: 61 tasks, one physical spaghetti event in
the U1 subset, zero stringing examples, one audit pass on the labels. Scaling
means newly collected multi-event data with hardware-controlled ground truth,
a private holdout split, and packaging in the Harbor container format — we're
applying to the Kaggle Benchmark Fund to build it.

Everything is open — harness, tasks, frozen evidence, failure-mode analysis.
The most valuable thing you can do with it is try to break it.

[LINK: GitHub repo]

Because the one thing worse than a smoke detector that fails is never having
tested it at all.

---

## Visual production plan

| # | Asset | Method | Status |
| --- | --- | --- | --- |
| Hero | split-panel allegory illustration: `results/article_hero_smoke_detector.jpg` | DONE via Manus 2026-12-25 | done |
| Chart 1 | operating-point scatter: `results/operating_point_chart.png` | DONE 2026-12-25 | done |
| Chart 2 | confidence right-vs-wrong or severity-escalation chart | matplotlib locally | pending |
| Optional | scorecard image already exists (`results/shareable_scorecard.jpg`) | done | done |

## Publishing notes (internal, delete before posting)

- front-matter:
  ```
  ---
  title: ...
  published: true
  tags: ai, machinelearning, benchmarks, 3dprinting
  cover_image: <url>
  ---
  ```
- keep vote/contest content out entirely — credibility piece
- update the frontier paragraph with real numbers once graded; do not publish
  before the frontier panel results are in — they are the strongest evidence
  in the piece
