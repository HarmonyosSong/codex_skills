#!/usr/bin/env bash

set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
SKILL_ROOT="$(cd "${SCRIPT_DIR}/../.." && pwd)"

PROJECT_ROOT="${1:-${PROJECT_ROOT:-.}}"
PROJECT_ROOT="$(cd "${PROJECT_ROOT}" && pwd)"

GUARDRAIL_POLICY="${ARKTS_GUARDRAIL_POLICY:-error-only}"  # error-only | error-and-warning
MAX_FINDINGS="${ARKTS_GUARDRAIL_MAX_FINDINGS:-200}"
ARTIFACT_DIR="${ARKTS_SKILL_ARTIFACT_DIR:-${PROJECT_ROOT}/.ci-artifacts/arkts-skill}"

mkdir -p "${ARTIFACT_DIR}"

echo "[arkts-skill-ci] project_root=${PROJECT_ROOT}"
echo "[arkts-skill-ci] policy=${GUARDRAIL_POLICY}"
echo "[arkts-skill-ci] artifact_dir=${ARTIFACT_DIR}"

echo "[arkts-skill-ci] step 1/3: regression tests"
python3 "${SKILL_ROOT}/scripts/run_regression_tests.py" | tee "${ARTIFACT_DIR}/regression.log"

echo "[arkts-skill-ci] step 2/3: target detection"
python3 "${SKILL_ROOT}/scripts/detect_harmonyos_target.py" --root "${PROJECT_ROOT}" --json \
  > "${ARTIFACT_DIR}/target.json"

echo "[arkts-skill-ci] step 3/3: guardrail scan"
python3 "${SKILL_ROOT}/scripts/arkts_guardrail_check.py" --root "${PROJECT_ROOT}" --json \
  --max-findings "${MAX_FINDINGS}" > "${ARTIFACT_DIR}/guardrail.json"

python3 - "${ARTIFACT_DIR}/guardrail.json" "${GUARDRAIL_POLICY}" <<'PY'
import json
import sys

path = sys.argv[1]
policy = sys.argv[2]

with open(path, "r", encoding="utf-8") as f:
    data = json.load(f)

summary = data.get("summary", {})
errors = int(summary.get("error", 0))
warnings = int(summary.get("warning", 0))

print(f"[arkts-skill-ci] summary: error={errors} warning={warnings}")

visible = data.get("visible_findings", [])
if visible:
    print("[arkts-skill-ci] top findings:")
    for item in visible[:10]:
        print(
            f"  - [{item.get('level', '').upper()}] "
            f"{item.get('path')}:{item.get('line')} "
            f"{item.get('rule')}"
        )

if policy not in {"error-only", "error-and-warning"}:
    print(f"[arkts-skill-ci] invalid policy: {policy}", file=sys.stderr)
    sys.exit(3)

if errors > 0:
    print("[arkts-skill-ci] gate failed: error findings detected", file=sys.stderr)
    sys.exit(2)

if policy == "error-and-warning" and warnings > 0:
    print("[arkts-skill-ci] gate failed: warning findings detected under strict policy", file=sys.stderr)
    sys.exit(2)

print("[arkts-skill-ci] gate passed")
PY
