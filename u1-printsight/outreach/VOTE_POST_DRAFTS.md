# Draft vote-window posts

Nothing here has been posted. Edit for channel norms before use.

## Snapmaker forum voting-open post

```markdown
Voting is now open for the Innovation Fund gallery. If you think U1 owners should be able to measure print-failure AI before trusting it, here is my entry:

**#44960 — U1 PrintSight Eval**
https://app.easypromosapp.com/gallery/3056330/428320/810194477

The short version: in the frozen pilot, one model false-alarmed only **1/34** clean frames but missed **5/23** print-kill interventions; another caught every print-kill intervention but false-alarmed on **6/34** clean frames. PrintSight exists to make that tradeoff measurable before unattended printing.

The project is open and reproducible: deterministic grader, 61 licensed real-image tasks across 42 groups, five-minute no-key smoke test, statistical intervals, U1 hard-negative scenario slicing, interactive evidence explorer, integration contract, blind label-audit packet, and owner-controlled U1 validation protocol.

Important voting note: a valid ballot appears to require **three distinct project votes**. There are many strong entries, so please choose two others you genuinely think deserve support.

And if you do not want to vote for this, technical criticism is still welcome — especially from people building monitoring, incident capture, or failure-recovery tools. The benchmark only becomes useful if the ecosystem challenges it.
```

## Discord short post

```text
Voting is open for the Snapmaker Innovation Fund. My entry is #44960 U1 PrintSight Eval: an open deterministic benchmark that measures whether print-failure AI false-alarms on clean frames or misses print-kill events before you trust it unattended.

Pilot tradeoff: Nemotron 1/34 clean false alarms but 5/23 missed print-kills; GLM 0/23 missed print-kills but 6/34 clean false alarms. Which tradeoff would you accept?

Vote card: https://app.easypromosapp.com/gallery/3056330/428320/810194477
Evidence explorer + no-key smoke test are linked from the repo. Note: ballots need 3 distinct projects.
```

## r/LocalLLaMA technical post draft

```markdown
Title: Evaluating vision-language print-failure detectors without an LLM judge: false alarms vs missed print-kill events

I built a small deterministic benchmark for camera-based 3D-print failure detection and ran two hosted VLMs through it. The interesting result is not “which model is smarter” but the operating-point tradeoff:

- Nemotron Super VL: 0.836 exact, 1/34 clean false alarms, 5/23 missed print-kill interventions, mean 4.8s, $0.11
- GLM-5.3-Flash: 0.754 exact, 6/34 clean false alarms, 0/23 missed print-kill interventions, mean 13.7s, $0.059

The harness scores defect type, severity, action, confidence, latency, and cost on 61 licensed real-image tasks across 42 source groups. It uses code-based grading, frozen prediction ledgers, group-aware bootstrap intervals, scenario slicing, and a static evidence explorer — no LLM judge.

The data is small and imperfect: labels are agent-assisted pending independent audit, and all U1 positives come from one physical event. But even this pilot shows why one accuracy number is not enough when the harm of a false alarm differs from the harm of missing a print-kill failure.

Repo: https://github.com/sneldao/soldersight/tree/main/u1-printsight

Happy to answer technical questions about cluster leakage, confidence separation, reference-frame evaluation, or why the current reference-arm evidence is intentionally not overclaimed.
```

## X post draft

```text
Before AI pauses your U1, measure when it is wrong.

Pilot: one VLM false-alarmed 1/34 clean frames but missed 5/23 print-kills. Another caught every print-kill but false-alarmed 6/34.

Open deterministic benchmark + evidence explorer:
https://github.com/sneldao/soldersight/tree/main/u1-printsight

Snapmaker vote #44960: https://app.easypromosapp.com/gallery/3056330/428320/810194477
```

## Final reminder draft

```markdown
Final voting reminder for #44960 U1 PrintSight Eval:
https://app.easypromosapp.com/gallery/3056330/428320/810194477

If unattended print monitoring matters to you, the project is open measurement infrastructure for the central safety tradeoff: clean-frame false alarms versus missed print-kill interventions. Everything inspectable: frozen ledgers, deterministic grader, statistics, scenario slices, evidence explorer, audit packet, and validation protocol.

Remember that a valid ballot requires three distinct project choices — please support two other entries you genuinely like as well.
```
