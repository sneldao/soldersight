# Harbor-format proof of concept — u1-printsight on Kaggle Benchmarks

Status: **verified working proof of concept** (2026-12-25)
Purpose: evidence for the Kaggle Benchmark Fund application that PrintSight
tasks package cleanly into the Harbor container format Kaggle Benchmarks
standardizes on.

## What this is

Five representative tasks from the frozen pilot seed, ported to the canonical
Harbor layout by [`../make_harbor_tasks.py`](../make_harbor_tasks.py):

| task | ground truth | modality | why selected |
| --- | --- | --- | --- |
| `seed-skz-0ddd2bd2` | none/none/continue | frame | the hard negative — sparse intentional geometry |
| `seed-skz-0532b84b` | spaghetti/print_kill/pause_recommended | frame | the print-kill mid-tier Nemotron famously called clean |
| `seed-u1-ce783d8a` | spaghetti/print_kill/pause_recommended | frame | U1 severity-boundary case |
| `seed-skz-0396a2d3` | underextrusion/recoverable/inspect | frame | the defect type both pilot mid-tier models fumbled |
| `seed-skz-cf0796a4` | spaghetti/print_kill/pause_recommended | frame_pair | demonstrates multi-image packaging |

## Verification results (Modal remote execution, 2026-12-25)

| check | expected | observed | runtime |
| --- | --- | --- | --- |
| harbor lint, all 5 tasks | clean | clean | — |
| oracle agent, all 5 tasks | reward 1.0 | **1.0 / 1.0 / 1.0 / 1.0 / 1.0** | ~35 s each |
| nop agent, seed-skz-0532b84b | reward 0.0 | **0.0** | ~35 s |

The integrity model holds: the oracle writing ground truth passes, the
no-op agent fails, and the deterministic verifier cannot be satisfied by
doing nothing. Trial logs regenerate with the commands below; `jobs/` is
gitignored as a regenerable artifact.

## Architecture mapping

```
tasks/<task_id>/
  task.toml          manifest; verifier runs in a separate container
  instruction.md     agent-facing prompt — vocabulary + policy, no labels
  environment/
    Dockerfile       python:3.12-slim, copies frames to /app/images/
    images/          the frame(s) the agent must inspect
  tests/
    Dockerfile       verifier image (pytest + ctrf)
    test.sh          reward writer
    test_outputs.py  exact-match grader with embedded ground truth
    ground_truth.json
  solution/
    solve.sh         oracle: writes ground-truth output
```

Key Harbor mechanics this port relies on (learned the hard way):

- **`/logs` is the shared mount** between agent and verifier containers.
  Agents publish outputs to `/logs/artifacts/`; the verifier reads them from
  the same path in its own container. Writing to `/app/output.json` does NOT
  reach a separate-mode verifier.
- Tests are copied into the environment only *after* the agent phase ends,
  so embedded ground truth never reaches the agent even in shared mode.
- Verifier scoring is exact-match on defect_type + severity + action,
  mirroring the parent benchmark's `exact_accuracy` metric. Fractional or
  decomposed rewards are trivially extensible inside `test_outputs.py`.

## Open design questions for the Kaggle/GDM co-design phase

1. **Agentic vision access**: terminal agents like mini-swe-agent are
   text-only; the task requires the agent to actually *see* images. Whether
   the platform's agents read image files multimodally (claude-code-class
   agents can) or the harness needs a vision-native thin agent is the main
   open integration question — arguably the central co-design topic.
2. **Grouping**: PrintSight's group-progression structure (multiple frames
   of one event) currently maps to independent tasks; whether Harbor wants
   per-group task packaging or metadata-level grouping is TBD.
3. **Reward shape**: binary exact-match is faithful but coarse; the parent
   benchmark's operating-point metrics (false-alarm vs missed-print-kill
   decomposition) belong in aggregated leaderboard analytics rather than
   per-task reward.

## Reproduce

```bash
uv pip install --python .venv/bin/python harbor modal dockerfile-parse
.venv/bin/python make_harbor_tasks.py
.venv/bin/harbor lint harbor/tasks/seed-skz-0532b84b
.venv/bin/harbor run --path harbor/tasks/seed-skz-0532b84b --agent oracle -e modal   # expect 1.0
.venv/bin/harbor run --path harbor/tasks/seed-skz-0532b84b --agent nop -e modal      # expect 0.0
```

Modal credentials come from `~/.modal.toml`; everything runs remotely, no
local Docker required.
