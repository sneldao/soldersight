# Independent label-audit plan

The pilot's largest evidence gap is that labels are agent-assisted rather than
independently adjudicated. The repository now contains tooling for a small,
blind, stratified external audit rather than pretending that gap away.

## Generate the packet

```bash
python3 u1-printsight/make_label_audit_packet.py \
  --tasks u1-printsight/tasks/seed/tasks.jsonl \
  --out u1-printsight/results/label_audit \
  --sample-size 30
```

This creates:

- `results/label_audit/packet/` — blind contact sheets, instructions,
  attribution/license notice, and a response CSV template suitable for sending
  to an auditor;
- `results/label_audit/maintainer_key/` — mapping from audit IDs to current
  labels. **Do not send this directory to the auditor.**

The deterministic sample covers every current defect class, U1 and SKZ printer
domains, frame/frame-pair modalities, and as many independent source groups as
possible within 30 rows.

The generator also writes `results/label_audit/u1_label_audit_packet.zip`.
The ZIP contains instructions, attribution, blind assets, contact sheets, and
audit-ID-renamed images — but not the maintainer key. It is recreated from
scratch on each generation so stale files cannot accumulate.

## What counts as success

The desired outcome is not “100% agreement.” It is a publishable measurement:

1. auditor returns labels blind;
2. agreement and Cohen's kappa are computed;
3. every disagreement is adjudicated visually;
4. label corrections are committed with rationale;
5. frozen predictions are regraded if any ground truth changes;
6. both the pre-audit and post-audit reports remain visible.

High agreement strengthens the seed. Low agreement is still useful evidence:
it means the benchmark needs clearer definitions, better images, or expert
adjudication before strong claims.

## Score a returned audit

```bash
python3 u1-printsight/analyze_label_audit.py \
  --key u1-printsight/results/label_audit/maintainer_key/audit_key.csv \
  --responses path/to/returned_audit.csv \
  --out u1-printsight/results/label_audit/analysis
```

## Current status

The packet generator and scoring harness exist. No independent external audit
response has yet been received, so current benchmark labels remain
agent-assisted pilot labels.
