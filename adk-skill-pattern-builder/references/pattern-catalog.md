# Pattern Catalog

## Tool Wrapper

- Purpose: Inject domain/library knowledge on demand.
- Typical files: `SKILL.md` + `references/*.md`
- Minimum contract:
  - source-of-truth policy
  - retrieval order
  - fallback policy
- Anti-pattern: putting all domain docs directly in `SKILL.md`.

## Generator

- Purpose: Produce structured output from templates.
- Typical files: `SKILL.md` + `assets/template.*` + optional style guide in `references/`.
- Minimum contract:
  - what to generate
  - template path
  - formatting/quality rules
- Anti-pattern: free-form output with no stable structure.

## Reviewer

- Purpose: Evaluate artifacts against explicit standards.
- Typical files: `SKILL.md` + `references/review-checklist.md`
- Minimum contract:
  - severity model
  - evidence requirements
  - output format
- Anti-pattern: generic feedback without criteria or evidence.

## Inversion

- Purpose: Ask/derive constraints before acting.
- Typical files: `SKILL.md` + discovery question list in `references/` (optional).
- Minimum contract:
  - discovery questions
  - constraints questions
  - synthesis confirmation step
- Anti-pattern: generating output before requirements are clear.

## Pipeline

- Purpose: Enforce multi-step workflow with gates.
- Typical files: `SKILL.md` + optional scripts for step automation.
- Minimum contract:
  - explicit ordered steps
  - gate conditions
  - stop/fail behavior
- Anti-pattern: skipping validation or collapsing all steps into one.
