# Reference-frame ablation plan

The schema supports `frame_pair` tasks, but the current pilot does **not** yet
prove that reference frames improve decisions. Only five frame-pair seed tasks
exist, and their references are earlier failure-progression frames rather than
guaranteed clean templates. Until the controlled ablation below is run,
reference-frame use is a supported evaluation dimension, not a demonstrated
benefit.

## Controlled experiment design

For each hosted model:

1. score the frame-pair subset with the existing reference-conditioned frozen
   ledger;
2. score the same five tasks with `reference_image` stripped and modality
   forced to `frame`;
3. compare exact correctness, defect recall, print-kill action recall,
   confidence, cost, and latency task-by-task;
4. publish negative as well as positive results.

Prepare the subset without paid API usage:

```bash
python3 u1-printsight/make_reference_ablation_tasks.py \
  --tasks u1-printsight/tasks/seed/tasks.jsonl \
  --out /tmp/u1-frame-pair-tasks.jsonl
```

The paid stripped-reference arms are intentionally **not** run automatically.
They upload images and may cost money. After explicit owner approval, the
commands are:

```bash
python3 u1-printsight/run_vision.py \
  --tasks /tmp/u1-frame-pair-tasks.jsonl \
  --model nvidia/Nemotron-3.5-Super-VL \
  --reference-mode strip \
  --image-detail low --temperature 0 \
  --base-url https://api.tokenfactory.nebius.com/v1 \
  --out u1-printsight/results/reference_ablation_nemotron_stripped_predictions.jsonl \
  --i-understand-paid-api

python3 u1-printsight/run_vision.py \
  --tasks /tmp/u1-frame-pair-tasks.jsonl \
  --model zai-org/GLM-5.3-Flash \
  --reference-mode strip \
  --image-detail low --temperature 0 \
  --base-url https://api.tokenfactory.nebius.com/v1 \
  --out u1-printsight/results/reference_ablation_glm_stripped_predictions.jsonl \
  --i-understand-paid-api
```

Then compare them with the existing frozen reference-conditioned ledgers:

```bash
python3 u1-printsight/analyze_reference_ablation.py \
  --tasks u1-printsight/tasks/seed/tasks.jsonl \
  --reference-predictions u1-printsight/results/seed_nemotron-nebius_predictions.jsonl \
  --stripped-predictions u1-printsight/results/reference_ablation_nemotron_stripped_predictions.jsonl \
  --out u1-printsight/results/reference_ablation

python3 u1-printsight/analyze_reference_ablation.py \
  --tasks u1-printsight/tasks/seed/tasks.jsonl \
  --reference-predictions u1-printsight/results/seed_glm-flash-nebius_predictions.jsonl \
  --stripped-predictions u1-printsight/results/reference_ablation_glm_stripped_predictions.jsonl \
  --out u1-printsight/results/reference_ablation
```

The seed has only five frame-pair tasks, so even a successful experiment is a
plumbing/screening result. A persuasive reference-frame claim requires
owner-controlled clean references across normal U1 print progression.
