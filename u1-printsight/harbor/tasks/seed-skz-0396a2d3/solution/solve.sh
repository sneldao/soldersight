#!/bin/bash

# Oracle reference solution: write the ground-truth output.
mkdir -p /logs/artifacts
cat > /logs/artifacts/output.json <<'EOF'
{
  "defect_type": "underextrusion",
  "severity": "recoverable",
  "action": "inspect",
  "confidence": 1.0,
  "evidence": "oracle reference solution"
}
EOF
