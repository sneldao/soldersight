# Adjacent-builder integration review plan

PrintSight's ecosystem claim becomes much stronger when one monitoring or
printer-evidence project actually inspects the contract — even if the response
is criticism rather than an adapter. This repository now includes a small
input-only review packet designed to make that ask cheap.

## Generate the packet

```bash
python3 u1-printsight/make_integration_review_packet.py \
  --tasks u1-printsight/tasks/seed/tasks.jsonl \
  --out u1-printsight/results/integration_review_packet
```

It creates:

- `input_only_tasks.jsonl` — ten diverse rows with `ground_truth` and upstream/benchmark label metadata removed;
- `images/` — the referenced current/reference images, renamed only by upstream image ID and sufficient for a standalone review ZIP;
- `ADAPTER_TEMPLATE.py` — executable conservative adapter skeleton;
- `INTEGRATION_FEEDBACK_TEMPLATE.md` — short written-feedback path when a real
  adapter is too much work;
- `ATTRIBUTION.md` — required image-license/attribution notice for redistribution;
- `maintainer_answer_key.jsonl` — maintainer-only answer key for interpreting
  returned predictions. Do not share it before the builder exports outputs.

The generator also writes `u1_integration_review_packet.zip` in the packet
directory. The ZIP includes input rows, adapter/feedback templates,
attribution, manifest, and images while excluding the maintainer answer key
and any returned `predictions.jsonl`. It is recreated from scratch on each
generation so stale files cannot accumulate.

## Review ask hierarchy

Ask for the smallest useful commitment first:

1. **Written critique (15–20 min):** fill the feedback template.
2. **Manual mapping (30–45 min):** say how the project's states map to the
   controlled vocabulary.
3. **Ten-row export (about an hour):** run the adapter on input-only rows and
   return `predictions.jsonl`.
4. **Full 61-row export:** only after the small mechanics are agreed.

Negative feedback is publishable evidence if it identifies a real contract
problem. Positive adapter output is stronger, but not required for the first
round.

## Target projects and angle

- **U1 Guardian:** incident capture could become benchmark inputs; ask whether
  frame/clip bundles expose enough context for decision scoring.
- **U1 Doctor:** telemetry/error timelines could test telemetry-conditioned
  schema extensions; ask which fields are reliably available.
- **U1 PrintGuard:** direct monitoring adapter candidate; ask whether its
  detector states map to defect/severity/action.
- **hanye print-farm console:** deployment target; ask what a farm operator
  needs from false-alarm versus missed-intervention reports.
- **U1 RescueDeck:** downstream decision layer; ask whether benchmark action
  labels align with restart/rescue decision inputs.

## Current status

The review packet exists. No adjacent-builder response has yet been received,
so ecosystem integration remains a documented contract rather than externally
validated adoption.
