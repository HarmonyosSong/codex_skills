---
name: arkts-code-review-orchestrator
description: 用于 HarmonyOS ArkTS/ArkUI 代码评审编排：并行审查 `.ets` 文件并聚合为统一 Markdown 报告。Use for parallel fan-out/gather code review with readability, reliability, and performance findings.
---

# ArkTS Code Review Orchestrator

## Pattern

- ADK 5-pattern tags: `Reviewer` + `Pipeline` + `Generator`
- Primary pattern: Parallel Fan-Out / Gather
- Secondary pattern: Targeted Loop Refinement

Map to ADK concepts:
- `ParallelAgent`: run independent reviewers in parallel
- `SequentialAgent`: aggregate and normalize outputs
- `LoopAgent`: rerun only unresolved high-severity slices when needed

Image alignment:
- `Reviewer`: evaluate code against checklist standards
- `Pipeline`: preflight -> parallel review -> aggregate -> optional refine
- `Generator`: emit strict final Markdown template

## Goal

Split one review task into specialized parallel reviewers, then merge findings into a deterministic report format with evidence.

## Input Contract

Provide one of:
- `--module <module-name>`
- `--path <module-dir>`

Optional:
- `--root <repo-root>` (default `.`)
- `--force` (overwrite existing `.orchestrator`)

## Output Contract

- `.orchestrator/results/agent-01.md`
- `.orchestrator/results/agent-02.md`
- `.orchestrator/results/agent-03.md`
- `.orchestrator/final_report.md`

Final report must:
- follow `references/output-template.md`
- include severity ordering
- include `path:line` evidence for each finding

## Workflow

### 1) Initialize review scope (deterministic preflight)

Choose either a module name or a directory path. Only .ets files are scanned.

```bash
python3 scripts/orchestrate_arkts_review.py init --module <module-name> --root .
```

Or:

```bash
python3 scripts/orchestrate_arkts_review.py init --path <module-dir> --root .
```

Defaults:
- Output dir: `.orchestrator`
- Excluded dirs: `.git`, `.orchestrator`, `node_modules`, `oh_modules`, `build`, `dist`

Use `--force` to overwrite an existing `.orchestrator` directory.

### 2) Run parallel reviewers (fan-out)

```bash
python3 scripts/orchestrate_arkts_review.py run --cli "codex" --prompt-flag -p --max-concurrency 3
```

Guidance:
- Keep `--max-concurrency` between 2 and 4.
- Adjust `--cli` and `--prompt-flag` to match your CLI.
- Results are saved to `.orchestrator/results/` and `.orchestrator/final_report.md`.

### 3) Run one-shot mode when setup is clear

```bash
python3 scripts/orchestrate_arkts_review.py all --module <module-name> --root . --cli "codex"
```

## Agent Roles

- agent-01: readability + maintainability
- agent-02: reliability + ArkTS language risks (null pointer, exception handling, type safety)
- agent-03: performance + complexity (rendering, state updates, memory, time complexity)
- agent-04: aggregator (gather + normalize + final template)

## Gather Rules (Aggregator)

- Deduplicate findings by same root cause and same `path:line`.
- Keep higher severity when duplicates conflict.
- Preserve disagreements as `Open Question` instead of averaging.
- Reject findings without concrete evidence.

## Loop Refinement Trigger

Run a focused second pass only when any of these is true:
- high severity finding has weak evidence
- two reviewers conflict on severity/root cause
- aggregator marks `evidence insufficient` for a critical path

Second pass scope must be limited to affected files only.

## Evidence and Output Rules

- Evidence must include `path/to/file.ets:line` plus a snippet (<= 5 lines).
- Do not speculate. If evidence is missing, write "evidence insufficient/unable to locate".
- Only scan files listed in `.orchestrator/input/files.txt`.
- Final output must be Markdown and must follow `references/output-template.md` exactly.

## References

- Use `references/arkts-arkui-checklist.md` for ArkTS/ArkUI checks.
- Use `references/output-template.md` for the report format.

## Manual Fallback

If parallel CLI execution is unavailable, run the task prompts in `.orchestrator/agent_tasks/` one by one,
save their outputs into `.orchestrator/results/` with the expected filenames, then run the aggregator task.
