---
name: harmonyos-arkts-doc-rules
description: 用于通过 Context7 检索官方 HarmonyOS ArkTS/ArkUI 规则，并输出可执行约束（hard_rules/prohibited/version_limits）。Use for doc-backed syntax, decorator, and API decisions.
---

# HarmonyOS ArkTS Doc Rules

## Pattern

- ADK 5-pattern tags: `Tool Wrapper` + `Reviewer`
- Primary pattern: Retrieval + Normalization
- Secondary pattern: Confidence loop (single retry with narrower query)

Map to ADK concepts:
- tool-backed retrieval step
- deterministic post-processing into policy contract

Image alignment:
- `Tool Wrapper`: wrap official HarmonyOS source retrieval via Context7
- `Reviewer`: evaluate candidate rules and keep only enforceable constraints

## Goal

Use official HarmonyOS sources to produce actionable rules that downstream coding skills can apply directly.

## Input Contract

- question or code/API target
- detected target API/model when available

## Output Contract

Return rules in this structure:
- `hard_rules`: must follow
- `prohibited`: must avoid
- `version_limits`: API floor/ceiling statements
- `advice`: non-blocking recommendations
- `sources`: official links used
- `confidence`: high/medium/low with reason

## Use this skill for

- Official ArkTS / ArkUI rule lookup
- Version-sensitive syntax or decorator questions
- API usage that needs source-backed guidance

## Workflow

1. Load:
   - `../harmonyos-arkts-coding/references/rule-sources.md`
   - `references/rule-review-checklist.md`
2. Use Context7 only with the official HarmonyOS guides source.
3. Extract only enforceable rules relevant to the task:
   - required syntax
   - prohibited patterns
   - version limits
   - explicit best practices
4. Validate extracted rules against `references/rule-review-checklist.md`.
5. Separate hard rules from style suggestions.
6. If docs are missing, ask for excerpts instead of browsing the web directly.

## Confidence Loop

Run one additional retrieval pass only when:
- key API/decorator legality is still unknown
- or sources disagree

Second pass must use narrower keywords from exact symbol names.

## Scope boundary

- This skill gathers and interprets official rules.
- It does not edit code unless another coding skill is also in play.
