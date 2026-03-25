---
name: harmonyos-crash-log-analysis
description: 用于分析 HarmonyOS 崩溃/卡死日志（AppFault/AppFreeze/native/ArkTS/hilog），先走官方文档检索再给出根因与修复建议。Use for evidence-based crash diagnosis and doc-backed hypotheses.
---

# HarmonyOS Crash Log Analysis

Turn raw HarmonyOS crash artifacts into a structured diagnosis with evidence, confidence, likely root causes, and next-step fixes.

## Pattern

- ADK 5-pattern tags: `Inversion` + `Reviewer` + `Pipeline` + `Generator` + `Tool Wrapper`
- Primary pattern: Triage Router + Evidence-First Sequential Analysis
- Secondary pattern: Narrowed Retrieval Loop + Confidence-ranked hypotheses

Map to ADK concepts:
- router step (boundary/ownership check)
- sequential evidence pipeline before reasoning
- constrained loop for missing or conflicting evidence

Image alignment:
- `Inversion`: boundary/ownership interview before deep analysis
- `Reviewer`: classify and rank hypotheses against evidence + docs
- `Pipeline`: artifact identify -> classify -> retrieve -> diagnose -> report
- `Generator`: render structured report template output
- `Tool Wrapper`: use Context7 + official-source wrappers before free web search

## Input Contract

- crash artifacts (log text, file paths, screenshots, tombstones, hilog snippets)
- optional reproduction context (device, OS, app version, steps)

## Output Contract

- `scope_verdict`: supported / unsupported
- `failure_class`: one primary class
- `evidence`: key lines and symbols
- `ranked_hypotheses`: 1-3 items with confidence
- `next_artifacts`: only if materially needed
- `report_path`: for generated markdown report (supported cases)

Prefer doc-backed analysis over intuition. Use Context7 first, and prioritize Huawei official doc-center mirrors before any web fetch:

1. Context7 Huawei official doc-center libraries that mirror `https://developer.huawei.com/consumer/cn/doc/`.
2. Context7 `/openharmony/docs` for broader platform rules, crash log semantics, threading, lifecycle, and API contracts.
3. Official Huawei/OpenHarmony web pages only as a fallback when Context7 is insufficient.

Respect the ownership boundary in [references/case-memory.md](references/case-memory.md):

- Supported: HarmonyOS / OpenHarmony platform crashes, ArkTS / ArkUI issues, app business-code crashes, and app-owned native crashes that are not excluded below.
- Unsupported: crashes dominated by excluded SDK / vendor components. For unsupported crashes, stop early and return a short boundary verdict instead of a deep analysis.

## Workflow

1. Identify the artifact type.
- Common inputs:
  - AppFault / AppFreeze logs
  - native crash logs with signal and backtrace
  - ArkTS / JS exception stacks
  - hilog around the crash window
  - tombstone-style traces
  - screenshots or pasted snippets from DevEco / fault logs
- If the input is partial, still start analysis, but call out missing artifacts clearly.

2. Check ownership boundary before deep analysis.
- Read [references/case-memory.md](references/case-memory.md).
- If top frames, dominant shared libraries, package names, or component names are mainly from any excluded area below, stop and report unsupported:
  - `zego`
  - `libvolcengine`
  - `rtcengine`
  - `livecore`
  - `omnirtc`
  - `libomnirtc`
  - `lele`
- For unsupported crashes:
  - quote 2-4 evidence lines only
  - name the matched excluded keyword(s)
  - tell the user this crash is outside the skill boundary and will not be analyzed further
  - do not build root-cause hypotheses or fix suggestions
  - do not generate a Markdown crash report file
  - if the signature is new, append a concise note to `case-memory.md`

3. Extract the minimum evidence set before theorizing.
- Always pull out:
  - app / module / process name
  - thread name and tid if present
  - exception type, signal, fault address, abort message, error text
  - top stack frames
  - component or API names mentioned in the trace
  - device / system / version / API level if available
  - crash time and nearby hilog window if provided
- Always separate these three concepts before concluding:
  - `trigger path`: which callback / event / page transition started the failing flow
  - `direct blocking point`: the top-most actual long-running frame or API on the failing thread
  - `ownership / attribution`: which side should own the issue given the direct blocking point
- Quote the key log lines briefly in the final analysis.

4. Classify the failure before looking for fixes.
- Use one primary class:
  - ArkTS / JS exception
  - native signal crash
  - AppFreeze / main-thread stall
  - OOM / memory exhaustion
  - Web / render / media process failure
  - startup / lifecycle / permission / routing failure
- If multiple classes are plausible, say which one is primary and why.

5. Use official docs before finalizing the diagnosis.
- Read [references/official-sources.md](references/official-sources.md).
- Read [references/huawei-official-doc-seeds.md](references/huawei-official-doc-seeds.md) when the task benefits from Huawei official issue-analysis workflow or when the user supplies official Huawei URLs.
- Query Context7 Huawei official doc-center libraries first for crash-analysis topics themselves:
  - `developer_huawei_consumer_cn_doc_harmonyos-guides`
  - `developer_huawei_consumer_cn_doc_harmonyos-references`
  - `developer_huawei_consumer_cn_doc_harmonyos-faqs`
  - `developer_huawei_consumer_cn_doc_app_agc-help-`
- Start with topics such as:
  - fault log
  - AppFault
  - AppFreeze
  - crash analysis
  - freeze analysis
  - faultlogger
  - tombstone
  - native crash
  - ArkTS exception
- Then query Context7 `/openharmony/docs` for the exact API / component / error keywords from the log and for platform semantics.
- If the user supplied a Huawei official doc URL, map it to the closest Context7 Huawei library by path prefix before doing any direct web fetch.
- If the needed Huawei official page is not present in Context7, then search the same domain by doc ID, title keywords, or adjacent official landing pages, and state that limitation in the output.
- If Context7 is unavailable or insufficient, browse only official domains listed in the reference file.
- Search by the concrete symbol names from the stack, not broad concepts.
- Prefer docs that explain:
  - official crash log structure and field meaning
  - fault collection / fault analysis workflow
  - lifecycle constraints
  - threading rules
  - memory ownership / native API contracts
  - component usage restrictions
  - fault log semantics
  - issue clustering and impact scope
  - affected version / device / OS dimensions
  - user-path or reproduction-path analysis

6. Build hypotheses with confidence levels.
- For each likely cause:
  - separate direct evidence from inference
  - state confidence: high / medium / low
  - tie the hypothesis to specific log lines or stack frames
  - tie the interpretation to official guidance when possible
- If `trigger path` and `direct blocking point` differ, say so explicitly.
- Do not collapse “triggered by X” into “caused by X” unless the blocking point is also in X.
- Prefer 1-3 ranked hypotheses over a long brainstorm list.

6.5 Loop only when it changes confidence.
- Trigger loop when:
  - top hypothesis confidence is low due to missing symbols/log window, or
  - direct blocking point is ambiguous between two components
- One loop = request targeted artifacts, then rerank hypotheses.
- If confidence still low after one loop, stop and report uncertainty explicitly.

7. Ask for missing artifacts only when they materially change the diagnosis.
- Native crash missing symbols:
  - request the full fault log, build id, matching `.so`, symbol table / map, and reproduction path
- ArkTS exception:
  - request the full stack, relevant page / component / ViewModel code, and trigger action
- Freeze:
  - request main-thread stack, event timing, heavy I/O paths, and memory / CPU context
- Web / media:
  - request related hilog, URL / asset type, player or web component lifecycle code

8. Output the report using the structure in [references/report-template.md](references/report-template.md).
- Only for supported crashes:
  - If the user asks for a deliverable report, generate a Markdown file using [references/report-file-template.md](references/report-file-template.md).
  - If the user provides local crash artifacts by file path, dump directory, or attached log files, generate a Markdown report file by default even if they did not explicitly ask for one.
  - In the final response, always include the generated report path.
- For unsupported crashes:
  - do not generate a Markdown report file by default
  - return only a concise boundary verdict in the final response
- Preferred filename:
  - `harmonyos_crash_analysis_report_<yyyy-mm-dd>.md`
  - if multiple reports exist for the same day: `harmonyos_crash_analysis_report_<yyyy-mm-dd>_<topic>.md`

9. Evolve the skill memory after each handled case.
- For supported crashes, append a concise reusable note to [references/case-memory.md](references/case-memory.md) if the pattern is new.
- Keep each note short:
  - failure class
  - dominant evidence signature
  - normalized trigger path
  - final root-cause summary
  - scope or caveat
- Do not append noisy one-off environment details.
- If the case is an excluded SDK / vendor crash, append only a short excluded-signature note when it adds a new boundary example.

## Fast Crash Heuristics

- `SIGSEGV`, invalid address, native backtrace:
  - suspect null / dangling pointer, lifetime error, ABI mismatch, bad NAPI/native bridge usage, or bad thread handoff
- `SIGABRT`, `FORTIFY`, `CHECK`, `assert`, abort message:
  - suspect explicit invariant failure, illegal API contract, or framework guardrail hit
- ArkTS / JS uncaught exception:
  - suspect null state, lifecycle misuse, invalid async callback ordering, router/page teardown races, or bad prop/state assumptions
- AppFreeze / blocked UI thread:
  - suspect synchronous file/network work on the UI thread, lock contention, heavy JSON parsing, large image decode, or recursive layout/update loops
- OOM / memory growth:
  - suspect bitmap / pixelmap / webview / media buffer pressure, leak, or large-object retention
- Frames dominated by Web / media / render:
  - inspect Web component lifecycle, player teardown, surface destruction, and cross-thread callbacks

These are triage shortcuts, not final conclusions. Validate them against the actual log and official docs.

## Guardrails

- Do not skip the official crash-analysis doc pass just because the stack “looks familiar”.
- Do not analyze excluded SDK / vendor crashes deeply. Stop at boundary detection.
- Do not generate report files for excluded SDK / vendor crashes unless the user explicitly asks for a handoff artifact.
- Do not claim certainty when the stack is unsymbolicated.
- Do not invent HarmonyOS APIs or rules. If the docs do not support a claim, say it is an inference.
- Do not recommend code changes before naming the specific failing thread, component, and likely trigger path.
- Do not confuse trigger source with direct blocking point.
- Do not confuse direct blocking point with final ownership without stating the reasoning.
- Do not silently cross the ownership boundary just because the app code appears somewhere lower in the stack.
- Prefer official HarmonyOS/OpenHarmony docs over blogs, forums, or reposts.
- Keep quotes short and link the source.
- If the log is too incomplete, say exactly what can and cannot be concluded.

## References

- Official source and search policy:
  - [references/official-sources.md](references/official-sources.md)
- Huawei official crash-analysis doc seeds:
  - [references/huawei-official-doc-seeds.md](references/huawei-official-doc-seeds.md)
- Skill memory and ownership boundary:
  - [references/case-memory.md](references/case-memory.md)
- Context7 crash-analysis search prompts:
  - [references/context7-crash-search.md](references/context7-crash-search.md)
- Output format and missing-artifact checklist:
  - [references/report-template.md](references/report-template.md)
- Markdown file template:
  - [references/report-file-template.md](references/report-file-template.md)
