# Output Guardrails

## Coding constraints

- In `build()` and `@Builder`, keep only UI declarations.
- Do not place local variable declarations or non-UI statements in `build()` and
  `@Builder`; compute outside and pass in.
- Prefer ArkUI V2 decorators by default: `@ComponentV2`, `@Local`, `@Param`, `@Event`,
  `@Provider`, `@Consumer`, `@ObservedV2`, `@Trace`, `@Computed`, `@Monitor`, `@Once`.
- Do not output V1 state decorators by default (`@State`, `@Prop`, `@Link`,
  `@Provide`, `@Consume`, `@ObjectLink`, `@Observed`) unless user explicitly requests
  V1 compatibility.
- Do not use APIs above current target API.
- Do not use `any` or `unknown`.
- Do not rely on `@ts-ignore` or `@ts-nocheck`.
- Avoid untyped object literals. Use explicit class/interface types.
- Comments that are necessary should be Chinese.
- For code changes, add brief Chinese comments for non-obvious parts of the change,
  especially bug causes, key event/message chains, and fallback or compatibility logic.
- Do not leave critical behavior changes completely uncommented.
- Avoid line-by-line comments that only restate the code.

## Optional sample reference

If HarmonyOS-specific UI/API usage is unclear, you may reference:
- https://gitcode.com/HarmonyOS_Samples

Rules:
- Use samples as reference only, not direct copy-paste.
- Keep excerpts minimal.
- Ensure sample usage aligns with official guide rules from Context7.
- Adapt naming/resources/structure to current project conventions.

## Pre-output checklist

1. No `any` / `unknown`.
2. No untyped object literals.
3. No `@ts-ignore` / `@ts-nocheck`.
4. No V1 state decorators unless explicitly requested.
5. `build()` / `@Builder` contain only UI declarations.
6. API usage does not exceed inferred target API.

## Automated check command

Run:
`python3 scripts/arkts_guardrail_check.py --root <project-root>`

Optional strict mode:
`python3 scripts/arkts_guardrail_check.py --root <project-root> --fail-on-error`
