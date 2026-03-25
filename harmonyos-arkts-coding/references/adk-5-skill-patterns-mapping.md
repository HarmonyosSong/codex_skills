# ADK 5 Skill Design Patterns Mapping (HarmonyOS Skills)

## Source Pattern Set

- Tool Wrapper: library expertise on demand
- Generator: structured output from templates
- Reviewer: evaluate against standards
- Inversion: interview before acting
- Pipeline: multi-step workflow

## Local Skill Mapping

- `harmonyos-arkts-version-gate`: Inversion + Pipeline
- `harmonyos-arkts-doc-rules`: Tool Wrapper + Reviewer
- `harmonyos-arkts-coding`: Pipeline + Inversion
- `harmonyos-arkts-quality-gate`: Reviewer + Pipeline
- `harmonyos-hvigor-build-triage`: Tool Wrapper + Reviewer + Pipeline
- `harmonyos-crash-log-analysis`: Inversion + Reviewer + Pipeline + Generator + Tool Wrapper
- `arkts-code-review-orchestrator`: Reviewer + Pipeline + Generator
- `ios-oc-to-arkts`: Generator + Pipeline + Inversion

## Practical Rule

- Prefer one primary pattern and up to two secondary patterns for narrow skills.
- Allow full pattern composition only for end-to-end diagnostic skills (for example crash analysis).
- Keep SKILL.md concise; move details to references/scripts and load on demand.
