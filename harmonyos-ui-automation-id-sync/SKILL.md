---
name: harmonyos-ui-automation-id-sync
description: 用于对齐鸿蒙与 iOS UI 自动化标识：扫描 ArkTS `.id()`、校验命名并维护《UI自动化所有交互按钮命名规则_鸿蒙.md》。Use for add/verify/audit/sync of automation identifiers and coverage diff reporting.
---

# HarmonyOS UI Automation ID Sync

## Pattern

- ADK 5-pattern tags: `Tool Wrapper` + `Reviewer` + `Pipeline` + `Generator`

Image alignment:
- `Tool Wrapper`: wrap `.id()` inventory and naming checks via scripts.
- `Reviewer`: evaluate each row against naming standard and evidence rules.
- `Pipeline`: iOS baseline load -> Harmony scan -> classify -> table update -> summary.
- `Generator`: produce a deterministic synced markdown table and delta summary.

## Goal

Keep HarmonyOS automation IDs evidence-based, iOS-aligned, and easy for UI test teams to consume.

## Minimal Workflow

1. Load:
   - `references/maintenance-playbook.md`
   - `../../UI自动化所有交互按钮命名规则.md`
   - `../../UI自动化所有交互按钮命名规则_鸿蒙.md`
2. Extract all ArkTS `.id()` usage:
   - `scripts/extract_ids_from_ets.sh <repo_root> > /tmp/harmony_ids.tsv`
3. Validate naming format:
   - `scripts/check_id_pattern.sh /tmp/harmony_ids.tsv`
4. For each iOS row, classify HarmonyOS status:
   - `已接入`: ID exists with `path:line` evidence
   - `未接入`: expected but not found yet
   - `无法接入`: architecture or platform constraints, with concrete reason
5. Update `UI自动化所有交互按钮命名规则_鸿蒙.md`:
   - Keep row order consistent with iOS table
   - Keep `文件路径` as relative path + line number
6. Report:
   - What changed
   - Newly added IDs
   - Remaining `未接入/无法接入` counts by module

## Hard Rules

- Do not change iOS baseline row order.
- Do not invent IDs, files, or line numbers.
- Use exact reason categories from `references/maintenance-playbook.md`.
- Prefer the smallest possible doc edit that preserves table consistency.

## Shared Scripts

- `scripts/extract_ids_from_ets.sh`
- `scripts/check_id_pattern.sh`
