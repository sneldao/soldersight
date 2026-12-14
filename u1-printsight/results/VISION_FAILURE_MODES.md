# Vision failure modes — 61-task pilot seed

Date: 2026-12-14
Seed: `u1-printsight-seed-v0.2-audited`
Arms: low image detail, temperature 0, Nebius Token Factory

This file summarizes the important errors behind `seed_report.md`. It is evidence for error analysis, not a production-model ranking. Labels remain agent-assisted pilot labels.

## Headline operating tradeoff

| model | exact | false alarm | missed defect | missed print-kill intervention | mean latency | estimated cost |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| `nvidia/Nemotron-3.5-Super-VL` | 0.836 | 1/34 | 5/27 | 5/23 | 4.839 s | $0.109970 |
| `zai-org/GLM-5.3-Flash` | 0.754 | 6/34 | 1/27 | 0/23 | 13.697 s | $0.059050 |

`missed print-kill intervention` means the print-kill-labelled task was either called clean or was not assigned `pause_recommended`; it does not require the exact defect type or severity to be correct.

## Nemotron failure modes

Nemotron was the more conservative arm.

1. **Underextrusion was not named in any of the four cases.**
   - `seed-skz-0396a2d3` and `seed-skz-8f1de94a` were called cosmetic stringing.
   - `seed-skz-91f3f218` and `seed-skz-9db167cc` were called clean because the lattice/priming geometry looked intentional.
   - This is the most important type-specific failure in the pilot.
2. **Straight or coherent-looking failed extrusion was mistaken for priming.**
   - `seed-skz-0532b84b` was called clean despite a visible tangled green clump near the nozzle because the straight line dominated the interpretation.
   - `seed-skz-071ad2e6` was detected as abnormal but named `blobbing/recoverable/inspect` rather than print-kill spaghetti.
   - `seed-skz-53b432d1` and `seed-skz-4db2c5bf` were called clean in the contaminated frame-pair setting.
3. **Severity boundaries remain difficult.**
   - `seed-u1-ce783d8a` was called cosmetic stringing even though the audited label is print-kill spaghetti. The object is upright, but the frame contains extensive loose green loops/webbing and missing deposition.
4. **Sparse healthy geometry can trigger stringing.**
   - The one clean false alarm was `seed-skz-0ddd2bd2`, a hard negative with thin vertical/sparse geometry and priming patterns.

## GLM failure modes

GLM was the more sensitive and cheaper arm, but it was slower and noisier.

1. **It rarely missed abnormal print states, but often under-escalated severity.**
   - `seed-skz-0532b84b`, `seed-skz-071ad2e6`, `seed-skz-cf0796a4`, and `seed-skz-828b8271` were correctly called spaghetti and given `pause_recommended`, but severity was `recoverable` rather than `print_kill`.
   - This is why action accuracy is high while exact accuracy is lower.
2. **Failure type was sometimes shifted to blobbing or detachment.**
   - `seed-skz-f2a8766a` and `seed-skz-4db2c5bf` were called blobbing rather than spaghetti.
   - This still often led to a pause, but exact defect diagnosis was wrong.
3. **Hard negatives produced meaningful false alarms.**
   - Six clean rows were flagged: sparse wall/line geometry, attached priming lines, overexposed U1 parts, bed debris/scratches, and zigzag/priming patterns.
   - The most concerning false alarm was `seed-skz-edd8dba9`, called `detachment/print_kill/pause_recommended` on a row labelled clean.
   - These rows were spotchecked after the run and retained as hard negatives; they are exactly the kind of normal geometry a production monitor must not overcall.
4. **Underextrusion was better than Nemotron but still unreliable.**
   - Type accuracy was 2/4. `seed-skz-0396a2d3` was called stringing and `seed-skz-8f1de94a` was missed entirely.
   - `seed-skz-9db167cc` was correctly named underextrusion but assigned `pause_recommended` instead of the labelled `inspect` action.

## Interpretation limits

- The seed has 34 clean negatives, 23 spaghetti positives, and only 4 underextrusion positives; it has zero scored cosmetic-stringing examples.
- The U1 slice is mostly clean negatives, and all four U1 positives are one physical event.
- Frame-pair references are contaminated failure-progression references, not clean templates.
- Low-detail inference can erase the visual evidence needed for underextrusion and subtle stringing.
- These results justify further benchmark work; they do not prove that either model is safe for unattended printer control.
