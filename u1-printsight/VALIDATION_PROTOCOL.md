# U1 PrintSight validation protocol

Status: **planned owner-controlled U1 validation**. No physical U1 validation has
been performed yet. This protocol defines what the hardware sponsorship is meant
to establish; it is not evidence that the work has already happened.

## Goals

1. Measure whether the seed benchmark transfers to real Snapmaker U1 chamber-camera footage.
2. Build clean-negative evidence for normal U1 behavior, especially toolchanges and multicolor motion.
3. Capture controlled failure examples with synchronized frame time, print state, layer, and active toolhead where available.
4. Publish enough provenance for other monitoring projects to reproduce or challenge the labels.

## Safety boundary

The validation plan excludes deliberate collisions, overheating, obstruction of safety systems, firmware interference, or printer-control experiments. Initial capture is observational and read-only. Any automatic pause/control integration would require a separate safety design and is outside this competition benchmark.

## Phase 0 — stock system inventory

Before printing test parts, record:

- firmware/software version and printer configuration;
- chamber-camera availability, resolution, frame rate, compression, distortion, exposure, and access method;
- whether frame timestamps can be synchronized to print state, layer, active toolhead, temperatures, and toolchange events;
- lighting controllability and typical occlusion sources;
- network/API permissions and whether stock behavior is altered by capture.

Publish the inventory as a short machine-readable capability report. Do not assume Moonraker, camera, or telemetry access before it is observed. The first U1 Doctor critique already provides concrete cautions to test: `print_state=printing` does not prove plastic deposition because heating/preparation can remain at layer 0 for many minutes; retry/switch counters are running totals whose deltas matter; camera and telemetry clocks need explicit time-source and uncertainty metadata; Klipper extruder indices are not yet proven to be the same naming domain as user-facing “toolhead N” error codes; and missing/error telemetry must not be treated as proof of either health or failure.

## Phase 1 — clean-negative corpus

Capture ordinary successful prints before attempting failures. The negative corpus should include, at minimum:

- single-color small, medium, and tall prints;
- multicolor prints with normal toolchanges;
- prime tower / purge / wipe behavior where applicable;
- nozzle parking and toolhead occlusion;
- lighting variation and reflective or light-colored materials;
- complex intentional geometry, supports, lattice, bridges, and overhangs;
- early-print frames, nearly empty plates, priming lines, and skirts;
- end-of-print and post-print states so finished objects are not mistaken for defects.

Every clean-negative sequence should preserve print job, camera timestamps, layer/toolhead where available, filament/color notes, slicer/profile notes, and whether the print completed successfully.

## Phase 2 — non-destructive anomaly capture

Before sacrificial failures, capture visually ambiguous but lower-risk events:

- loose external filament strands or controlled stringing-prone parts;
- detached small sacrificial features where failure does not threaten the machine;
- support or brim separation;
- recoverable underextrusion caused by documented, bounded print settings;
- toolchange-adjacent visual artifacts that are not failures.

These examples are intended to fill the difficult middle ground between clean and catastrophic failure.

## Phase 3 — controlled sacrificial failures

Only after clean negatives and safe capture are working, run small sacrificial prints designed to produce examples such as detachment, spaghetti, severe underextrusion, or layer shift. Prefer low mass, low height, and short duration. A human must supervise. Stop the print manually when enough evidence is captured.

Do not intentionally create unsafe conditions. The benchmark needs representative evidence, not destructive stress testing.

## Sampling and labeling

- Sample frames at multiple time offsets around each event, not only after failure is obvious.
- Keep sequence/group identifiers so frames from one print are not treated as independent events.
- Save reference frames with explicit timestamps and uncertainty about whether the reference itself was defect-free.
- Use at least one blind human review pass before publishing benchmark labels.
- Record disagreements and ambiguous rows in `review_note`; exclude rows whose visible evidence does not support the label.
- Report per-class counts and physical-event counts separately.

## Evaluation arms

Run the same task set through at least:

1. constant/majority baseline;
2. deterministic reference-difference baseline where references exist;
3. single-frame vision-model inference;
4. reference-conditioned vision-model inference;
5. telemetry-conditioned inference only if telemetry capture is reliable.

Report false alarms on clean U1 negatives separately from missed print-kill failures. A detector that catches failures but false-alarms on normal toolchanges is not validated for unattended use.

## Proposed experiment: camera angle and lighting

A [reader asked](https://x.com/planteulerrr/status/2136636358177206555) whether the view and lighting matter more than model choice. **Untested hypothesis:** changing either can change a pause decision on the same print state. The 92% figure is rounded exact accuracy over 61 pilot tasks, not a spaghetti detection rate. The pilot compared models on shared inputs, not controlled camera conditions.

- Prioritise lighting over angle. A [follow-up point](https://x.com/planteulerrr/status/2136680569845305685) sharpened the design: within one printer the camera is fixed, so lighting is the factor that actually varies in deployment while angle varies only across printer setups. If capture time is limited, the same camera with two light setups on one failure set is the higher-value comparison; angle becomes the secondary axis.
- If the Phase 0 inventory permits, capture the same stable scene from two angles under both standard and diffuse lighting. Use matched cameras with fixed exposure, swap camera positions across runs, and alternate lighting order. Do not delay a safety stop for a capture. If the scene changes between captures, exclude it from paired comparisons and report the exclusion.
- Include healthy lookalikes, recoverable defects and required pauses. Establish the action independently from run records and blinded operator review. Flag obscured views separately. Keep all four views of a scene in one split and group by physical run, not image.
- Give every model the same images, prompt and detail setting. Compare angles within each lighting condition and lighting within each angle. Report changes in false alarms and missed pauses separately, with paired differences and uncertainty by run. Compare model differences on those same scenes at fixed settings. Report null or mixed results; do not infer which factor dominates from the pilot.

## Acceptance evidence for a public U1 benchmark version

The quantified event/scenario targets are maintained in
[HARDWARE_ACCEPTANCE_TARGETS.md](HARDWARE_ACCEPTANCE_TARGETS.md). The qualitative
requirements below remain the evidence boundary.

A credible first U1 version should have:

- owner-controlled stock-system capture documentation;
- clean negatives across normal toolchange/multicolor behavior;
- multiple independent physical events per important defect class where practical;
- per-source and per-modality result slices;
- frozen prediction ledgers, cost, and latency;
- explicit limitations and reproduction commands.

Exact task counts should not be treated as the goal. A smaller audited corpus with independent events is better than a larger corpus of mislabeled frames.
