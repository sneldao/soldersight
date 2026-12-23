# Hardware-sponsored acceptance targets

Status: **target specification, not evidence**. These targets sharpen what the
U1 Hardware Sponsorship would allow PrintSight to prove. They exist because the
public upstream pool cannot responsibly fill the current taxonomy holes: the
coverage audit shows abundant healthy U1 frames but no diverse independently
verified U1 failure events.

The unit that matters is the **independent physical event or print group**, not
the number of image rows. Near-duplicate frames from one event must not be
counted as independent validation.

## Defect-class targets for a first credible U1 benchmark version

| class / negative type | minimum independent physical events or print groups | minimum useful frame positions per event | notes |
| --- | ---: | --- | --- |
| clean ordinary single-color | 5 prints | early, mid, late, end | include small, medium, tall geometry |
| clean multicolor/toolchange | 5 prints | before/during/after toolchange where visible | core U1 hard-negative gap |
| prime tower / purge / wipe | 4 prints | early and mid print | must distinguish intentional purge from loose extrusion |
| complex support/lattice/overhang | 3 prints | early, mid, late | hard-negative geometry |
| lighting/exposure/occlusion variation | 3 print sessions | multiple lighting states | includes temporary occlusion/motion blur where safe |
| cosmetic stringing | 3 independent events | onset, visible strands, end | currently **zero scored examples** |
| underextrusion | 3 independent events | onset, progression, obvious | currently only 4 SKZ rows and Nemotron named 0/4 correctly |
| detachment / loss of adhesion | 2–3 small sacrificial events | pre-event, separation, aftermath | low mass/height only |
| spaghetti / uncontrolled extrusion | 3 independent events | pre-onset, onset, obvious, stop | current U1 positives are all one event |
| layer shift | 2 controlled events if safely reproducible | pre-event, post-shift | do not induce collisions or unsafe motion |
| blobbing/warping/color contamination/toolchange anomaly | opportunistic or explicitly out of scope | n/a | do not pad taxonomy with unsupported rows |

“Event” means a distinct physical occurrence. Multiple frames or camera angles
of the same occurrence remain one event and stay in one source group.

## Frame timing requirements

For each positive event, capture or derive:

1. a pre-event reference frame with explicit uncertainty about whether it was
   truly clean;
2. onset/ambiguous frames before failure is visually obvious;
3. obvious failure frames;
4. intervention/stop or aftermath frames where safe;
5. timestamps plus layer, print state, active toolhead, and toolchange phase
   when stock/documented interfaces make them available.

This timing structure is what turns reference-frame evaluation from schema
plumbing into a meaningful experiment.

## Label and audit acceptance gates

Before calling the result a v1 U1 benchmark:

- at least one independent blind reviewer labels a stratified sample of no
  fewer than 30 rows;
- every positive-event keyframe is reviewed, not only negatives;
- agreement, disagreements, adjudication, and label corrections are published;
- rows whose visible evidence does not support the label are excluded rather
  than force-labelled;
- frozen hosted-model predictions are regraded if labels change;
- per-class row counts and physical-event counts are reported separately.

## Evaluation acceptance gates

A v1 U1 report must include:

- clean-negative false-alarm rate by U1 scenario, not one pooled number;
- missed print-kill intervention rate by independent event/group;
- cluster/bootstrap uncertainty over source groups;
- reference-conditioned versus reference-stripped arms on the same tasks;
- latency and marginal cost per row;
- at least constant and image-difference baselines as floors;
- explicit statements where zero-positive classes remain unevaluated.

## Explicit non-goals

- No deliberate collision, overheating, safety obstruction, firmware
  interference, or unattended sacrificial printing.
- No bulk addition of weakly provenanced public frames merely to raise row
  counts.
- No claim that passing the benchmark certifies unattended printer control.

These targets deliberately favor fewer audited independent events over larger
row counts. That is the lesson of the current seed: 61 rows across 42 groups is
useful pilot evidence, but four frames from one U1 failure remain one event.
