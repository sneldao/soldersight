# SolderSight — PCB Defect Triage and Evaluation

## The eval: can frontier vision models inspect PCBs?

[`eval/`](eval/) is a self-contained, deterministically graded benchmark of PCB
defect triage on the expert-labelled [DeepPCB](https://github.com/tangsanli5201/DeepPCB)
dataset: **1,127 tasks in three suites (whole board, defect crop, and a 92-board balanced
"wide" suite with five prompt variants), 7 frontier models × 3 trials on the core suites
and 4 on the wide suite.** The answer is `defect_type` + `severity` + `disposition`
(`pass` / `rework` / `scrap`) + `confidence`, checked against expert labels by code. No
LLM judge, and reference answers prove every task solvable (`eval/selftest.py`).

| | whole board (60 tasks) | defect crop (147 tasks) |
|---|---|---|
| Disposition accuracy, 7 models | **0.26 – 0.44** | 0.40 – 0.72 |
| Constant "pass" answer | 0.50 | 0.48 |
| False-alarm rate on clean inputs | 0.21 – 0.89 | 0.32 – 0.995 |

- No model is credibly above the constant-answer floor on whole boards, and four of seven
  are credibly below it (30 boards, so intervals are wide). They rarely say "no defect" on
  a bad board, but they over-flag clean ones (Youden J, which ignores the tendency to flag,
  is 0.11 – 0.70) and name a benign defect (`pinhole`, `spur`) where a fatal one (`short`,
  `open`) sits, turning a `scrap` into a `rework`.
- We tested whether that is the prompt or the sample: on 92 fresh boards from 8 DeepPCB
  groups, stating the worst-defect rule changes nothing, a base-rate hint trades false
  alarms for misses, and giving the model the golden reference image lifts three of four
  models to J 0.90 – 0.92. The main failure is detecting absence without a reference;
  severity under-calling remains even with one.
- Magnified crops help (board verdicts aggregated from crops reach 0.60 – 0.97) but do not fix
  the false alarms.
- Stated confidence is informative within most models (per-model AUC 0.70 – 0.84, one at
  chance) but not comparable across them: Gemini states ≥ 0.90 on 617 of 621 trials at 57%
  accuracy.

Start with [`eval/README.md`](eval/README.md) (task design, grader, results, repro) and
[`eval/SUBMISSION.md`](eval/SUBMISSION.md). To reproduce the numbers from the committed
predictions, with no API key:

```bash
pip install -r eval/requirements.txt
python eval/selftest.py                                   # grader accepts references, rejects a null model
python eval/grader.py --predictions eval/results/predictions_*.jsonl --report /tmp/report.md
python eval/calibration.py                                # per-model confidence AUC + baselines
```

## The SolderSight app

A visual quality-inspection agent for PCB manufacturing. **Recurring task:** a PCB
photo → defect type + severity + disposition (pass / rework / scrap). **Corrections
change the model's behaviour:** an inspector overrides a verdict ("that bright gap is a
broken trace, not clean copper") → the rule joins the instructions SolderSight sends,
which is what Mubit forms a *task* from — so the corrected line becomes its own task,
measurable against the original one. **Showcase:** the same crops down two tasks, side
by side, with cost, latency and accuracy per call.

Mubit records every call (`mreq_…` ids are printed per crop), and the two tasks are
separable in the console by their instructions. There is no hidden fine-tune in this
story: what an inspector teaches is visible as a prompt, and provable as a number.

## What the Demo Shows (1:46)

**Video:** public copy on YouTube: https://youtu.be/mDsO856kxaU (1920×1080 · 30fps · H.264/AAC · 1:46).
Video production sources and renders are maintained outside git; final videos are hosted externally
rather than committed to this repository.

Every shot is the real app (Triage + Foundry tabs) on real DeepPCB boards — no mock-ups. When
the live APIs were overloaded we used the same recorded paths the app ships with
(`data/deeppcb/runs.jsonl`, `data/foundry/golden.json`), so the demo never depends on a live
call landing. One story runs through it: a defective board is **caught, blocked, healed,
shipped**.

| Time | Beat | What you see |
| --- | --- | --- |
| 0:00–0:13 | **Cold open: the catch** | Board `00041003` (from the DeepPCB set). The model's own crop note says *"visible short circuit"*, but its verdict is *ship as-is*. Banyan Sapling compares the two (no answer key) and returns **VIOLATION 0.84 → BLOCK**. |
| 0:13–0:29 | **1 · Triage** | You pick a board, drag the template↔test slider, and run triage. SolderSight diffs against the known-good template, crops the cells that changed, and sends each crop through **Mubit**. Punch-in on a region card's `mreq_…` id and its $ cost, then the Mubit calls / latency / tokens / cost row. |
| 0:29–0:50 | **Corrections → measured lift** | The baseline passes a broken trace. An inspector corrects it (*"that bright gap is a broken trace, not clean copper"*). That rule turns into a new Mubit task, and the two lanes run side by side on the same crops (`open · scrap · matches the labels`). Punch-in on the recorded comparison: **Board disposition right 0% → 83%** at the same ~$0.0013/crop. |
| 0:50–1:06 | **2 · Policy gate (Banyan Sapling)** | *Verify against policy gate →* returns **✕ BLOCK — Ship blocked**, with policy violation calibrated from the model's own region notes. Then the stat: **14/14** self-contradicting boards stopped. |
| 1:06–1:22 | **3 · Foundry Evolve** | One-line brief *"3-stage RC power filter, 6 pads"*. Mubit returns a netlist, the deterministic A\* + IPC-2221 DRC engine routes copper generation by generation, and the fitness curve climbs. Sapling moves from **PRUNE · BLOCK** to **SURVIVE · SHIP**. |
| 1:22–1:34 | **4 · Foundry Heal** | Board `00041004` (a baseline "pass" with an open, a short and a clearance fault) starts at **0/3 healed, BLOCK**. Foundry cuts the short, stitches the open and widens the gap. Each defect flips red → green to **3/3**, and the post-repair gate reads **SHIP — Cleared to ship**. |
| 1:34–1:46 | **Close** | *Catch it. Teach it. Verify it. Fix it.* Title card and repo link. |

Notes:

- The live policy-gate BLOCK is shot on `00041003`. On today's live baseline, `00041004` triages
  as a clean "pass" and doesn't trip the gate on its own notes. It does in the recorded Foundry
  run that the Heal beat replays.
- The captions are burned in from the voice-over word timestamps. The punch-ins are eased crops
  of the recorded screen (≤1.6×).

## What the corrections bought (measured, not claimed)

`gpt-4o-mini` through Mubit over 6 DeepPCB boards, 28 crops per lane, 3 inspector
corrections, one capture (`python backend/capture_comparison.py`):

| | baseline task | adapted task |
| --- | --- | --- |
| Defect crops with the right type | 0% | 17% |
| Defects missed | 100% | 17% |
| Clean crops falsely flagged | 0% | 100% |
| **Board disposition right** | **0%** | **83%** |
| Cost per crop | $0.001317 | $0.001285 |
| Latency per crop | 1972ms | 2275ms |

Defect crops and clean crops are scored apart, so untouched boards cannot inflate the
accuracy — and the tradeoff is on the table: the corrected line now over-flags clean
copper while catching the defects it used to walk past (the board verdict needs a
confident region, so the noise lands as a caveat rather than a scrapped board).
Corrections and scoring share these boards: this is the loop working, not a held-out
benchmark.

## Why crops, not whole boards

A 640×640 DeepPCB board carries 30–55px defects: at whole-board scale frontier vision
models misjudge both bad and clean boards (see the eval above: 0.26 – 0.44 disposition
accuracy, near or under a constant-answer floor). SolderSight diffs the
board against its known-good template on an 8×8 grid (`backend/inspection.py`), keeps
the cells that changed, and upscales each to a 480px crop — so the model sees copper,
not a thumbnail. Every verdict records the region and the exact crop it was given
(`GET /crop/{board_id}/{index}`).

## Policy gate — Banyan Sapling

The vision model only *proposes* a disposition, and the cheap baseline demonstrably
clears defective boards as "pass". Before a board ships, SolderSight puts that
proposal to **Mubit's Banyan Sapling** as an independent verifier: it checks the
claim *"this board can ship as-is"* against a written **acceptance policy** and the
evidence, and returns `supported` / `violation` / `insufficient_information` /
`inconsistent_context` with calibrated uncertainty → a line decision, **SHIP /
BLOCK / REVIEW**.

By default the evidence is the vision model's **own crop-by-crop notes** — the gate
needs no answer key (this is the trace audit, below). Passing `evidence_types`
switches it to **oracle mode**, checking against the AOI/DeepPCB labels — kept for the
demo's ground-truth contrast. With neither `regions` nor `evidence_types` (and no
recorded run to replay) the gate **fails closed** with a 422 — the labels are the
answer key, and they enter the loop only when the caller names them.

> Board `00041004`: vision said **pass**; the board has an open + short circuit
> (**scrap**). Sapling returned **violation @ 96%** → **ship blocked.** The verifier
> caught the classifier before a dead board left the line.

See it work: `python backend/gate_demo.py` (the catch, on real boards), or click
**"Verify against policy gate →"** in the UI after triaging a board.

**Trace audit (no answer key).** The stronger check uses no ground truth at all:
Sapling audits the *ship* decision against the vision model's **own crop-by-crop
notes** (`POST /verify/trace`). On recorded traces it blocked **14/14** boards whose
own notes contradicted shipping — e.g. `00041003`, where the model wrote *"visible
short circuit"* yet the board was up for shipping: **violation ≈ 0.84 → blocked**, on
the model's own sentence. Run `python backend/trace_demo.py`.
Details: [`docs/sapling-gate.md`](docs/sapling-gate.md).

**Live demo (no install):** [huggingface.co/spaces/Papajams/soldersight-sapling](https://huggingface.co/spaces/Papajams/soldersight-sapling)
— a free static HF Space that calls Banyan Sapling **live from your browser**
(cached real verdicts as instant fallback). See [`docs/huggingface_strategy.md`](docs/huggingface_strategy.md).

> **Verifier status (Nov 21, 2026):** the research-preview endpoint is paused
> (Mubit-owned; the contract is unchanged). Every gate surface — `/verify/*`
> and the glasses payloads — now falls back through a labeled ladder in
> `backend/verifier.py`: an independent LLM verifier (Mubit-routed Groq free
> tier, then evomap) → a deterministic policy check on the evidence. Every
> verdict names its `source`; nothing impersonates Sapling. Measured on the
> 23-board ledger: both rungs convict 12/12 noted defects with 0 false blocks
> (`python -m gate_eval --llm`); on ambiguous evidence the LLM rung catches
> what rules can't see (`--ambiguous`: 9/12 vs 6/12). See
> `docs/sapling-gate.md` § *Service status & fallbacks*.

## SolderSight Foundry — Autonomous PCB Engine (Evolve + Heal)

Where **Triage** catches defective boards and adapts the vision task, **Foundry** (the
**Foundry** tab in the app) closes the hardware loop with two autonomous modes on one
shared substrate:

1. **Mode A — Evolve (Watch a Board Design Itself):**
   - Enter a one-line circuit brief (e.g. *"3-stage RC power filter, 6 pads"*).
   - **Mubit (`gpt-4o-mini`)** synthesizes a schema-validated `Netlist` (`foundry/intel/spec.ts`, with curated fallback in `data/foundry/netlists.json`).
   - The deterministic **A\* router + IPC-2221 DRC engine** (`foundry/core`) mutates pad placements and re-routes copper traces across generations (`0.38 → 0.98` DRC fitness).
   - **Mubit** narrates each physical improvement (`commentary.ts`), while **Banyan Sapling** (`judge.ts`) acts as the calibrated validity/taste gate (`PRUNE → MUTATE → SURVIVE / SHIP` once violation risk drops below 15%).
2. **Mode B — Heal (Autonomous Red → Green Repair on Real Copper):**
   - Loads DeepPCB **Board `00041004`**—the exact board where the baseline vision model falsely claimed `pass` and our Policy Gate blocked shipment.
   - The A\* repair engine autonomously excises the copper bridge at `(7,4)`, stitches the broken clock line at `(13,7)`, and shifts `NET_SDA` at `(5,9)` for IPC clearance.
   - Each defect visibly flips **red → green** (`0 / 3 → 3 / 3 defects healed`, DRC fitness `0.35 → 0.99`), and Banyan Sapling re-verifies the board from **`BLOCK` (97.5% violation)** to **`SHIP` (`supported`, 7.8% violation risk)**.

Defaults to `data/foundry/golden.json` (real recorded Mubit notes + SHA-pinned Banyan
Sapling verdicts) for zero-latency stage playback, with a **Run Live Engine** toggle for
live browser execution. See [`docs/foundry_plan.md`](docs/foundry_plan.md) and
[`data/foundry/demo_script.md`](data/foundry/demo_script.md).

## Docs
- [`eval/README.md`](eval/README.md) — the PCB defect eval: task design, grader, results, reproduction.
- [`docs/README.md`](docs/README.md) — full documentation index.
- [`docs/foundry_plan.md`](docs/foundry_plan.md) — SolderSight Foundry 3-lane architecture (`foundry/core`, `foundry/ui`, `foundry/intel`).
- [`data/foundry/demo_script.md`](data/foundry/demo_script.md) — 2-minute live stage script (4 beats).
- [`docs/sapling-gate.md`](docs/sapling-gate.md) — Banyan Sapling trace audit (no answer key) & policy gate.
- [`u1-printsight/SUBMISSION.md`](u1-printsight/SUBMISSION.md) — consolidated public judge-facing overview of the Snapmaker U1 Hardware Sponsorship submission.
- [`u1-printsight/README.md`](u1-printsight/README.md) — working U1 PrintSight pilot package: schema, deterministic grader/selftest, baselines, licensed seed corpus, monitor-integration quickstart, reproduction.
- [`docs/wallx-robot-cell.md`](docs/wallx-robot-cell.md) — Wall-X physical-handling lane: bounded tasks, trajectory gate, safety envelope, and simulation-first rollout.
- [`docs/huggingface_strategy.md`](docs/huggingface_strategy.md) — deployed static + live CORS Hugging Face Space.
- [`docs/archive/`](docs/archive/) — original build plan and event-era runbooks (historical).

## Setup (app)
1. Copy `.env.example` → `.env` and fill in `MUBIT_API_KEY` (your OpenAI key stays in the
   Mubit console under **Provider keys**; the starter credit works too).
2. Data: nothing to download. `data/deeppcb/` carries a committed 30-pair subset of the
   [DeepPCB](https://github.com/tangsanli5201/DeepPCB) dataset — template/test images plus
   the dataset's own defect boxes — and the ledgers behind the numbers above
   (`runs.jsonl`, `comparison.json`, `corrections.jsonl`).
3. Backend: `cd backend && python -m venv .venv && source .venv/bin/activate && pip install -r requirements.txt && uvicorn main:app --reload`
4. Frontend: `cd frontend && npm install && npm run dev` → http://localhost:5173
5. Tests: `backend/.venv/bin/python -m pytest backend` and `cd frontend && npm test`.
   Both run offline — the model call is faked, so nothing spends credit.

## Endpoints
`GET /boards` · `GET /assets/{file}` · `GET /crop/{board_id}/{index}` ·
`POST /triage` (upload; optional `template` enables the diff, else quadrant crops) ·
`POST /triage/board/{board_id}?lane=` ·
`POST /corrections` · `POST /corrections/{index}/disable` (append-only rule removal) ·
`GET /rules` (what the line has taught, both task prompts, adapted-vs-baseline health) ·
`POST /compare` (same crops, both lanes) · `GET /metrics` · `GET /benchmark` (last capture) ·
`POST /verify/board/{board_id}` (Banyan Sapling policy gate; defaults to the model's own
region notes, `evidence_types` opts into the AOI-label oracle) ·
`POST /verify/trace` (Sapling trace audit vs the model's own notes, no ground truth).

## Pre-commit
Secrets scanning (gitleaks) + linting (ruff for Python) run via the `pre-commit` framework.
Install: `pre-commit install`. Run manually: `pre-commit run --all-files`.

## Status

App: core build + SolderSight Foundry complete. Eval: complete, with committed results and a zip packaged by `eval/package.sh`. Robot-cell direction: **Wall-X bounded handling after inspection** — simulation-first strategy and safety contract in [`docs/wallx-robot-cell.md`](docs/wallx-robot-cell.md); no robot integration yet. Priority external submission: **Snapmaker U1 Innovation Fund, U1 Hardware Sponsorship** — U1 PrintSight Eval pilot infrastructure now exists in [`u1-printsight/`](u1-printsight/README.md) (schema, deterministic grader/selftest, offline baselines, a 61-task licensed real-image pilot seed across 42 source groups, a [six-model Kaggle replay](https://www.kaggle.com/code/papajams/when-92-accuracy-isn-t-enough-3d-printer-ai), group-robustness/confusion analysis, competitive positioning, an upstream coverage audit, and a monitor-integration quickstart); no owner-controlled U1 hardware validation or final-scale benchmark exists yet. Public submission overview: [`u1-printsight/SUBMISSION.md`](u1-printsight/SUBMISSION.md); forum topic: [`U1 PrintSight Eval`](https://forum.snapmaker.com/t/u1-printsight-eval-test-print-failure-ai-before-unattended-printing/44960). Recent event-entry materials: **Worn × MicroLumin M6 glasses** — wearable reference-diff inspection; see [`docs/worn-m6-plan.md`](docs/worn-m6-plan.md).
- **Backend:** concurrent per-region triage with per-crop failure isolation and confidence-weighted board verdict, corrections→instructions adaptation with append-only rule disabling, compare, metrics, benchmark, and Banyan Sapling policy gate + trace audit (`inspection.py`, `sapling.py`); **42 backend tests pass**.
- **Foundry (`frontend/src/foundry/` + `data/foundry/`):**
  - `foundry/core`: deterministic A\* router, IPC-2221 DRC scorer, seeded evolutionary loop (`evolve()`), and autonomous defect repair (`heal()`).
  - `foundry/intel`: Mubit netlist architect (`spec.ts`), live designer commentary (`commentary.ts`), Banyan Sapling validity/taste judge (`judge.ts`), and offline-safe golden replay (`golden.ts`).
  - `foundry/ui`: interactive SVG `BoardCanvas` (animated copper traces, DeepPCB `00041004` photo underlay, pulsing red violations flipping green on repair), `EvolveView`, `HealView`, `Sparkline`, `SaplingGateCard`, and `FoundryView` with 4-beat stage runbook wired into `App.tsx`.
- **Frontend:** case-file paper identity, `Triage` + `Foundry` workspace tabs, board filmstrip, compare slider, defect overlays, region cards, correction form, policy gate; `tsc --noEmit` and `vite build` clean.
- **Demo data:** 30-pair DeepPCB subset (`data/deeppcb/`) + Foundry golden run and curated netlists (`data/foundry/`) committed so a fresh clone runs 100% offline.

## License
Original SolderSight software and documentation are MIT-licensed; see [`LICENSE`](LICENSE). Third-party datasets, images, annotations, and derived data remain under their own per-row/source licenses. In particular, U1 PrintSight seed material is not uniformly MIT: see [`u1-printsight/tasks/seed/ATTRIBUTION.md`](u1-printsight/tasks/seed/ATTRIBUTION.md) for CC-BY/CC-BY-SA attribution and ShareAlike obligations.
