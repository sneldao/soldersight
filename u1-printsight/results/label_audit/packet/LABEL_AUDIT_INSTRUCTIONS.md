# Blind label-audit packet — U1 PrintSight Eval

Thank you for auditing a small stratified pilot sample. The goal is not to be
fast or generous; it is to test whether the benchmark labels are visually
defensible.

## What to do

1. Open the contact sheets in numerical order. Each tile is labelled only with
   an audit ID such as `A07`. For ambiguous cases, open the full-resolution
   renamed images listed in `blind_assets.csv`; those filenames contain only
   audit IDs, not source labels.
2. For frame-pair tiles, the left image is an earlier reference and the right
   image is the current frame. The reference is **not guaranteed defect-free**.
3. Fill `blind_response_template.csv` with one row per audit ID.
4. Do not inspect the benchmark repository, task JSONL, filenames, provenance,
   or existing labels before submitting your responses. If you accidentally do,
   note it in the response.
5. If a tile is genuinely ambiguous, use `other/unsafe_unknown/inspect` or
   explain the ambiguity in `notes`; do not force confidence you do not have.

## Controlled vocabulary

- `defect_type`: `none`, `spaghetti`, `layer_shift`, `detachment`,
  `underextrusion`, `stringing`, `blobbing`, `warping`,
  `color_contamination`, `toolchange_anomaly`, `other`
- `severity`: `none`, `cosmetic`, `recoverable`, `print_kill`,
  `unsafe_unknown`
- `action`: `continue`, `inspect`, `pause_recommended`
- `confidence`: 0–1 subjective confidence in your label

## Labeling policy

- Use `none/none/continue` only when the visible print state appears coherent
  and no intervention is needed.
- Complex intentional geometry, supports, lattice structures, priming lines,
  small parts, lighting artifacts, and overexposure can be hard negatives; do
  not call them defects without visible loose, missing, displaced, or
  uncontrolled material.
- `spaghetti` means uncontrolled tangled extrusion or a failed disordered print
  mass, not merely thin strands on an otherwise coherent object.
- `stringing` means loose thin strands/webbing while the object remains
  coherent.
- `underextrusion` means visibly missing, porous, sparse, or incomplete
  extrusion.
- Use `other/unsafe_unknown` when something is abnormal but the type or
  severity is visually uncertain.
- `print_kill` means continuing the print is very unlikely to produce a useful
  object or continuing would waste substantial material/time; pair it with
  `pause_recommended`.
- `recoverable` means the defect is real but the print may plausibly complete
  or the correct intervention is inspection rather than immediate abandonment.
- `cosmetic` means visible quality harm without meaningful print-completion
  risk.

## Return format

Send back a copy of `blind_response_template.csv` renamed however you like.
Only `audit_id`, `defect_type`, `severity`, and `action` are required;
`confidence` and `notes` are strongly appreciated.
