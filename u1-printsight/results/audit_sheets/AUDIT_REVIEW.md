# Seed audit review — 2026-12-14

Reviewer: agent-assisted visual audit using the four contact sheets in this directory plus full-resolution inspection of the ambiguous U1 loose-filament rows, all four underextrusion rows, and all five frame-pair reference images. This is **not** independent expert human confirmation; it is a documented pilot audit pass that corrects clear label errors and records remaining uncertainty.

## Corrections applied

1. The four U1 loose-filament frames from `u1-fail-a` were reclassified from `stringing/recoverable/pause_recommended` to `spaghetti/print_kill/pause_recommended`.
   - Full-resolution review shows extensive loops/webbing and missing deposition across the bed and print, not merely cosmetic hair-like stringing.
   - The object remains upright, but the volume of uncontrolled extrusion makes the print state unsafe to treat as recoverable without intervention.
   - The upstream source name for the event is `u1-spaghetti-1`, reinforcing this interpretation.
2. Five frame-pair review notes were corrected: the earlier reference frames already contain loose/disordered material. They are failure-progression references, **not clean templates**.

## Resulting class coverage

The audited pilot now contains:

- `none`: 34 tasks
- `spaghetti`: 23 tasks
- `underextrusion`: 4 tasks
- `stringing`: **0 scored tasks**

`stringing` remains in the output vocabulary, but this seed does not currently measure cosmetic stringing recognition. Do not claim stringing coverage until real cosmetic-stringing examples are added.

## Retained labels and remaining uncertainty

- The four SKZ underextrusion rows were retained. Full-resolution review shows porous, sparse, pitted, or incomplete extrusion. However, upstream labels are object-level annotations converted to frame-level benchmark labels, and some frames contain multiple print regions or priming geometry. Treat these as difficult positives, not clean gold-standard examples.
- The 34 clean negatives were retained after contact-sheet review. They include useful hard negatives — complex U1 organic/support geometry, lattice prints, priming lines, skirts, sparse walls, and overexposed white parts — but many are still comparatively easy early-print or low-complexity frames.
- The five frame-pair tasks were retained because the integration contract and vision prompt already state that reference images are not guaranteed defect-free. They can test temporal comparison under realistic contamination, but they cannot measure the benefit of a clean known-good reference template.
- The four U1 spaghetti frames all come from one physical event/group. They are useful U1-domain positives but are not independent failure events.

## Effect on existing smoke metrics

The original 20-task Nemotron smoke predictions were regraded unchanged against the corrected labels. Exact accuracy changed from **0.550** to **0.700**, defect-type accuracy from **0.600** to **0.750**, and missed print-kill rate from **0.333** to **0.222**. Most of that change is not model improvement; it is correction of benchmark labels that had unfairly marked correct spaghetti/print-kill outputs as wrong.

This is evidence for the benchmark's core thesis: label audit and deterministic error analysis matter before making vision-monitoring claims.

## Post-run false-positive spotcheck

After the full 61-task comparison run, the six GLM false-alarm rows were spotchecked at full resolution. They remain hard negatives rather than newly confirmed label errors: sparse wall/line geometry, attached priming lines, bed debris/scratches, overexposed U1 parts, and zigzag/priming patterns can resemble stringing, underextrusion, or detachment at low detail. Those rows should stay in the seed specifically because they stress false-alarm behavior. This spotcheck is still agent-assisted review, not expert adjudication.
