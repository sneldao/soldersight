# U1 PrintSight seed dataset card

Version: `u1-printsight-seed-v0.2-audited`
Created: 2026-12-14
Status: **expanded pilot seed after first audit revision, not the final benchmark**

## Summary

61 real-image frame tasks across 42 source groups for deterministic print-failure evaluation:

| Class | Tasks | Severity/action mapping |
| --- | ---: | --- |
| none | 34 | none / continue |
| spaghetti | 23 | print-kill / pause recommended |
| stringing | 0 | vocabulary-only; no scored examples in this seed |
| underextrusion | 4 | recoverable / inspect |

Camera/printer source:

| Source | Tasks | License | Role |
| --- | ---: | --- | --- |
| Snapmaker U1 chamber-camera frames from Alex Ultra | 22 | CC BY 4.0 | U1 visual-domain pilot |
| SKZ platform-camera frames redistributed through the Alex-Ultra collection | 39 | CC BY-SA 4.0 | licensed defect-diversity seed |

The U1 subset contains 18 clean negatives and 4 spaghetti/print-kill frames from one loose-filament event. The SKZ subset contains 16 clean negatives, 19 spaghetti examples, and 4 underextrusion examples.

Five tasks are `frame_pair` tasks with an earlier frame from the same SKZ print profile as a visual reference. Those earlier frames are failure-progression references, not clean templates; several already contain loose or disordered material. The remaining 56 are single-frame tasks. No telemetry beyond printer type is currently available; missing telemetry is explicitly null.

The image payload is approximately 18 MiB across 65 images because reference images are stored in addition to the 61 primary task images.

## Motivation

The seed tests whether the evaluation harness can represent the measurement problem honestly before scaling:

- clean negatives must be included, not just obvious catastrophic failures;
- source labels can be wrong, uncertain, or frame-misaligned;
- U1 camera framing differs from public platform/nozzle-camera datasets;
- reference images may help but are not automatically clean;
- print-kill misses and false alarms must be reported separately;
- complex intentional geometry must not be relabelled as failure merely because it looks irregular.

## Provenance

The corpus is a curated subset of
[`Alex-Ultra/3d-cli-print-monitoring-frames`](https://huggingface.co/datasets/Alex-Ultra/3d-cli-print-monitoring-frames),
pinned at revision `4e51f01634fd54ff2a70c9d4158d6e461da83eff`.

Upstream rows, files, hashes, original labels, review status, license, and attribution are preserved in `tasks/seed/provenance.jsonl`. `build_seed.py` can cache the roughly 1 MiB upstream label manifest at the gitignored path `data/source_cache/alex-ultra-labels-4e51f016.jsonl` for offline rebuilds; that cache is not committed and may be deleted to save disk, in which case the same pinned metadata is downloaded again.

`seed_manifest.json` is the selection of record. `build_seed.py` downloads only the curated images, verifies SHA-256 against the upstream manifest, and regenerates `tasks/seed/tasks.jsonl` plus provenance.

## Upstream pool coverage

`results/UPSTREAM_COVERAGE_AUDIT.md` analyzes the full pinned upstream label metadata, not just the selected rows. The key limitation is that the U1 pool is large but overwhelmingly healthy: 421 of 435 U1 rows are labeled healthy, 7 are empty-bed idle frames, and 7 are uncertain. It does not provide diverse independently verified U1 failure events. Therefore adding more U1 rows from this source would mostly inflate clean-negative accuracy rather than strengthen positive-event coverage.

## Labeling process and limitations

Labels are **agent-assisted pilot labels**, not expert-confirmed truth. The first documented audit pass is in [`results/audit_sheets/AUDIT_REVIEW.md`](results/audit_sheets/AUDIT_REVIEW.md); independent human/expert confirmation remains desirable.

- SKZ defect labels originate as upstream object-detection annotations. This benchmark converts them to frame-level defect/severity/action labels. That conversion is a benchmark judgment and can be wrong.
- SKZ rows labelled `no_annotated_failure` are not automatically healthy. Scored negatives were preferentially drawn from groups with no upstream failure annotations or rows with upstream no-visible-failure spotchecks, then visually reviewed in contact sheets.
- Some `no_annotated_failure` rows in groups that later contain failures show visible loose material or otherwise ambiguous states. Those rows were not used as scored clean negatives; a small number are used only as reference frames where explicitly documented.
- U1 legacy labels are unverified in the upstream dataset. The included U1 labels come from agent-assisted visual pilot review for this benchmark. They are not expert human confirmation.
- The four U1 loose-filament frames come from the same physical event and are not independent physical events. First-pass pilot review incorrectly treated them as recoverable stringing because the object remained upright; the 2026-12-14 audit reclassified them as `spaghetti/print_kill` because the frames show extensive uncontrolled loops/webbing and missing deposition.
- `stringing` remains in the output vocabulary, but this seed has **zero scored cosmetic-stringing examples**. Do not claim stringing recognition coverage until examples are added.
- Two pilot underextrusion rows whose frames appeared smooth on visual review were removed from this version. A `poor_first_layer` upstream candidate was also excluded because the visible frame did not support the defect label. This is evidence of upstream label noise, not proof that the removed print jobs were healthy.
- The four retained underextrusion rows show porous, sparse, pitted, or incomplete extrusion, but they remain difficult frame-level conversions because some images contain multiple print regions or priming geometry.
- Some normal prints have complex support-like, lattice, or organic geometry. They are included intentionally as hard negatives, but final independent human/expert audit is still recommended before strong public benchmark claims.
- Other negatives are comparatively easy: early-print frames, nearly empty plates, priming lines, skirts, or small objects. Do not interpret clean-negative accuracy as proof of robust recognition of complex healthy geometry.
- Several U1 print sequences contain multiple frames from the same print. Group leakage is visible through `group_id`; do not treat rows as independent physical events.

## Distribution format

`tasks/seed/tasks.jsonl` contains one JSON object per task:

- `task_id`, `modality`, `image`, optional `reference_image`, `group_id`;
- `telemetry` with explicit nulls where unknown;
- `source` with dataset, license, URL, capture geometry, labeling method,
  upstream labels, and synthetic flag;
- `ground_truth` with defect type, severity, action, and review note.

Images are stored unmodified under `tasks/seed/images/`; SHA-256 is verified against the upstream manifest by `build_seed.py`.

## License and attribution

See [tasks/seed/ATTRIBUTION.md](tasks/seed/ATTRIBUTION.md). Data licenses are per-row and are not replaced by the code license eventually chosen for this repository. Do not remove attribution or treat CC BY-SA SKZ derivatives as MIT.

## Out of scope

- No synthetic images are in the real-image seed.
- No printer-control decisions were executed from these labels.
- No claim is made about toolchange anomalies, color contamination, detachment, warping, layer shift, or U1 telemetry transfer yet; those classes require owner-controlled U1 validation or additional licensed data.
- This is not owner-controlled U1 hardware validation. The U1 frames are third-party upstream frames with limited metadata.
