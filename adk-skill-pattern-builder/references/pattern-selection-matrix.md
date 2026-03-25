# Pattern Selection Matrix

Use this matrix to choose one primary pattern and up to two secondary patterns.

| Need | Primary Pattern | Secondary Pattern |
|---|---|---|
| Load library/domain rules | Tool Wrapper | Reviewer |
| Produce report/config/doc from fixed schema | Generator | Reviewer, Pipeline |
| Audit code or output quality | Reviewer | Pipeline |
| Clarify requirements before writing | Inversion | Pipeline |
| Enforce multi-step delivery with validation | Pipeline | Reviewer, Generator |
| Build end-to-end diagnostic skills | Pipeline | Inversion, Reviewer |

## Selection Rules

- If requirements are unclear, include `Inversion`.
- If output must be stable and reusable, include `Generator`.
- If quality threshold is strict, include `Reviewer`.
- If sequence matters, include `Pipeline`.
- If external docs/tools drive correctness, include `Tool Wrapper`.
