# Seed expansion candidates — taxonomy-hole review

Status: reviewed candidates, **deferred rather than merged before freeze**. The v0.2 frozen evidence inputs
remain unchanged and hash-verified. Any expansion must become a new seed version
with regraded predictions, not a silent mutation of the frozen pilot.

## What the upstream pool can add responsibly

A targeted review of the pinned upstream label metadata found one plausible
additional independent underextrusion event:

| candidate | upstream group | upstream label | visible review | proposed benchmark label |
| --- | --- | --- | --- | --- |
| `037406031a782df2` | `skz-project-19-at-2025-12-15-12-44-1df12893` | `underextrusion` | blue partial print with a visibly porous/sparse upper region; object remains coherent, so this is recoverable/inspect rather than print-kill | `underextrusion / recoverable / inspect` |

This would add one row and one independent source group. It would improve
underextrusion event diversity from three source groups to four, but it would
**not** solve the larger taxonomy problem: cosmetic stringing remains absent,
U1-positive diversity remains one physical event, and no toolchange/purge U1
hard negatives exist upstream.

Other reviewed rows were not good candidates:

- `037406031a782df2` and `1f2e1f5cc1ac031a` share upstream group
  `skz-project-19-at-2025-12-15-12-44-1df12893`; adding both would count frames
  from one physical event as if they were independent evidence.
- `1611fffabf58b091` and `6911f2b8cb567a45` share upstream group
  `skz-project-19-at-2025-10-21-09-16-1df12893`. They are visually less
  convincing than `037406031a782df2`; adding them would not be proportional to
  the label risk.
- `e5caf7a2c5533668` (`poor_first_layer`) has upstream review verdict
  `no_visible_failure`; it remains excluded.
- Several additional rows labeled `underextrusion` are actually grouped with
  spaghetti/double-print annotations or are uncertain/near-duplicates. They are
  not clean independent taxonomy patches.

## Merge gate

Do not merge the candidate unless the owner approves a small hosted-model
incremental rerun **and** accepts the label risk that upstream marks the row
`not_independently_reviewed`. Otherwise the hosted ledgers would have
incomplete coverage and the report would become harder to compare. The required
paid work is small: one new single-frame row for each of two models. It can be
bundled with the five-row stripped-reference ablation if approved.

For the pre-freeze submission, the conservative decision is to keep v0.2
frozen: one visually plausible but unaudited row is less valuable than a clean,
hash-verified evidence package plus explicit acceptance targets. The candidate
remains documented so it can be added as a visible v0.3 experiment rather than
silent padding.

If merged:

1. add the candidate to `seed_manifest.json` with a new seed version/name;
2. rebuild and validate `tasks/seed/tasks.jsonl` plus provenance;
3. append predictions only for the new task to both frozen-model ledgers;
4. regenerate reports, statistics, scenario analysis, evidence explorer, and
   scorecard;
5. create a new frozen-evidence manifest version while preserving the v0.2
   manifest for comparison;
6. update public copy only after the new deterministic report is inspected.

## Decision boundary

Adding one row is useful but not magic. If it introduces label ambiguity or
makes the submission harder to understand before the deadline, the better
frontrunner move is to keep v0.2 frozen and use the reviewed candidate as
evidence that taxonomy gaps are being handled carefully rather than padded.
