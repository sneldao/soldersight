# Upstream dataset coverage audit

Source: `Alex-Ultra/3d-cli-print-monitoring-frames@4e51f01634fd54ff2a70c9d4158d6e461da83eff`. This audit downloads only the roughly 1 MiB label-metadata JSONL, analyzes it in a temporary directory, and does not commit or retain the metadata cache.

## What the upstream pool contains

- total rows: **720** across U1 and non-U1 sources;
- Snapmaker U1 rows: **435** across **10 groups**;
- non-U1/SKZ rows: **285** across **78 groups**;
- selected pilot rows: **61** across **42 groups**.

### U1 upstream labels

| label | rows |
| --- | ---: |
| empty_bed | 7 |
| healthy | 421 |
| uncertain | 7 |

### Non-U1/SKZ upstream labels

| label | rows |
| --- | ---: |
| no_annotated_failure | 137 |
| poor_first_layer | 1 |
| spaghetti | 133 |
| underextrusion | 14 |

## Coverage consequence

- The U1 upstream pool is large but overwhelmingly healthy/time-lapse material: 421 of 435 U1 rows are labeled healthy, 7 are empty-bed idle frames, and 7 are uncertain. It does **not** contain independently verified, diverse U1 failure events.
- The only U1 failure-like group with multiple candidates is `u1-fail-a` (6 rows). Four were selected and audited as print-kill spaghetti. The other two (`8d0d738bdf01924a`, `cc7407c00ae00b5b`) were visually inspected and omitted because they are near-duplicate frames of the same physical event; adding them would increase row count without increasing event diversity. The single `u1-fail-b` candidate (`411468eb8480445f`) remains visually unsupported/uncertain and was not selected.
- Adding more of the abundant healthy U1 rows would mostly inflate clean-negative accuracy. It would not solve the central coverage gap: diverse U1-positive failure events under owner-controlled conditions.
- The non-U1/SKZ pool supplies defect diversity only for spaghetti and a small amount of underextrusion. It has no usable cosmetic-stringing class in the current seed, no U1 camera geometry, and no four-toolhead telemetry.
- Therefore the pilot can demonstrate evaluation infrastructure and label/error analysis, but it cannot honestly claim broad U1 defect recognition. That gap is a concrete justification for U1 Hardware Sponsorship rather than a weakness to hide.

## Structured counts

See `UPSTREAM_COVERAGE_AUDIT.json` for machine-readable counts.
