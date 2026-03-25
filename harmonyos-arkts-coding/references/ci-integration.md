# CI Integration

## Goal

Run HarmonyOS skill checks automatically before PR merge and block merge on policy violations.

## CI gate behavior

Use:
- `scripts/ci/arkts_skill_ci_gate.sh`

The gate executes:
1. Regression tests (`run_regression_tests.py`)
2. Target detection (`detect_harmonyos_target.py`)
3. Guardrail scan (`arkts_guardrail_check.py`)

Default blocking policy:
- block on `error` findings
- allow `warning` findings

Optional strict policy:
- set `ARKTS_GUARDRAIL_POLICY=error-and-warning`

## Environment variables

- `ARKTS_GUARDRAIL_POLICY`
  - `error-only` (default)
  - `error-and-warning`
- `ARKTS_GUARDRAIL_MAX_FINDINGS`
  - default `200`
- `ARKTS_SKILL_ARTIFACT_DIR`
  - default `<project-root>/.ci-artifacts/arkts-skill`

## Local dry run

```bash
bash ~/.codex/skills/harmonyos-arkts-coding/scripts/ci/arkts_skill_ci_gate.sh /path/to/project
```

## CI templates

Use templates from:
- `assets/ci-templates/github-actions-pr-gate.yml`
- `assets/ci-templates/gitlab-pr-gate.yml`
- `assets/ci-templates/jenkinsfile-pr-gate.groovy`

Note:
- Template paths assume the CI runner can access `~/.codex/skills/harmonyos-arkts-coding`.
- If runner cannot access this path, copy the skill scripts into repository-local tooling folder and adjust paths in templates.
