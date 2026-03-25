---
name: harmonyos-hvigor-build-triage
description: 用于运行并诊断 HarmonyOS hvigor/hvigorw 构建，提取关键报错并给出可执行修复建议。Use for build execution, log triage, and stacktrace-based rerun guidance.
---

# HarmonyOS Hvigor Build Triage

## Pattern

- ADK 5-pattern tags: `Tool Wrapper` + `Reviewer` + `Pipeline`
- Primary pattern: Diagnose Loop
- Secondary pattern: Deterministic parser tool

Map to ADK concepts:
- repeated loop until diagnostic confidence threshold
- tool-driven analysis instead of free-form reading

Image alignment:
- `Tool Wrapper`: wrap hvigor build and parser script usage
- `Reviewer`: evaluate logs against known build-error standards
- `Pipeline`: run build -> analyze -> optional rerun -> final recommendation

## Goal

Run hvigor builds, capture the full log, and output:
- Build command and status
- Deduplicated error findings (prefer real error semantics over noisy plugin paths)
- Actionable fix suggestions

## Input Contract

- project root or existing log file
- optional custom hvigor command

## Output Contract

- executed command
- exit code
- log path
- top findings
- fix suggestions
- rerun recommendation (`stacktrace_required`: true/false)

## Workflow

1. Locate the HarmonyOS project root.
- Prefer a directory containing `build-profile.json5` and `hvigorfile.ts`.

2. Choose build command.
- Default app build:
  - `hvigorw assembleApp --no-daemon --no-stacktrace`
- Module HAR build:
  - `hvigorw assembleHar --mode module -p module=<module>@default -p product=default --no-daemon --no-stacktrace`
- If diagnostics are insufficient, rerun with `--stacktrace`.

3. Run triage script.
- Run + analyze:
  - `python3 scripts/hvigor_build_triage.py --project-root <repo-root>`
- Run with custom command:
  - `python3 scripts/hvigor_build_triage.py --project-root <repo-root> --command "hvigorw assembleApp --no-daemon --stacktrace"`
- Analyze existing log only:
  - `python3 scripts/hvigor_build_triage.py --analyze-log /tmp/hvigor-build-xxxx.log`

4. Report results.
- Findings first (top errors + evidence).
- Classify findings severity as `blocker` / `major` / `minor`.
- Then provide fix suggestions mapped to likely causes.
- Always include log path for reproducibility.

5. Loop once if diagnostics are weak.
- Trigger:
  - no concrete error extracted, or
  - only wrapper errors without source lines
- Action:
  - rerun build with `--stacktrace`
  - rerun triage and report deltas

## Notes

- Keep output concise and action-oriented.
- State build failure explicitly when exit code is non-zero.
- If there is no clear error line, recommend `--stacktrace` rerun.
