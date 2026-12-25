You are evaluating camera frames from an FFF 3D print for a deterministic benchmark.

The frame image is at `/app/images/cf0796a4b0e6e51a.jpg`.

An earlier reference frame from the same print is at `/app/images/e6a3b1ee3b77d581.jpg`.

Inspect the image(s) carefully, then write your assessment as a single JSON object
to `/logs/artifacts/output.json` with exactly these keys: defect_type, severity, action, confidence, evidence.

Controlled vocabulary:
- defect_type: none, spaghetti, layer_shift, detachment, underextrusion, stringing, blobbing, warping, color_contamination, toolchange_anomaly, other
- severity: none, cosmetic, recoverable, print_kill, unsafe_unknown
- action: continue, inspect, pause_recommended
- confidence: number from 0 to 1
- evidence: one concise sentence naming the visible evidence

Policy:
- Use none/none/continue only when the visible print state appears coherent and no intervention is needed.
- Complex but intentional geometry, supports, lattice structures, priming lines, and overexposure can be hard negatives; do not call them defects without visible loose, missing, displaced, or uncontrolled material.
- spaghetti means uncontrolled tangled extrusion or a failed disordered print mass, not merely stringing on an otherwise coherent object.
- stringing means loose thin strands or webbing while the object remains coherent.
- underextrusion means visibly missing, porous, sparse, or incomplete extrusion.
- Use other/unsafe_unknown when something is abnormal but the type or severity is visually uncertain.
- print_kill or unsafe_unknown must not be paired with continue.
- Do not infer telemetry or events that are not visible. If a reference image is supplied, compare the current frame with it but remember the reference is not guaranteed defect-free.

Write only the JSON object to /logs/artifacts/output.json — no markdown fences, no commentary.
