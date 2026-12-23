# Draft outreach — adjacent-builder integration review

These are drafts only. Personalize the bracketed sections before posting or
sending; do not mass-post identical comments.

## U1 Guardian

Hi [name] — PrintSight Eval is trying to measure whether print-failure detector
outputs are actually safe/useful before people trust them. Guardian looks like
one of the best potential sources of real incident frames/clips.

Would you be willing to do a 15–20 minute critique of the integration contract?
I made a ten-row input-only packet plus a short feedback template. I am not
asking you to adopt the benchmark or build a full adapter; even “this cannot
work because incident bundles lack X” would be valuable evidence. The two
questions I most need answered are: (1) do Guardian incident bundles expose
enough visual/timing context for this kind of scoring, and (2) what metadata
would need to be attached before frames become benchmark tasks?

## U1 Doctor

Hi [name] — U1 Doctor’s validated telemetry/error timelines look complementary
to PrintSight Eval. PrintSight currently treats telemetry as explicit nulls
when unavailable, but the schema is meant to grow toward telemetry-conditioned
visual decisions.

Would you be open to a short async critique of the integration contract? I can
send a ten-row input-only packet and feedback template. The most useful response
is not code — it is knowing which telemetry fields are reliably available,
which are easy to fabricate/misread, and whether defect/severity/action is the
right decision vocabulary from Doctor’s perspective.

## U1 PrintGuard

Hi [name] — PrintGuard is probably the closest monitoring-adjacent sponsorship
project to PrintSight Eval. I am explicitly not trying to replace monitoring;
PrintSight is a deterministic measurement harness for detector decisions.

Would you be willing to test or critique the adapter contract on a ten-row
input-only packet? The smallest useful artifact would be a written mapping from
PrintGuard states to `defect_type/severity/action/confidence/evidence`; a small
`predictions.jsonl` export would be even better. Negative feedback is useful —
if the schema cannot represent what PrintGuard actually knows, that is exactly
what I need to fix before claiming ecosystem value.

## hanye print-farm console

Hi [name] — hanye looks like a real deployment environment where false alarms
and missed print-kill events have different operational costs. PrintSight Eval
is a measurement layer, not a fleet console.

Would you be willing to critique whether the report slices would matter to a
farm operator? I can send a ten-row input-only packet or just the feedback
template. I especially want to know whether false-alarm rate, missed print-kill
rate, confidence separation, cost, and latency are the right operator-facing
tradeoffs, or whether the benchmark is missing something obvious.

## U1 RescueDeck

Hi [name] — RescueDeck decides what to do after a failure is known; PrintSight
Eval measures whether detection/action outputs were correct in the first place.
That boundary seems complementary, but I want external criticism rather than
assuming it.

Would you be open to a 15–20 minute review of the integration contract? The key
question is whether `continue/inspect/pause_recommended` is expressive enough
as an upstream input to restart/rescue decisions, or whether the benchmark
needs a distinct abort/recover/salvage action vocabulary. I can send the small
input-only packet and feedback template.
