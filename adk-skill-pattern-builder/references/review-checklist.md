# Skill Review Checklist

## Trigger Quality

- `name` is valid hyphen-case and <= 64 chars.
- `description` clearly states what + when-to-use.
- No ambiguous trigger phrasing.

## Pattern Quality

- `## Pattern` exists.
- ADK tags are explicitly listed.
- Selected patterns are reflected in workflow and resources.

## Contract Quality

- `## Input Contract` exists and is concrete.
- `## Output Contract` exists and is concrete.
- `## Gates` (or equivalent stop rules) exist for risky workflows.

## Resource Quality

- `references/` used for heavy static knowledge.
- `assets/` used for templates when output structure matters.
- `scripts/` used for deterministic repeated operations.

## Validation Quality

- `quick_validate.py` passes.
- Pattern conformance script passes or has justified warnings.
