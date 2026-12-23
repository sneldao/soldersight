# Send-ready outreach messages

Status: prepared send-ready copy. On 2026-12-23, adapted integration replies
were posted publicly to U1 Doctor and hanye, and a blind-audit request was
posted publicly to CrazyIvan. See `../EXTERNAL_ACTIONS.md` for current status.

## Attachments and safety rules

Use these local files when a channel supports attachments:

- Blind label-audit packet: `results/label_audit/u1_label_audit_packet.zip`
  - size: about 11 MB
  - SHA-256: `fc8decc4edc165c9955ca9f85c8a131e4ded76d52f507c29ec3888249cc44f07`
- Integration-review packet: `results/integration_review_packet/u1_integration_review_packet.zip`
  - size: about 3.6 MB
  - SHA-256: `54b144041dcf83c02a5c877efac922a8ca96ba1ec22af4d24a295fb6d53f1d2f`

Do **not** attach or disclose:

- `results/label_audit/maintainer_key/`
- `results/integration_review_packet/maintainer_answer_key.jsonl`

If a public channel does not accept ZIP attachments, replace “I’ve attached the
packet ZIP” with “I can send the packet ZIP by DM or email” and remove the
SHA-256 sentence.

## 1. Blind label-audit request — DM/email version

Subject: Quick blind audit request for a U1 print-failure benchmark

```text
Hi — I’m working on U1 PrintSight Eval, a small open benchmark for camera-based 3D-print failure detection. The weakest part of my evidence is that the initial labels are agent-assisted rather than independently reviewed, so I’m asking one or two experienced FDM/U1 people for a blind audit.

Would you be willing to label 30 image tiles? It should take about 20–30 minutes. I’ve attached the packet ZIP (SHA-256 fc8decc4edc165c9955ca9f85c8a131e4ded76d52f507c29ec3888249cc44f07). It contains contact sheets, individual blind images, instructions, and a CSV response template; you only need to fill defect type, severity, recommended action, and optionally confidence/notes.

You do not need to install anything or inspect the repository — in fact, please do not inspect it before responding, because the point is to keep the audit blind. The vocabulary and policy are included in the packet. Ambiguity is a valid answer (`other/unsafe_unknown/inspect`), and disagreement is useful rather than a problem.

I will publish aggregate agreement, disagreements, adjudication, and corrections transparently. Even a partial response is useful if you do not have time for all 30 tiles.

No printer control or hardware access is involved; this is only visual label review. Thanks either way — and if you know a better person for this, I would appreciate the pointer.
```

## 2. U1 Guardian integration critique

```text
Hi U1 Guardian team — PrintSight Eval is trying to measure whether print-failure detector outputs are actually safe and useful before people trust them. Guardian looks like one of the best potential sources of real incident frames/clips.

Would you be willing to do a 15–20 minute critique of the integration contract? I’ve attached a ten-row input-only packet ZIP (SHA-256 54b144041dcf83c02a5c877efac922a8ca96ba1ec22af4d24a295fb6d53f1d2f) plus a short feedback template. I am not asking you to adopt the benchmark or build a full adapter; even “this cannot work because incident bundles lack X” would be valuable evidence.

The two questions I most need answered are:

1. Do Guardian incident bundles expose enough visual/timing context for this kind of scoring?
2. What metadata would need to be attached before frames become benchmark tasks?

The packet intentionally omits ground truth and maintainer labels. A written critique is enough; a small `predictions.jsonl` export would be a bonus, not an expectation.
```

## 3. U1 Doctor integration critique

```text
Hi U1 Doctor team — U1 Doctor’s validated telemetry/error timelines look complementary to PrintSight Eval. PrintSight currently treats telemetry as explicit nulls when unavailable, but the schema is meant to grow toward telemetry-conditioned visual decisions.

Would you be open to a short async critique of the integration contract? I’ve attached a ten-row input-only packet ZIP (SHA-256 54b144041dcf83c02a5c877efac922a8ca96ba1ec22af4d24a295fb6d53f1d2f) and feedback template.

The most useful response is not code — it is knowing:

1. which telemetry fields are reliably available;
2. which fields are easy to fabricate, misread, or overinterpret; and
3. whether `defect_type/severity/action/confidence/evidence` is the right decision vocabulary from Doctor’s perspective.

Negative feedback is useful. If the schema cannot represent what Doctor actually knows, that is exactly what I need to fix before claiming ecosystem value.
```

## 4. U1 PrintGuard integration test/critique

```text
Hi U1 PrintGuard team — PrintGuard is probably the closest monitoring-adjacent sponsorship project to PrintSight Eval. I am explicitly not trying to replace monitoring; PrintSight is a deterministic measurement harness for detector decisions.

Would you be willing to test or critique the adapter contract on a ten-row input-only packet? I’ve attached the packet ZIP (SHA-256 54b144041dcf83c02a5c877efac922a8ca96ba1ec22af4d24a295fb6d53f1d2f). The smallest useful artifact would be a written mapping from PrintGuard states to `defect_type/severity/action/confidence/evidence`; a small `predictions.jsonl` export would be even better.

The input rows intentionally omit ground truth and maintainer labels. Negative feedback is useful — if the schema cannot represent what PrintGuard actually knows, that is exactly what I need to fix before claiming ecosystem value.
```

## 5. hanye print-farm operator critique

```text
Hi hanye team — hanye looks like a real deployment environment where false alarms and missed print-kill events have different operational costs. PrintSight Eval is a measurement layer, not a fleet console.

Would you be willing to critique whether the report slices would matter to a farm operator? I’ve attached a ten-row input-only packet ZIP (SHA-256 54b144041dcf83c02a5c877efac922a8ca96ba1ec22af4d24a295fb6d53f1d2f), or I can send just the feedback template if that is easier.

I especially want to know whether false-alarm rate, missed print-kill rate, confidence separation, cost, and latency are the right operator-facing tradeoffs, or whether the benchmark is missing something obvious from a print-farm perspective.

A short written critique is enough; no adapter work is expected.
```

## 6. U1 RescueDeck integration critique

```text
Hi U1 RescueDeck team — RescueDeck decides what to do after a failure is known; PrintSight Eval measures whether detection/action outputs were correct in the first place. That boundary seems complementary, but I want external criticism rather than assuming it.

Would you be open to a 15–20 minute review of the integration contract? I’ve attached a ten-row input-only packet ZIP (SHA-256 54b144041dcf83c02a5c877efac922a8ca96ba1ec22af4d24a295fb6d53f1d2f) and feedback template.

The key question is whether `continue/inspect/pause_recommended` is expressive enough as an upstream input to restart/rescue decisions, or whether the benchmark needs a distinct abort/recover/salvage action vocabulary. A written critique is enough; no adapter implementation is expected.
```
