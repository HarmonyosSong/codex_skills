---
name: harmonyos-arkts-version-gate
description: 用于在 ArkTS 开发前检测 HarmonyOS 工程模型（Stage/FA）与 target API，作为第一道兼容性门。Use when compatibility, decorators, or version support is uncertain.
---

# HarmonyOS ArkTS Version Gate

## Pattern

- ADK 5-pattern tags: `Inversion` + `Pipeline`
- Primary pattern: Deterministic Router Gate
- Secondary pattern: Handoff contract to doc/coding skills

Map to ADK concepts:
- lightweight classifier/router before expensive steps

Image alignment:
- `Inversion`: interview/check constraints before coding starts
- `Pipeline`: produce handoff contract for downstream skills

## Goal

Resolve model/API compatibility before coding or rule interpretation.

## Input Contract

- repo root path

## Output Contract

- `model`: Stage / FA / mixed / unknown
- `target_api`: integer or `unknown`
- `assumption_required`: true/false
- `evidence_files`: config paths used
- `next_skill`: recommended handoff

## Use this skill for

- Confirming Stage / FA / mixed project model
- Detecting target API from local config
- Blocking ArkTS changes that may exceed current API support

## Workflow

1. Load `../harmonyos-arkts-coding/references/version-gate.md`.
2. Run:
   `python3 ../harmonyos-arkts-coding/scripts/detect_harmonyos_target.py --root <project-root>`
3. Report:
   - `model`
   - `target_api`
   - `assumption_required`
   - evidence files
4. If support is still unclear, pair with
   `../harmonyos-arkts-doc-rules/SKILL.md`.
5. Do not approve APIs above the detected target.

## Gate Outcome Rules

- If `target_api` is unknown, mark output as assumption-based and block risky API decisions.
- If mixed model is detected, require explicit module-level scope before code edits.
- Always hand off to coding/doc skill with the structured output contract.

## Scope boundary

- This skill decides compatibility.
- It does not implement code changes.
