---
name: adk-skill-pattern-builder
description: 用于按 ADK 五种模式（Tool Wrapper、Generator、Reviewer、Inversion、Pipeline）设计或重构 skill。Use when creating/upgrading SKILL.md with pattern tags, contracts, gates, and validation.
---

# ADK Skill Pattern Builder

## Pattern

- ADK 5-pattern tags: `Inversion` + `Pipeline` + `Reviewer` + `Generator` + `Tool Wrapper`
- This is a meta-skill that applies all five patterns to build higher-quality skills.

## Goal

Make every target skill pattern-driven, resource-structured, and validation-ready.

## Input Contract

- target skill path (new or existing)
- user examples and expected outcomes
- preferred installation path (default `~/.codex/skills`)

## Output Contract

- updated/new skill folder
- `SKILL.md` with explicit pattern tags and execution flow
- selected `references/`, `assets/`, and `scripts/` files according to pattern mix
- validation summary (`quick_validate` + pattern conformance check)

## Workflow

1. Discovery (`Inversion`):
   - identify problem, users, and scale/complexity
   - identify constraints (tools, format, determinism, risk)
2. Pattern selection:
   - choose one primary pattern and up to two secondary patterns
   - use `references/pattern-selection-matrix.md`
3. Resource design:
   - `Tool Wrapper` -> `references/` rules and conventions
   - `Generator` -> `assets/` templates and style guidance
   - `Reviewer` -> checklist and scoring/report contract
   - `Inversion` -> discovery questions and synthesis section
   - `Pipeline` -> ordered steps with explicit gates
4. Author `SKILL.md` from `references/skill-blueprint.md`.
5. Validate:
   - `python3 /Users/tal/.codex/skills/.system/skill-creator/scripts/quick_validate.py <skill-path>`
   - `python3 scripts/check_pattern_conformance.py --skill-path <skill-path>`
6. Iterate only on failed checks or missing contracts.

## Hard Rules

- Do not ship a skill without `## Pattern`, `## Input Contract`, and `## Output Contract`.
- Keep `SKILL.md` concise; move heavy details to `references/`.
- Use scripts for repeated deterministic work.
- Do not force resource folders for patterns that are not selected.

## Resources

- `references/pattern-catalog.md`
- `references/pattern-selection-matrix.md`
- `references/skill-blueprint.md`
- `references/review-checklist.md`
- `assets/skill-template.md`
- `scripts/check_pattern_conformance.py`
