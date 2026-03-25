# Task Playbooks

## 1) New feature (`.ets` / ArkUI)

1. Run version gate (`detect_harmonyos_target.py`).
2. Query Context7 sources from `rule-sources.md` in required order.
3. Extract only enforceable rules (must/should/avoid).
4. Implement with ArkUI V2 decorators by default.
5. Run guardrail scan (`arkts_guardrail_check.py`).
6. Report assumptions (especially target API fallback).

## 2) Bugfix / crash fix

1. Capture exact symptom, trigger path, and stack/log evidence first.
2. Confirm version/model compatibility for touched APIs.
3. Apply minimal-risk fix first.
4. Add defensive typing/null/exception handling if required by ArkTS rules.
5. Run guardrail scan and report residual risks.

## 3) TS-to-ArkTS migration/refactor

1. Query TS->ArkTS migration guide and `arkts-more-cases`.
2. Replace unsupported TS patterns with ArkTS-compliant patterns.
3. Remove `any`/`unknown` and untyped object literals.
4. Prefer explicit class/interface typing and V2 state decorators.
5. Run guardrail scan and list migrated rule families.

## 4) Code review task

1. Focus findings first: bugs/regressions/risk/missing tests.
2. Validate key ArkTS risks:
   - null/undefined safety
   - exception handling
   - type safety and decorator correctness
3. Use evidence with `path:line` references.
4. If no findings, explicitly state that and list test/coverage gaps.
