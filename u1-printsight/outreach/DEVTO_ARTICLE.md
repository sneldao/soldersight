# dev.to article draft

Status: draft for owner review — not yet published
Target: dev.to (also adaptable to Medium/Hashnode)
Suggested tags: `ai`, `machinelearning`, `benchmarks`, `3dprinting`
Cover image: `results/cover.jpg`
Canonical link when published: point at the GitHub repo

---

TITLE OPTIONS (pick one):

1. Your 3D printer's AI babysitter is wrong more often than you think — so we measured it
2. No LLM grading itself: building a deterministic benchmark for print-failure detection
3. One model missed 5 of 23 print-kill moments. The other false-alarmed on clean prints. Which one watches your printer?

(recommendation: #3 — specific numbers outperform abstractions)

---

BODY:

Every few weeks, another project appears that lets a vision-language model
watch your 3D printer and pause it when things go wrong. The pitch writes
itself: unattended printing, fire risk avoided, filament saved.

Almost nobody asks the uncomfortable question first: **how often is the model
wrong, and in which direction?**

The two failure directions are not symmetric:

- a **false alarm** pauses a healthy print at 3am. You lose machine time,
  and after the tenth false alarm you disable the feature entirely;
- a **missed print-kill** means the spaghetti catastrophe the whole system
  existed to catch gets a pass. You lose the print — or worse.

We built **U1 PrintSight Eval**, an open deterministic benchmark, to measure
exactly that tradeoff before trusting any model with an unattended printer.
This post is what we learned building it — about eval design, about what
public 3D-printing data is really like, and about two vision models whose
error profiles turned out to be mirror images of each other.

[IMAGE: results/shareable_scorecard.jpg — the one-page scorecard]

## The setup: 61 tasks, real frames, no LLM judging itself

The benchmark is 61 frame tasks across 42 source groups: chamber-camera
frames from a Snapmaker U1 plus licensed defect-diversity frames from a
public print-monitoring dataset. Each task asks the model for structured
output — defect type, severity, recommended action, confidence, evidence —
and a deterministic grader scores it against frozen labels.

Three design rules did most of the work:

**1. Nothing fuzzy is allowed into scoring.** No LLM-as-judge, no embedding
similarity, no vibes. The grader is exact-match logic over a versioned
schema. If a model outputs `spaghetti` where the label says `stringing`,
that is a wrong answer with a measurable consequence — not a debate.

**2. Evidence is frozen and reproducible.** Predictions, run provenance,
cost accounting, and even the failure-mode analysis are committed ledgers.
Anyone can re-run the grader and get bit-identical reports. When we later
improved the output schema based on external critique, the frozen v0.2
metrics stayed untouched — the schema revision was purely additive.

**3. Report the operating point, not a leaderboard number.** Collapsing
false alarms and missed print-kills into one accuracy figure hides the only
thing that matters for deployment. We report them separately, plus
group-macro variants so multi-frame failure events don't dominate.

## The result: two models, mirror-image failure profiles

| model | exact acc | false alarms (clean frames) | missed print-kill | mean latency | cost per 61 tasks |
| --- | ---: | ---: | ---: | ---: | ---: |
| Nemotron-3.5-Super-VL | 0.836 | **1/34** | **5/23** | 4.8 s | $0.11 |
| GLM-5.3-Flash | 0.754 | **6/34** | **0/23** | 13.7 s | $0.06 |

Read that table the way a print-farm operator would:

- **Nemotron** is the careful conservative — almost never cries wolf, but
  it let more than one in five print-kill moments go by. It looked at frames
  with tangled filament clumps and called them clean because the straight
  extrusion lines "looked like priming."
- **GLM** is the nervous alarmist — caught every single print-kill event,
  but false-alarmed on 18% of healthy frames, mostly by calling intentional
  sparse geometry "stringing" or "detachment."

Neither is deployable as-is, and *which one is closer* depends entirely on
your cost function. A farm running fifty machines might tolerate false
alarms and cannot tolerate misses; a hobbyist with one printer will rip the
feature out after the third unnecessary 3am pause. A single accuracy number
(0.836 vs 0.754) would tell you Nemotron is "better." It isn't — it's
*differently wrong*.

## What building this taught us about real-world eval data

**Public labels are wrong more often than you'd hope.** Part of building
the seed was auditing source labels frame by frame: source labels can be
wrong, uncertain, or misaligned with what the specific frame actually shows.
Any benchmark built by scraping public data without per-frame adjudication
inherits those errors invisibly.

**Reference frames are contaminated.** We added frame-pair tasks where the
model gets an earlier frame from the same print as reference. Sounds clean
— except the earlier frames come from failure *progressions*, and several
already contain loose or disordered material. "Compare to a clean reference"
is a fantasy; in production you compare to whatever the camera saw an hour
ago, which may already be failing.

**Hard negatives are where the eval lives.** Sparse, thin, intentional
geometry is the single most important task category: it's what separates a
useful monitor from a noise machine. Nemotron's one clean false alarm and
most of GLM's six came from exactly this geometry.

**Confidence is signal, not a threshold.** Nemotron's mean confidence was
0.93 when correct vs 0.87 when wrong; GLM 0.79 vs 0.66. Real signal — but
nowhere near enough to drive an uncalibrated abstention policy. Anyone
shipping "the model only pauses when confident" without measuring this is
guessing.

**Severity boundaries are genuinely hard.** GLM frequently detected the
right failure but under-escalated it: spaghetti correctly detected, correctly
given pause_recommended — but graded `recoverable` instead of `print_kill`.
High action accuracy, lower exact accuracy. Whether that matters depends on
what the downstream system does with severity — which is exactly why the
schema separates defect type, severity, and action instead of fusing them.

## Why this eval design generalizes

The specific domain is 3D printing, but the pattern is anywhere a vision
model supervises a physical process: CNC, laser cutting, lab automation,
agriculture, assembly lines. In all of them:

- the cost matrix is asymmetric and the benchmark must expose it;
- single-number leaderboards actively mislead deployment decisions;
- deterministic grading is the only way to keep eval honest at scale;
- frozen, reproducible evidence is what makes outside critique possible —
  our most useful improvement came from a builder in an adjacent project
  who read the schema and told us four things it couldn't represent.

## What's next

The pilot is deliberately small — 61 tasks, one spaghetti event on the U1
subset, zero stringing examples, pilot labels with a single audit pass.
Scaling means newly collected multi-event data with hardware-controlled
ground truth and a private holdout split, packaged in the Harbor container
format for the Kaggle Benchmarks platform. We're applying to the Kaggle
Benchmark Fund to build exactly that.

Everything is open: harness, tasks, frozen evidence, failure-mode analysis.
The most valuable thing you can do with it is poke holes in it.

[LINK: GitHub repo]

---

## Publishing notes (internal, delete before posting)

- dev.to editor is markdown-native; images must be uploaded through their
  editor or hotlinked from GitHub raw URLs (use the sneldao/soldersight
  raw URLs once pushed — check the images render)
- the front-matter format for dev.to:
  ```
  ---
  title: ...
  published: true
  tags: ai, machinelearning, benchmarks, 3dprinting
  cover_image: <url>
  ---
  ```
- keep the vote/contest OUT of this article entirely — it is a technical
  piece; its job is credibility and inbound interest, not ballots
- if a comments section discussion starts, fast substantive replies matter
  more than the article itself
