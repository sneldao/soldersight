# Public copy refresh — gallery, forum first screen, and metadata

Status: correction request posted on 2026-12-23 at
<https://forum.snapmaker.com/t/u1-printsight-eval-test-print-failure-ai-before-unattended-printing/44960/9>
and updated later that day to embed the frozen pilot scorecard inline and
reflect the first external integration critique/additive v0.3 schema revision.
Zoe or
another organizer still needs to apply the EasyPromos/gallery changes. The
author cannot edit the original submission post because Discourse now rejects
it as too old, so the posted correction request is the public source of truth
unless staff update the first post.

## EasyPromos short brief — 170 words

```text
Before AI pauses your U1, measure when it is wrong.

U1 PrintSight Eval is an open deterministic benchmark for camera-based print-failure decisions. It scores defect type, severity, action, confidence, latency, and cost on 61 licensed real-image tasks across 42 source groups — no LLM judge grading itself.

In the frozen pilot, Nemotron Super VL scored 0.836 exact accuracy with only 1/34 clean-frame false alarms, but missed 5/23 print-kill interventions. GLM-5.3-Flash caught every print-kill intervention, but false-alarmed on 6/34 clean frames. That tradeoff is exactly what U1 owners need to measure before unattended printing.

The repository includes the seed corpus, deterministic grader, five-minute judge smoke test, statistical intervals, interactive evidence explorer, externally critiqued integration contract, blind label-audit packet, and hardware validation protocol. Public data cannot finish validation: nearly all public U1 frames are healthy, and all current U1 positives come from one physical event. Hardware sponsorship would fund owner-controlled clean toolchange/purge negatives and multiple independently documented failure events.

Measurement infrastructure for safer unattended printing — not another monitor or printer-control daemon.
```

## Suggested gallery metadata

- **Title:** U1 PrintSight Eval — measure print-failure AI before it pauses your U1
- **Track/category:** U1 Hardware Sponsorship / Software
- **Primary link:** https://github.com/sneldao/soldersight/tree/main/u1-printsight
- **Video link:** https://www.youtube.com/watch?v=V3Bf7kFQegA
- **Short evidence image:** `results/shareable_scorecard.jpg`

If “Workflow; Open Source” is a visible metadata label rather than a controlled
category, ask whether it can be corrected to “Software; Open Source” or the
official category vocabulary. The important public fact is that this is a
software benchmark/evaluation harness.

## Caption set — maximum four media items

1. **Shareable scorecard:** Frozen 61-task / 42-group pilot evidence. Nemotron
   Super VL was more precise — 0.836 exact accuracy and only 1/34 clean-frame
   false alarms — but missed 5/23 print-kill interventions. GLM-5.3-Flash
   caught every print-kill intervention but false-alarmed on 6/34 clean frames.
   The benchmark exists to make that operating-point tradeoff measurable before
   unattended printing.
2. **45-second film:** Real U1 chamber frames and deterministic benchmark
   evidence. The film shows why “the AI detected something” is not a
   measurement: defect type, severity, action, confidence, cost, and latency
   all need to be scored.
3. **Evidence explorer:** Static no-key explorer for inspecting individual
   false alarms, missed print-kill interventions, confidence, model evidence,
   source groups, licenses, and U1 hard-negative scenario tags.
4. **Validation protocol:** Hardware sponsorship would fund owner-controlled
   capture of normal U1 toolchange/purge/occlusion negatives plus multiple
   independently documented failure events. Current public data cannot provide
   that diversity.

## Revised forum first screen

Use this as the new opening before the longer technical detail:

```markdown
**Before AI pauses your U1, measure when it is wrong.**

In the frozen U1 PrintSight pilot, one vision model false-alarmed only **1/34** clean frames but missed **5/23** print-kill interventions. Another caught every print-kill intervention but false-alarmed on **6/34** clean frames. Which one should pause your printer?

U1 PrintSight Eval is an open deterministic benchmark for camera-based print-failure decisions: **61 licensed real-image tasks across 42 source groups**, scoring defect type, severity, recommended action, confidence, latency, and cost. There is no LLM judge grading its own benchmark.

What you can inspect in five minutes:

- one-command no-key smoke test: `bash u1-printsight/scripts/judge_smoke.sh`
- deterministic report: [`results/seed_report.md`](https://github.com/sneldao/soldersight/blob/main/u1-printsight/results/seed_report.md)
- static evidence explorer in the repository: [`results/evidence_explorer.html`](https://github.com/sneldao/soldersight/blob/main/u1-printsight/results/evidence_explorer.html) (download/open the HTML file; the scorecard image is the no-install public summary)
- group-aware statistical intervals and U1 hard-negative scenario slices
- externally critiqued integration contract for monitoring projects plus a blind label-audit packet

Why hardware sponsorship matters: public U1 data is overwhelmingly healthy. Nearly all public U1 frames are clean/idle/uncertain rather than independently verified failures, and every current U1 positive in the pilot comes from **one physical loose-filament event**. A sponsored U1 would let me capture normal toolchange, purge, occlusion, lighting, and multicolor hard negatives — then controlled, independently documented failure events — with blind label review and public provenance.

PrintSight is not another monitoring daemon and does not control the printer. It is measurement infrastructure intended to help U1 owners and monitoring builders know when detection is precise enough to trust — and when it is not.
```

## Draft forum post requesting gallery/card correction

```markdown
@Zoe_M — could I please update the EasyPromos gallery metadata/copy for entry #44960 before the voting window?

Proposed short brief, title, link, and captions are in the post below/in this reply. I would also like to correct the visible category/tag if possible: the submission is **Software**, while the card currently appears to show “Workflow; Open Source.” If “Workflow; Open Source” is fixed gallery metadata rather than the category, no problem — but I want voters to understand that the artifact is an open software benchmark.

The substantive content is unchanged: deterministic print-failure decision evaluation, 61 licensed tasks / 42 groups, frozen pilot evidence, integration contract, and hardware-validation plan. The revision mainly moves the user benefit and measured numbers before the limitations and fixes image captions/alt text so they are meaningful rather than dumping a long paragraph.

Thank you!
```

Then paste the short brief and caption set in the same reply if the gallery
supports replacing them.
