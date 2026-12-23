# Frontrunner improvement implementation status

Date: 2026-12-23. This file maps the ten post-mortem-derived improvements to
concrete artifacts. “Ready” means the local artifact/workflow exists. External
human responses and paid/public actions are explicitly marked rather than
pretended complete.

| improvement | status | artifact / result |
| --- | --- | --- |
| 1. Independent label audit | **requested from CrazyIvan and RepairAndTinker; external responses pending** | `make_label_audit_packet.py`, `analyze_label_audit.py`, `apply_label_corrections.py`, `audit/LABEL_AUDIT_PACKET.md`, generated 30-row/25-group blind packet with attribution and no maintainer key in `results/label_audit/`, outreach draft in `outreach/SEND_READY_MESSAGES.md` |
| 2. Adjacent-builder integration use/critique | **first substantive critique received from U1 Doctor and implemented as additive v0.3 schema revision; hanye response pending** | `INTEGRATION_REVIEW.md`, `make_integration_review_packet.py`, generated ten-row input-only packet with labels stripped and attribution included in `results/integration_review_packet/`, targeted send-ready messages in `outreach/SEND_READY_MESSAGES.md` |
| 3. Judge-specific five-minute proof path | **implemented** | `JUDGES.md`, `scripts/judge_smoke.sh`, `verify_frozen_evidence.py`, `results/frozen_evidence_manifest.json`; smoke writes only to a temporary directory and passes locally |
| 4. Benefit + evidence first public rewrite | **posted; organizer action pending** | `PUBLIC_COPY.md` with 170-word gallery brief, revised forum first screen, captions, metadata correction request |
| 5. Gallery metadata/caption correction | **requested; Zoe/organizer response pending** | `PUBLIC_COPY.md` includes category/tag correction note and four compliant captions |
| 6. Group-aware statistical confidence | **implemented** | `analyze_statistics.py`, `results/statistics/statistical_analysis.md/.json`; cluster bootstrap intervals and paired comparison |
| 7. Controlled reference-frame experiment | **harness implemented; paid run skipped for now** | `run_vision.py --reference-mode strip`, `make_reference_ablation_tasks.py`, `analyze_reference_ablation.py`, `REFERENCE_ARM.md`; no benefit is claimed before running the ablation |
| 8. U1 hard-negative scenario slicing | **implemented** | `tasks/seed/scenario_annotations.jsonl`, `analyze_scenarios.py`, `results/scenarios/u1_scenario_analysis.md/.json` |
| 9. Taxonomy holes / independent events | **completed via acceptance targets plus documented deferral** | `HARDWARE_ACCEPTANCE_TARGETS.md`, `SEED_EXPANSION_CANDIDATES.md`; one plausible independent SKZ underextrusion candidate is documented but deliberately deferred pre-freeze because upstream marks it not independently reviewed |
| 10. No-key evidence explorer / scorecard | **implemented** | `build_evidence_explorer.py`, `results/evidence_explorer.html`, `results/shareable_scorecard.jpg`; browser-tested filters and rendering |
| 11. Vote-window operations campaign | **prepared for forum, Discord, Reddit, and X; no vote-window posts made** | `VOTE_CAMPAIGN.md`, `outreach/VOTE_POST_DRAFTS.md` |

Note: the table has eleven operational rows because gallery copy and gallery
metadata are tracked separately even though they belong to the same public-copy
workstream. All ten requested improvement themes are covered.

## Immediate external dependencies

1. Zoe/organizer response to the posted gallery/card correction request:
   <https://forum.snapmaker.com/t/u1-printsight-eval-test-print-failure-ai-before-unattended-printing/44960/9>
2. External responses to the label-audit requests and hanye integration
   review. U1 Doctor integration critique has been received and implemented as
   the additive v0.3 schema revision. The blind-audit request to CrazyIvan is
   <https://forum.snapmaker.com/t/u1-printsight-eval-test-print-failure-ai-before-unattended-printing/44960/10>,
   and the fallback/second-reviewer request to RepairAndTinker is
   <https://forum.snapmaker.com/t/u1-printsight-eval-test-print-failure-ai-before-unattended-printing/44960/11>;
   the U1 Doctor critique is
   <https://forum.snapmaker.com/t/u1-doctor-owner-readable-evidence-for-every-u1-error-local-read-only/44124/12>,
   and the hanye integration request remains pending at
   <https://forum.snapmaker.com/t/u1-sponsorship-hanye-local-first-print-farm-monitoring-console/43823/7>
3. Owner approval of a small hosted inference batch if the reference ablation
   and/or seed-expansion candidate should become measured evidence. The owner
   chose to skip the paid reference ablation for now on 2026-12-23.
4. Voting-window posting after the submission freeze.

Nothing has been purchased. The public gallery/forum correction request (now
with the frozen scorecard embedded), two integration-review requests, and two
blind label-audit requests have been posted. Exact approval gates are
collected in `EXTERNAL_ACTIONS.md`.
