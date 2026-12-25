# Kaggle Benchmark Fund — strategy and application plan

Status: **research complete, application not yet drafted**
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

## Application form — every question, with our position

Captured verbatim from the live partnership form on 2026-12-25. The
partnership track is the right one (sponsorship is academic/nonprofit only).

| Question | Our position |
| --- | --- |
| Name/email/title | owner's details |
| Organization name / website / type | open question — individual builder; options are "For-profit company / startup", "Commercial data / evaluation vendor", "Other". Needs owner decision (trustfallxyz project identity vs personal) |
| Links to past benchmarks/datasets demonstrating evaluation expertise | **strong**: soldersight PCB eval + u1-printsight repos, frozen evidence ledgers, deterministic graders |
| Platform & leaderboard exclusivity? (No—exclusive / open to discussing / yes—elsewhere too) | **"Open to discussing exclusivity"** is the honest answer — see contamination section below |
| Exclusivity scope & commercial terms | TBD in negotiation; note RL-environment/trajectory licensing is separable per the form |
| Does any current/pending funding grant another party exclusivity/IP/model-training rights? | **No** |
| **Has any part of the benchmark (especially tasks planned for the private holdout split) been published on the public web or distributed to any AI model developer?** | **Yes — the entire current 61-task seed is public on GitHub, and the upstream frames are public on HuggingFace (Alex-Ultra dataset). This is the central strategic issue; see below.** |
| Data ownership | **Mixed** — current seed is CC BY / CC BY-SA third-party frames; newly collected holdout data would be owned |
| Proposed benchmark name | TBD — "PrintSight" or broader ("physical print-failure visual verification benchmark") |
| Target model capability | **Multimodal (vision, audio, video, 3D)** — possibly also "Other" for embodied/manufacturing verification |
| Benchmark summary: real-world agentic capability + how frontier models fail | we have real pilot failure data (Nemotron missed 5/23 print-kill interventions; GLM false-alarmed on 6/34 clean frames) — but see gap analysis: needs true frontier VLMs |
| Project maturity | **Stage 3 — Testing**: working prototype, tasks run end-to-end, tested against at least one frontier model. Stage 4 requires multi-frontier validation + public/private splits |
| Task count & splits target | TBD — proposal should target hundreds of tasks with a large private holdout; see scaling plan |
| Are tasks packaged in Harbor container format? | **Not yet containerized** — honest today; the port is a defined piece of work (below) |
| PII/PHI? | **No** |
| Requested budget (USD) | TBD — typical range $20k–$100k; budget should map to data collection + annotation + hardware-controlled ground truth |
| Timeline | **Less than 6 months** is credible given the working harness |
| Acknowledgements | standard |

## The contamination/holdout issue — the central design constraint

The form explicitly distinguishes the **private holdout split** from public
tasks, and asks whether any of it has been published. Our current seed is
fully public — and the upstream frames were already public on HuggingFace
before we ever touched them (pinned revision `4e51f016` of
`Alex-Ultra/3d-cli-print-monitoring-frames`). That cannot be undone and does
not need to be hidden: the honest framing is a feature, not a bug:

- **Public split** = the validated 61-task pilot seed (already public,
  reproducible, audited once, schema v0.3). Its publicness is what allowed
  external critique (SirStormz) and label auditing — evidence of methodology.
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
anyway — **hold HF publication until the application strategy is settled**;
the GitHub repo already serves as the public artifact.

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

PrintSight mapping — natural fit:

- each frame/frame-pair task becomes a Harbor task: `environment/` carries
  the image(s), `instruction.md` requests the schema-v0.3 structured output,
  `tests/` is the deterministic grader (exact-match defect class + action +
  evidence validation), `solution/` is the ground-truth label as oracle
- the VLM-under-test plays the "agent" role through the model proxy — no
  agentic nondeterminism, which makes PrintSight *cleaner* than most Harbor
  benchmarks (single-shot, deterministic scoring)
- open design question: one task per frame vs one task per scenario group
  (grouped progression scoring is part of PrintSight's value — needs a
  multi-image instruction or per-group task packaging)

## Gap analysis — current state vs best-in-class

| Dimension | Today | Best-in-class requires |
| --- | --- | --- |
| Harness | deterministic grader, frozen ledgers, reproducible — genuinely strong | unchanged; this is our moat |
| Models evaluated | Nemotron + GLM (mid-tier VLMs) | **frontier VLMs: GPT-5.x vision, Gemini 3/4, Claude Opus** — the form explicitly asks how frontier models fail. Cheap to run, high value |
| Scale | 61 tasks / 42 groups | hundreds of tasks; multiple failure classes (stringing currently 0 examples); multiple printers/cameras/materials |
| Ground truth | source labels + one audit pass, single physical spaghetti event for U1 positives | hardware-controlled failure induction with independent adjudication; inter-rater agreement stats |
| Packaging | bespoke JSONL harness | Harbor container format with oracle/nop integrity |
| Splits | none (all public) | public/private holdout split design with contamination defense (canary strings, private collection) |
| Validation narrative | SirStormz critique implemented; label audit passive | statistical rigor already strong; add inter-rater + frontier failure analysis |

## Action plan (priority order)

1. ~~Frontier-VLM pilot run~~ — **DONE 2026-12-25** via Neon AI Gateway
   ($2.07 + $2.98 ablation): claude-opus-5-6, claude-sonnet-5-6, gemini-4-neon,
   gpt-6-2-astra, low+high detail arms. Report: `results/seed_frontier_report.md`.
   Headline: frontier compresses but does not close the tradeoff; detection
   nears saturation while exact diagnosis still discriminates.
2. ~~Harbor proof-of-concept port~~ — **DONE 2026-12-25**: 5 tasks in
   `harbor/tasks/`, lint-clean, oracle=1.0/nop=0.0 verified on Modal.
   See `harbor/README.md` for architecture mapping, verification table, and
   open co-design questions (agentic vision access is the central one).
3. **Scaling & budget design** — task-count target, data-collection plan
   (print farms, U1 owners, controlled induction), annotation/adjudication
   pipeline, per-task pricing, budget ask in the $20k–$100k frame.
4. **Draft application answers** into `outreach/KAGGLE_APPLICATION_DRAFT.md`
   for owner review — the form is submitted by the owner personally.
5. **Timing**: decisions begin "in the new year"; submitting early January
   with the frontier-model results and Harbor POC included is the sweet spot.
   The Snapmaker vote window (ends Jan 3) runs in parallel; validation
   evidence landing during it strengthens the application.

## Explicitly decided / constrained

- Do **not** publish a HuggingFace mirror before the application strategy is
  settled (exclusivity preference; zero marginal exposure reduction since
  upstream is already public)
- The application must never overstate maturity: Stage 3 honestly, with the
  frontier-run + Harbor POC closing toward Stage 4
- No sensitive/confidential info in the form (per its own instructions)
- Owner decisions needed: organization identity for the form, budget number,
  whether to mention the Snapmaker contest (probably yes — third-party
  validation in progress is credibility, but framing matters)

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
