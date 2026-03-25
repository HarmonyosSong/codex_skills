---
name: harmonyos-arkts-quality-gate
description: 用于校验 HarmonyOS `.ets` 变更质量：执行 guardrail、回归与 CI gate，并输出 pass/fail/blocked 结论。Use for validation, findings prioritization, and CI gating.
---

# HarmonyOS ArkTS Quality Gate

## Pattern

- ADK 5-pattern tags: `Reviewer` + `Pipeline`
- Primary pattern: Parallel Checks + Gather
- Secondary pattern: Fail-fast gate for blocking findings

Map to ADK concepts:
- run independent validators
- aggregate into one decision contract

Image alignment:
- `Reviewer`: evaluate code against quality standards and guardrails
- `Pipeline`: scan/test/CI signals into one gate decision

## Goal

Validate HarmonyOS ArkTS changes with reproducible local and CI-oriented checks.

## Input Contract

- repo root
- changed files or target scope
- whether CI wiring is part of request

## Output Contract

- `gate_status`: `pass` / `fail` / `blocked`
- prioritized findings (`blocker`, `major`, `minor`)
- command evidence and log path
- next actions

## Use this skill for

- Running ArkTS guardrail scans on changed code
- Explaining scan findings with file-scoped priority
- Wiring or updating CI checks for HarmonyOS ArkTS changes

## Workflow

1. Load:
   - `../harmonyos-arkts-coding/references/output-guardrails.md`
   - `../harmonyos-arkts-coding/references/ci-integration.md` when CI is involved
2. Run:
   `python3 ../harmonyos-arkts-coding/scripts/arkts_guardrail_check.py --root <project-root>`
3. If shared scripts changed, run:
   `python3 ../harmonyos-arkts-coding/scripts/run_regression_tests.py`
4. Report changed-file findings first, then broader repository noise.
5. Use the CI entrypoint when needed:
   `../harmonyos-arkts-coding/scripts/ci/arkts_skill_ci_gate.sh`

## Fail-Fast Rules

- If guardrail script cannot run, return `blocked` with environment reason.
- If blocker findings exist in touched files, return `fail` even when unrelated tests pass.
- Do not hide blocker findings behind repository-wide noise.

## Loop Trigger

Allow one quick rerun after fixes when:
- command previously failed due to transient environment issues
- or touched-file blocker count dropped after patch

## Scope boundary

- This skill validates and gates.
- It does not decide official rules or implement feature code.
