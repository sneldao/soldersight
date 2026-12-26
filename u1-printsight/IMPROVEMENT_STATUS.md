# Frontrunner improvement implementation status

Original snapshot: 2026-12-23. This file maps the ten post-mortem-derived improvements to
concrete artifacts. “Ready” means the local artifact/workflow exists. External
human responses and paid/public actions are explicitly marked rather than
pretended complete.

| improvement | status | artifact / result |
| --- | --- | --- |
| 1. Independent label audit | **targeted requests withdrawn; open invitation only** | `make_label_audit_packet.py`, `analyze_label_audit.py`, `apply_label_corrections.py`, `audit/LABEL_AUDIT_PACKET.md`, 30-row/25-group volunteer packet under `results/label_audit/packet/`; never send its parent directory. See `outreach/INDEPENDENT_REVIEW.md`. |
| 2. Adjacent-builder integration use/critique | **first substantive critique received from U1 Doctor and implemented as additive v0.3 schema revision; hanye response pending** | `INTEGRATION_REVIEW.md`, `make_integration_review_packet.py`, generated ten-row input-only packet with labels stripped and attribution included in `results/integration_review_packet/`, targeted send-ready messages in `outreach/SEND_READY_MESSAGES.md` |
| 3. Judge-specific five-minute proof path | **implemented** | `JUDGES.md`, `scripts/judge_smoke.sh`, `verify_frozen_evidence.py`, `results/frozen_evidence_manifest.json`; smoke writes only to a temporary directory and passes locally |
| 4. Benefit + evidence first public rewrite | **revised brief applied by organizer** | `PUBLIC_COPY.md` with 170-word gallery brief, revised forum first screen, captions, metadata correction request |
| 5. Gallery metadata/caption correction | **brief applied; further title change unconfirmed** | `PUBLIC_COPY.md` includes category/tag correction note and four compliant captions |
| 6. Group-aware statistical confidence | **implemented** | `analyze_statistics.py`, `results/statistics/statistical_analysis.md/.json`; cluster bootstrap intervals and paired comparison |
| 7. Controlled reference-frame experiment | **harness implemented; paid run skipped for now** | `run_vision.py --reference-mode strip`, `make_reference_ablation_tasks.py`, `analyze_reference_ablation.py`, `REFERENCE_ARM.md`; no benefit is claimed before running the ablation |
| 8. U1 hard-negative scenario slicing | **implemented** | `tasks/seed/scenario_annotations.jsonl`, `analyze_scenarios.py`, `results/scenarios/u1_scenario_analysis.md/.json` |
| 9. Taxonomy holes / independent events | **completed via acceptance targets plus documented deferral** | `HARDWARE_ACCEPTANCE_TARGETS.md`, `SEED_EXPANSION_CANDIDATES.md`; one plausible independent SKZ underextrusion candidate is documented but deliberately deferred pre-freeze because upstream marks it not independently reviewed |
| 10. No-key evidence explorer / scorecard | **implemented** | `build_evidence_explorer.py`, `results/evidence_explorer.html`, `results/shareable_scorecard.jpg`; browser-tested filters and rendering |
| 11. Vote-window operations campaign | **posted on forum, Discord, Reddit and X** | `VOTE_CAMPAIGN.md`, `outreach/VOTE_POST_DRAFTS.md` |

Note: the table has eleven operational rows because gallery copy and gallery
metadata are tracked separately even though they belong to the same public-copy
workstream. All ten requested improvement themes are covered.

## Remaining evidence gaps

The named audit requests were withdrawn on December 24 after an objection to cold tagging. Do not follow them up. No independent label return is recorded. Integration critique is not label validation. See the [action log](EXTERNAL_ACTIONS.md) for the timeline, including the organizer's brief update and posts. Reference removal remains deferred; it is not the [image-detail comparison](results/seed_detail_ablation_report.md).
