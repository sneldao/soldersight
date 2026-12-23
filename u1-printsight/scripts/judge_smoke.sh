#!/usr/bin/env bash
# Five-minute, no-key judge smoke path. Writes only to a temporary directory.
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PKG_DIR="$(cd "$SCRIPT_DIR/.." && pwd)"
REPO_ROOT="$(cd "$PKG_DIR/.." && pwd)"
OUT_ROOT="${TMPDIR:-/tmp}"
OUT_DIR="$(mktemp -d "$OUT_ROOT/u1-printsight-judge-smoke.XXXXXX")"

cleanup() {
  if [ "${KEEP_SMOKE_OUTPUT:-0}" != "1" ]; then
    rm -rf "$OUT_DIR"
  fi
}
trap cleanup EXIT

cd "$REPO_ROOT"
echo "U1 PrintSight judge smoke"
echo "temporary output: $OUT_DIR"
echo

python3 "$PKG_DIR/selftest.py" --output-dir "$OUT_DIR/selftest"
echo

python3 "$PKG_DIR/verify_frozen_evidence.py" \
  --manifest "$PKG_DIR/results/frozen_evidence_manifest.json"
echo

python3 "$PKG_DIR/validate_tasks.py" "$PKG_DIR/tasks/seed/tasks.jsonl"
echo

python3 "$PKG_DIR/grader.py" \
  --tasks "$PKG_DIR/tasks/seed/tasks.jsonl" \
  --predictions "$PKG_DIR/results/seed_constant_predictions.jsonl" \
                "$PKG_DIR/results/seed_image_diff_predictions.jsonl" \
                "$PKG_DIR/results/seed_nemotron-nebius_predictions.jsonl" \
                "$PKG_DIR/results/seed_glm-flash-nebius_predictions.jsonl" \
  --report "$OUT_DIR/seed_report.md"
echo

python3 - "$OUT_DIR/seed_report.json" <<'PY'
import json
import sys

report = json.load(open(sys.argv[1]))
checks = [
    ("Nemotron exact accuracy", report["nvidia/Nemotron-3.5-Super-VL"]["exact_accuracy"], 0.836),
    ("Nemotron false-alarm rate", report["nvidia/Nemotron-3.5-Super-VL"]["false_alarm_rate"], 0.029),
    ("Nemotron missed print-kill rate", report["nvidia/Nemotron-3.5-Super-VL"]["missed_print_kill_rate"], 0.217),
    ("GLM exact accuracy", report["zai-org/GLM-5.3-Flash"]["exact_accuracy"], 0.754),
    ("GLM false-alarm rate", report["zai-org/GLM-5.3-Flash"]["false_alarm_rate"], 0.176),
    ("GLM missed print-kill rate", report["zai-org/GLM-5.3-Flash"]["missed_print_kill_rate"], 0.0),
]
failed = False
for name, got, expected in checks:
    ok = got == expected
    failed |= not ok
    print(f"{'PASS' if ok else 'FAIL'}  {name}: {got} (expected {expected})")
if failed:
    raise SystemExit("frozen report metric check failed")
PY

echo
echo "Smoke passed. No paid key, network access, repository write, or printer required."
if [ "${KEEP_SMOKE_OUTPUT:-0}" = "1" ]; then
  echo "kept output at: $OUT_DIR"
else
  echo "temporary output will be removed on exit"
fi
