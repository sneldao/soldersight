# Kaggle Benchmark Fund — strategy and application plan

Status: **submitted by the applicant; no funding decision recorded.** The [text backup](outreach/kaggle_form_values_backup.json) is not a receipt. The [public Kaggle notebook](https://www.kaggle.com/code/papajams/when-92-accuracy-isn-t-enough-3d-printer-ai) followed submission and contains only aggregate pilot results.
First captured: 2026-12-25

## The opportunity

On 2026-12-08 Kaggle + Google DeepMind launched the **$5M Kaggle Benchmark
Fund** ($5M across 2026–2027, rolling applications, decisions starting in the
new year). Open to individuals, nonprofits, and for-profit companies.

Sources:

- Launch post: <https://www.kaggle.com/blog/5m-kaggle-benchmark-fund/>
- Request for Benchmarks (priority areas): <https://www.kaggle.com/blog/rfb-a-request-for-benchmarks/>
- Platform/build page: <https://www.kaggle.com/benchmarks/build>
- Partnership application form: <https://services.google.com/fb/forms/kagglebenchmarkpartnership/>
- Sponsorship application form (academic/nonprofit only): <https://services.google.com/fb/forms/kagglebenchmarksponsorship/>
- Harbor starter template: <https://github.com/Kaggle/kaggle-benchmark-starter-template>

What accepted teams get:

- direct funding (typical partnerships **$20k–$100k** depending on task count,
  exclusivity scope, per-task pricing guardrails)
- free model inference and compute; sandboxed containerized runs with network
  isolation, logged proxy calls, out-of-the-box metrics, trajectory analysis
- **automatic leaderboard maintenance as new frontier models release**
- co-design with Google DeepMind researchers / forward-deployed engineers
- distribution to the AI community

## Why PrintSight fits

The RFB names five priority areas. Area 4 is nearly a description of this project:

> **Physical Engineering (Spatial & Hardware):** "Software engineering has
> dozens of benchmarks, but spatial reasoning, circuit design, hardware
> kernels, and physical simulation have almost none."
>
> - Physical & industrial simulation: mechanical … tasks verified by
>   deterministic physics solvers or optimization bounds
> - PCB layout & automated engineering signoff … verified by automated design
>   rule checks

PrintSight is physical-manufacturing visual verification with a fully
deterministic grader — the exact intersection of "almost no benchmarks exist"
and "deterministic verification". Area 5 (behavioral reliability) also matches
the false-alarm/missed-intervention operating-point framing. The SolderSight
PCB-eval heritage makes the portfolio story coherent rather than one-off.

## Partnership proposal at submission

- Independent applicant (Other), https://persidian.com. Track record: Kaggle paper and competition, Hugging Face evaluation, SolderSight and PrintSight. See the text backup for links.
- Stage 3 testing; multimodal and uncertainty calibration. The [pilot report](results/seed_frontier_report.md) covers six models. Gemini had no clean false alarms or missed required pauses but chose the wrong action on three of four recoverable cases.
- Proposed: 500+ tasks from at least 50 independent runs on at least three machines. Keep runs intact across roughly 30% public / 70% newly collected private tasks. Two independent operators label; a third resolves disagreements. Score sequential continue/pause/cancel choices and intervention timing. The pilot instead uses continue/inspect/pause recommended.
- Requested $55,000 over less than six months: $25k collection, $12k adjudication, $13k engineering, $5k evaluation and contingency. These are proposed milestones, not completed work.
- Mixed ownership, prior exposure yes, no PII/PHI planned. Funding encumbrance answer: no; distinguish the posted-content license below. Open to discussing private holdout exclusivity. No holdout exists yet.

## The contamination/holdout issue — the central design constraint

The form explicitly distinguishes the **private holdout split** from public
tasks, and asks whether any of it has been published. Our current seed is
fully public — and the upstream frames were already public on HuggingFace
before we ever touched them (pinned revision `4e51f016` of
`Alex-Ultra/3d-cli-print-monitoring-frames`). That cannot be undone and does
not need to be hidden: the honest framing is a feature, not a bug:

- **Public split** = 61 pilot tasks, frozen v0.2 evidence, internal label review only. The additive v0.3 schema incorporates SirStormz's integration feedback.
- **Private holdout** = must be **newly collected, never-published data**.
  This is precisely what funding pays for: print-farm partnerships, U1-owner
  data collection network, controlled failure induction on owned hardware
  (hardware-in-the-loop ground truth per `HARDWARE_ACCEPTANCE_TARGETS.md`).
- This mirrors how the best benchmarks operate — cf. Terminal-Bench's public
  canary-GUID model and the fund's explicit interest in contamination defense.

**Implication for Hugging Face publication:** publishing a mirror of the
current seed on HF adds essentially zero new exposure (upstream is already
public there), but Kaggle explicitly prefers leaderboard exclusivity. Since
the upstream data is already on HF, republication has low marginal value
anyway — no additional mirror is planned; the GitHub repo already serves as the public artifact.

## Harbor format — the technical packaging standard

Harbor is the open-source containerized evaluation framework (from the
Terminal-Bench / Laude Institute lineage) that Kaggle Benchmarks standardizes
on. Per the starter template (`Kaggle/kaggle-benchmark-starter-template`):

```
tasks/<task-name>/
  task.toml          # task manifest
  instruction.md     # what the agent should do
  environment/       # Docker workspace it runs in
  tests/             # verifier — decides pass/fail / reward
  solution/          # optional oracle reference answer
```

Integrity model: the **oracle** agent must score 1.0 and the **nop** agent
must score 0.0 "before it ever hits a frontier model". Runs are sandboxed
Docker with network isolation; inference goes through the Kaggle model proxy
(`MODEL_PROXY_URL`); results land in `jobs/` with CTRF verifier output.
Datasets are uploaded as private Kaggle datasets; Kaggle fans out sandboxes
(models × tasks) and maintains the leaderboard.

## What has been verified

- [Harbor on Modal](harbor/README.md): five tasks linted, five oracle passes (1.0); the no-op scored 0.0 on the one task tested. The verifier reads `/logs/artifacts/output.json`, checks required fields and matches type, severity and action. Agent vision access remains an integration question.
- [Six-model pilot](results/seed_frontier_report.md) and [detail comparison](results/seed_detail_ablation_report.md): the high-detail arm is separate. Identical input token counts for Claude and Gemini limit interpretation. Do not use unmatched latency as a deployment comparison.
- SirStormz's schema critique informed v0.3. It was not an independent label audit. The next evidence needed is external review, followed by run-separated collection and adjudication; neither more public frames nor a mirror substitutes for the private holdout.

## Snapmaker Innovation Fund IP terms — due diligence (2026-12-25)

Verified against the official fund page before answering the Kaggle form's
encumbrance question "No". The Snapmaker U1 Innovation Fund explicitly states:

- "Keep your IP — open or closed source welcome" (participation benefits)
- FAQ "Do I keep my IP?" — "Absolutely. We're here to support your work, not
  take it. Any deeper collaboration would be negotiated with you individually."

The [Terms of Use](https://www.snapmaker.com/terms-of-use) distinguish
ownership (7.4) from a broad, irrevocable, nonexclusive, sublicensable license
for posted content (7.8). The published fund page does not expressly grant
exclusivity or model-training rights. This is not a guarantee about unlisted
terms. Disclose the license and keep the planned holdout out of the submission
to Snapmaker.
Contest timeline notes: results announced Jan 14 2027, one-week review
window, final list Jan 21.
