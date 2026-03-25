# Crash Analysis Report Template

Use this structure for the final answer.

If the user asks for a file deliverable, also emit the same content as a Markdown report file using `report-file-template.md`.

Use this template only for supported crashes.
For excluded SDK / vendor crashes, do not use this template; return a short boundary verdict instead.

## 1. Crash Summary

- Crash type:
- Confidence:
- Likely failing module / component:
- Likely trigger:
- Direct blocking point:
- Final ownership / attribution:

## 2. Key Evidence

- Quote 2-6 short log lines or stack frames that matter most.
- Explain why each line matters.

## 3. Root Cause Analysis

List 1-3 ranked hypotheses.

For each hypothesis include:

- Why it matches the log
- Which thread / frame / component points to it
- Trigger path vs direct blocking point
- Whether it is direct evidence or inference
- Which official rule or API guidance supports it

## 4. Official Guidance

- Link the official HarmonyOS / OpenHarmony docs used
- Keep quotes short
- Explain how each source changes or strengthens the diagnosis

## 5. Fix Direction

- Immediate fix candidates
- Safer guardrails or validation to add
- What to verify in code first

## 6. What I Still Need

Only include this section if the diagnosis is limited by missing data.

Typical requests:

- full fault log
- matching `.so` and symbols
- full ArkTS stack
- relevant page / component / ViewModel code
- hilog around the crash time
- reproduction steps

## 7. Short Verdict

End with a short verdict:

- `Most likely cause`
- `Most useful next step`
- `Trigger source`
- `Direct blocking point`
