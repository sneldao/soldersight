# Adjacent-builder integration review plan

PrintSight's ecosystem claim becomes much stronger when one monitoring or
printer-evidence project actually inspects the contract — even if the response
is criticism rather than an adapter. This repository now includes a small
input-only review packet designed to make that ask cheap.

## Generate the packet

```bash
python3 u1-printsight/make_integration_review_packet.py \
  --tasks u1-printsight/tasks/seed/tasks.jsonl \
  --out u1-printsight/results/integration_review_packet
```

It creates:

- `input_only_tasks.jsonl` — ten diverse rows with `ground_truth` and upstream/benchmark label metadata removed;
- `images/` — the referenced current/reference images, renamed only by upstream image ID and sufficient for a standalone review ZIP;
- `ADAPTER_TEMPLATE.py` — executable conservative adapter skeleton;
- `INTEGRATION_FEEDBACK_TEMPLATE.md` — short written-feedback path when a real
  adapter is too much work;
- `ATTRIBUTION.md` — required image-license/attribution notice for redistribution;
- `maintainer_answer_key.jsonl` — maintainer-only answer key for interpreting
  returned predictions. Do not share it before the builder exports outputs.

The generator also writes `u1_integration_review_packet.zip` in the packet
directory. The ZIP includes input rows, adapter/feedback templates,
attribution, manifest, and images while excluding the maintainer answer key
and any returned `predictions.jsonl`. It is recreated from scratch on each
generation so stale files cannot accumulate.

## Review ask hierarchy

Ask for the smallest useful commitment first:

1. **Written critique (15–20 min):** fill the feedback template.
2. **Manual mapping (30–45 min):** say how the project's states map to the
   controlled vocabulary.
3. **Ten-row export (about an hour):** run the adapter on input-only rows and
   return `predictions.jsonl`.
4. **Full 61-row export:** only after the small mechanics are agreed.

Negative feedback is publishable evidence if it identifies a real contract
problem. Positive adapter output is stronger, but not required for the first
round.

## Target projects and angle

- **U1 Guardian:** incident capture could become benchmark inputs; ask whether
  frame/clip bundles expose enough context for decision scoring.
- **U1 Doctor:** telemetry/error timelines could test telemetry-conditioned
  schema extensions; ask which fields are reliably available.
- **U1 PrintGuard:** direct monitoring adapter candidate; ask whether its
  detector states map to defect/severity/action.
- **hanye print-farm console:** deployment target; ask what a farm operator
  needs from false-alarm versus missed-intervention reports.
- **U1 RescueDeck:** downstream decision layer; ask whether benchmark action
  labels align with restart/rescue decision inputs.

## First external critique: U1 Doctor, 2026-12-23

SirStormz reviewed `INTEGRATION.md` and `SCHEMA.md` in response to the review
request, but did not run the ten-row packet:
<https://forum.snapmaker.com/t/u1-doctor-owner-readable-evidence-for-every-u1-error-local-read-only/44124/12>

Important scope correction from that response: U1 Doctor has so far captured
normal prints on one real U1 running firmware 2.1.0. It has no real failure
capture yet and does not read the camera, so its error timelines must not be
treated as validated fault evidence.

Useful telemetry facts from the critique:

- print state, current/total layer, active extruder, and nozzle/bed
  temperatures were reliably available in Doctor's captures;
- active-extruder changes and `switch_count` deltas exposed tool changes in a
  four-colour print, but running totals must be interpreted as deltas;
- layer and active extruder exist in raw Moonraker data but Doctor does not
  export them yet;
- `print_state=printing` does not prove plastic is being deposited — captures
  remained at layer 0 for about 14 and 25 minutes during heating/preparation;
- camera and telemetry clock alignment must carry time-source and uncertainty
  metadata;
- T0–T3 matches the Klipper extruder index in Doctor's evidence, but mapping
  to “toolhead N” wording in error codes is not proven;
- an error code is not a root cause, an empty error list is not proof of a
  good print, and connection loss does not imply the printer stopped.

Schema criticism and the additive v0.3 response implemented here:

| U1 Doctor criticism | v0.3 response |
| --- | --- |
| `other/unsafe_unknown/inspect` mixes “something is wrong” with “not enough evidence” | added prediction-only `defect_type=indeterminate`, strictly paired with `unsafe_unknown/inspect`; `other` now means abnormal-but-untyped |
| evidence should distinguish visual/telemetry support and missing inputs | added optional validated `evidence_detail.visual/telemetry.for/against/missing` structure while keeping the required short evidence string |
| null telemetry needs a reason | added optional validated `telemetry_availability` values: `not_available`, `not_captured`, `stale`, `not_applicable` |
| `print_state` vocabulary was undefined and used `"unknown"` | defined `standby`, `printing`, `paused`, `complete`, `cancelled`, `error`, or null; legacy v0.2 `"unknown"` remains accepted only for frozen-evidence compatibility |

The frozen v0.2 seed/prediction inputs were not mutated, and the six headline
pilot metrics are unchanged. This is external schema critique plus an
implemented contract revision — valuable ecosystem evidence, but still not a
completed monitor adapter or independent validation of Doctor on fault cases.

## Current status

The review packet exists and one substantive written critique has been
received from U1 Doctor. No builder has yet run the ten-row packet or shipped
an adapter. hanye has been sent detailed answers and the packet but has not
responded since. Ecosystem integration is therefore externally critiqued and
improved, but not yet externally adopted.
