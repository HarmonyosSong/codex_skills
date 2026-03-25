---
name: harmonyos-arkts-coding
description: 用于 HarmonyOS ArkTS/ArkUI `.ets` 实现与改动，按门控流程执行（version-gate 到 doc-rules 到 coding 到 quality-gate）。Use for implementation, focused bugfixes, and TS-to-ArkTS rewrites.
---

# HarmonyOS ArkTS Coding

## Pattern

- ADK 5-pattern tags: `Pipeline` + `Inversion`
- Primary pattern: Sequential Pipeline (gated)
- Secondary pattern: Optional Parallel Sidecar Reads (non-blocking context collection)

Map to ADK concepts:
- preflight gate (`version-gate`)
- policy retrieval (`doc-rules`)
- implementation stage
- validation stage (`quality-gate`)

Image alignment:
- `Pipeline`: strict multi-step flow from gate to validation
- `Inversion`: resolve missing constraints before writing code

## Goal

Keep scope narrow: produce safe ArkTS code edits aligned with detected API/model and official rules.

## Input Contract

- target files or feature scope
- repo root
- detected project API/model (or permission to run version gate)

## Output Contract

- minimal patch set
- assumptions list (only when unavoidable)
- validation status (`pass` / `partial` / `blocked`) with evidence

## Use this skill for

- Writing or editing `.ets` / ArkTS / ArkUI code
- Small ArkTS bugfixes in existing HarmonyOS modules
- Refactoring TypeScript-style code into ArkTS-compliant code

## Do not use this skill alone for

- Target API / Stage-FA detection:
  use `$harmonyos-arkts-version-gate`
- Official guide lookup or doc-backed rule extraction:
  use `$harmonyos-arkts-doc-rules`
- Guardrail scan or CI gating:
  use `$harmonyos-arkts-quality-gate`

## Minimal workflow

1. If model/API is unclear, stop and use
   `../harmonyos-arkts-version-gate/SKILL.md`.
2. If syntax, decorator, or API support is uncertain, use
   `../harmonyos-arkts-doc-rules/SKILL.md`.
3. Before editing, load:
   - `references/output-guardrails.md`
   - `references/task-playbooks.md`
4. Make the smallest code change consistent with the project.
5. Run guardrail validation when changes are non-trivial, then use
   `../harmonyos-arkts-quality-gate/SKILL.md`.

## Decision Gates

- Stop and escalate to `version-gate` if detected/assumed API is inconsistent.
- Stop and escalate to `doc-rules` if decorator/API legality is uncertain.
- Block merge-ready output when guardrail violations remain unresolved.

## Loop Trigger

Run one focused fix loop when:
- validation returns <= 5 concrete actionable findings
- and each finding maps to touched files

If findings are broad repo noise, report and stop instead of looping blindly.

## Shared references

- `references/output-guardrails.md`
- `references/task-playbooks.md`

## Shared scripts

- `scripts/detect_harmonyos_target.py`
- `scripts/arkts_guardrail_check.py`
- `scripts/run_regression_tests.py`
