#!/bin/bash

# Oracle reference solution: write the ground-truth output.
mkdir -p /logs/artifacts
cat > /logs/artifacts/output.json <<'EOF'
{
  "defect_type": "none",
  "severity": "none",
  "action": "continue",
  "confidence": 1.0,
  "evidence": "oracle reference solution"
}
EOF
