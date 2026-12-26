# Independent review: who should stop the machine?

**First wave, 2026-12-26 UTC:** HeyPCB emailed; 3DQue email bounced. The [layer 5 vs 500 question](https://discord.com/channels/766125831092568085/766353575210647609/1586221809479458847) is in 3D Print Farms #general. Do not cross-post. See the [outreach log](../EXTERNAL_ACTIONS.md) before contacting anyone. Seek a counterexample we can publish, not votes, endorsements, funding or an integration sale. Keep three kinds of evidence separate: a blind label return, a challenge to the decision policy, and a reproducible score check. A company reply is not an independent audit.

## What to send, and to whom

- **Blind review:** recruit experienced FFF operators through a general opt-in invitation in a maker space or print-farm group with moderator permission. No notebook link, example outcomes, scorecard, repo or model names. The previous named forum requests were [withdrawn](../EXTERNAL_ACTIONS.md); do not revive them, cold-tag people or DM members.
- **Print workflow review:** share [the Kaggle replay](https://www.kaggle.com/code/papajams/when-92-accuracy-isn-t-enough-3d-printer-ai) with monitoring teams. Ask for one error in the assumptions, not private data. A different threshold is not evidence that a model is safer. We did not test any of these companies' products.
- **PCB review:** lead with [SolderSight's 1,127-task inspection study](https://github.com/sneldao/soldersight/tree/main/eval), not a pitch for a 3D printer. Design checks before fabrication and visual inspection after fabrication are different. Transfer the question: when should a system defer to a human? PCB reviewers cannot certify print labels.

## Two-week sequence

1. **Day 0:** record the notebook version and [pilot report](../results/seed_frontier_report.md). Check for recent replies and channel rules. Confirm permission before posting or sending. Start an opt-in operator invitation separately from any results discussion.
2. **Days 1-3:** start small: one relevant HeyPCB hardware question and one 3DQue routing request. Do not mention a competitor in either. If a technical question is unwelcome, stop. No attachments on first contact.
3. **Days 4-7:** use the second wave only for unanswered questions. Ask Flux about evidence, Quilter about replay, and choose **one** of Obico or SimplyPrint for temporal critique. Avoid identical cross-posts. Select a non-vendor reviewer who has not contributed to PrintSight for the independent replay.
4. **Days 8-14:** one follow-up at most after seven days for a team that opted in; none for silent community members or withdrawn asks. Close the round with results, dissent and unresolved questions. If no one responds, say so. No response is not agreement.

## Reviewer shortlist and routes

These are public routes to check, not introductions or commitments. Use an existing relationship if available. A support mailbox is for routing only, not unsolicited packets.

| Team | Evidence of fit and first route | Specific question to test |
| --- | --- | --- |
| HeyPCB | [KiCad checks and export](https://heypcb.ai/about); [Canvas description](https://heypcb.ai/shipit). Use [Explore](https://heypcb.ai/explore) only if hardware questions are welcome. | With our [Bench QC camera-board concept](../../heypcb/board-brief.md), what checks establish that a suspected open is real and not a reflection? The brief is a design concept, not evidence of hardware performance. |
| 3DQue | [AutoFarm3D / QuinlyVision](https://www.3dque.com/autofarm3d); [community Discord via Contact Us](https://www.3dque.com/contact-us). Check rules first. The listed email bounced and X blocks this DM request. | Should a late pause on a nearly complete job cost the same as an early one? Which cost term is missing? |
| Flux | [Design review and contact options](https://www.flux.ai/p/workflows/pcb-design-review); use Partner Inquiries or request routing to engineering review. | What evidence should accompany a proposed correction before an engineer approves it? |
| Quilter | [Fair benchmark method](https://www.quilter.ai/blog/a-data-driven-look-at-pcb-layout-efficiency-in-2026-quilter-ai-vs-altium-vs-kicad); [feedback route](https://www.quilter.ai/blog/fab-for-free): hello@quilter.ai. | What trial record or matched baseline is missing for a reproducible comparison? |
| Obico | [False alarms](https://www.obico.io/docs/user-guides/failure-detection-false-alarms/) and [community route](https://www.obico.io/docs/user-guides/contact-us-for-support/). Ask moderators first; not premium support. | When should repeated alerts about the same geometry count as one nuisance incident? |
| SimplyPrint | [Time-dependent detection and actions](https://help.simplyprint.io/en/article/the-simplyprint-ai-failure-detection-feature-1blpac7/); [community](https://simplyprint.io/discord). | When does waiting for more evidence become a missed intervention? |

## First messages

**Operator call, no links or spoilers**

> Do you run FFF printers and sometimes have to decide whether to interrupt a job? I'm looking for volunteers for a 20-30 minute blind review of 30 camera examples. You can flag uncertainty. No account access, printing or installation. Please opt in before viewing project results. I'll share the instructions privately and agree on how to report your feedback before starting.

**HeyPCB Canvas, hardware question only**

> I'm designing a bench inspection camera around an OV2640 and an LED ring. A glint can look like a gap in a trace. Before treating that as an open, would you change the light, compare to the layout, or require a continuity test? What would make you refuse to decide from the image alone?

**3DQue, subject: What does a false stop cost a print farm?**

> Could you route a short question to someone who handles farm alerts? I built a public [offline replay](https://www.kaggle.com/code/papajams/when-92-accuracy-isn-t-enough-3d-printer-ai) of six vision models. With illustrative prices, two models tie when one missed pause costs eight needless inspections. We charge the same for a miss early or late in a job. Can you give one example where that assumption reverses the decision? A hypothetical is fine; no customer or production data needed.

**Flux, subject: When should an inspection result stay unresolved?**

> In [SolderSight](https://github.com/sneldao/soldersight/tree/main/eval) we score pass, rework or scrap from board imagery. Your review workflow connects findings to design objects. What evidence would you require before acting on a suspected short, and when should the correct result be “needs review”? One concrete example would help us test the grading policy.

**Quilter, subject: One missing record in a hardware benchmark?**

> Your benchmarking guide's common starting point and finish line caught my attention. Our [PCB study](https://github.com/sneldao/soldersight/tree/main/eval) tests inspection, not routing. If you were trying to reproduce a whole-board versus crop comparison, what one missing control would make you reject it? I'd welcome a critical answer rather than a testimonial.

**Monitoring community, choose one question**

> I'm testing how to score a print monitor over time rather than frame by frame. [The current pilot](https://www.kaggle.com/code/papajams/when-92-accuracy-isn-t-enough-3d-printer-ai) doesn't solve this. If you monitor jobs, what is one example where the following rule would be wrong?

- Obico: “Count every repeated alert as a separate false alarm.”
- SimplyPrint: “A request to inspect is always a miss when a pause was required, even if the next frame triggers the pause.”

**Independent notebook reviewer**

> Can you replay section 3 offline, keeping extra pause at 4 and skipped inspection at 2? Try missed-pause prices 4, 8 and 12. Send the two leading candidates in the opening example, their losses at each price and one assumption you'd challenge. If the result doesn't reproduce, please include the notebook version and first failing cell.

## What counts as evidence

- **Blind return:** aim for two independent operators and a separate adjudicator. Before sending, ask about prior exposure, relevant affiliations and permission to publish anonymized findings. If already exposed, record as nonblind critique. Send only the attributed ZIP generated by the [blind audit instructions](../audit/LABEL_AUDIT_PACKET.md); verify the archive has no key or identifying row metadata. No links to answers. Keep returns independent until locked. Report coverage, disagreements, ambiguity and agreement by field, not just a favorable average. Preserve both pre- and post-adjudication scores.
- **Method critique:** aim for one print-specific counterexample and one PCB evidence requirement. Record the old rule, counterexample, proposed change and what would disprove it. Vendor input is attributed as such, not validation. For willing adapter builders, offer the [input-only integration packet](../INTEGRATION_REVIEW.md), never a maintainer key.
- **Reproduction:** ask a non-vendor to return results before showing this check: Sonnet / Gemini losses at 4, 8, 12 are **6/10, 10/10, 14/10**. This verifies the calculator, not raw inference, pilot labels or field reliability. Don't prime reviewers with the answer key.
- **Reporting:** keep contact details and unapproved quotes out of git. Log a pseudonymous reviewer ID, role, affiliations, prior exposure, artifact version, channel, date, consent, response, resolution and retest link. Get separate permission before naming people or companies. No private holdout, proprietary boards or customer imagery. Keep a public change log even when a critique is rejected, with reasons.
