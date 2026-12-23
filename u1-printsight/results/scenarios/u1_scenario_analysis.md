# U1 hard-negative scenario analysis

This slice asks the sponsor-relevant negative question: can a detector avoid false alarms on normal but visually confusing U1 geometry and lighting? Scenario tags are manually curated pilot annotations in `tasks/seed/scenario_annotations.jsonl`; tags may overlap.

U1 coverage: **22 tasks / 7 source groups**, of which **17** are tagged as clean hard negatives.

## Hard-negative operating points

| model | clean hard-negative tasks | false alarms | false-alarm rate | exact accuracy |
| --- | ---: | ---: | ---: | ---: |
| nvidia/Nemotron-3.5-Super-VL | 17 | 0 | 0.000 | 1.000 |
| zai-org/GLM-5.3-Flash | 17 | 1 | 0.059 | 0.941 |

## Scenario coverage matrix

| scenario | meaning | status | tasks | clean | positive | groups | model slices |
| --- | --- | --- | ---: | ---: | ---: | ---: | --- |
| `occlusion_or_motion_blur` | temporary occlusion, motion blur, or obstructed view | absent | 0 | 0 | 0 | 0 | n/a |
| `prime_tower_or_purge` | prime tower, purge line, or wipe/purge artifact | absent | 0 | 0 | 0 | 0 | n/a |
| `toolchange_or_parking` | normal toolchange, toolhead parking, or nozzle-change moment | absent | 0 | 0 | 0 | 0 | n/a |
| `complex_intentional_geometry` | complex but intentional geometry | covered | 12 | 8 | 4 | 5 | Nemotron: FA 0, exact 0.917; GLM: FA 0, exact 1.000 |
| `high_exposure` | bright/overexposed filament or bed region | covered | 8 | 8 | 0 | 3 | Nemotron: FA 0, exact 1.000; GLM: FA 1, exact 0.875 |
| `low_light_or_high_contrast` | dark enclosure or high-contrast lighting | covered | 6 | 6 | 0 | 2 | Nemotron: FA 0, exact 1.000; GLM: FA 1, exact 0.833 |
| `multicolor_or_material_transition` | multicolor/material changes visible in the print | covered | 8 | 4 | 4 | 4 | Nemotron: FA 0, exact 0.875; GLM: FA 0, exact 1.000 |
| `ordinary_clean_geometry` | ordinary coherent U1 print geometry | covered | 8 | 8 | 0 | 4 | Nemotron: FA 0, exact 1.000; GLM: FA 1, exact 0.875 |
| `small_or_thin_geometry` | small parts or thin profiles | covered | 6 | 6 | 0 | 3 | Nemotron: FA 0, exact 1.000; GLM: FA 0, exact 1.000 |
| `support_or_lattice` | support, lattice, grid, or scaffold-like intentional geometry | covered | 5 | 5 | 0 | 2 | Nemotron: FA 0, exact 1.000; GLM: FA 0, exact 1.000 |
| `thin_or_fine_geometry` | thin/fine intentional features | covered | 5 | 5 | 0 | 2 | Nemotron: FA 0, exact 1.000; GLM: FA 0, exact 1.000 |
| `branching_or_organic_geometry` | branch-like organic geometry that can mimic loose filament | thin | 2 | 2 | 0 | 1 | Nemotron: FA 0, exact 1.000; GLM: FA 0, exact 1.000 |
| `multiple_small_parts` | multiple separate small parts on one bed | thin | 2 | 2 | 0 | 1 | Nemotron: FA 0, exact 1.000; GLM: FA 0, exact 1.000 |
| `overhang_or_bridge_geometry` | overhang/bridge-like intentional geometry | thin | 1 | 1 | 0 | 1 | Nemotron: FA 0, exact 1.000; GLM: FA 0, exact 1.000 |
| `positive_uncontrolled_extrusion` | positive uncontrolled extrusion/spaghetti evidence | thin | 4 | 0 | 4 | 1 | Nemotron: FA 0, exact 0.750; GLM: FA 0, exact 1.000 |
| `sparse_bed_context` | small object on a large mostly empty bed | thin | 4 | 4 | 0 | 1 | Nemotron: FA 0, exact 1.000; GLM: FA 0, exact 1.000 |

## Explicitly absent or thin U1 scenarios

Absent in the current pilot: `toolchange_or_parking`, `prime_tower_or_purge`, `occlusion_or_motion_blur`.
Thin coverage: `branching_or_organic_geometry`, `multiple_small_parts`, `sparse_bed_context`, `overhang_or_bridge_geometry`, `positive_uncontrolled_extrusion`.

The absent rows are decision-relevant: public U1 frames in this seed do **not** establish false-alarm behavior during normal toolchanges, parking, prime-tower/purge events, or temporary occlusion/motion blur. Those are explicit owner-controlled hardware-validation targets rather than results.

## Notable frozen evidence

- GLM's only U1 false alarm in the frozen pilot is `seed-u1-32e4cbf4`, tagged `high_exposure` / `low_light_or_high_contrast`; it called benign visual texture `stringing` with 0.55 confidence.
- Nemotron's U1 miss is `seed-u1-ce783d8a`, tagged `positive_uncontrolled_extrusion`; it under-read a lighter temporal frame of the same spaghetti event as cosmetic stringing/continue.
- Neither result proves scenario-level performance. They demonstrate why scenario tags must be first-class benchmark metadata.
