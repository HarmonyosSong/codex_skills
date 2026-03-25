# Version Gate

## Purpose

Resolve project model/API compatibility before writing any ArkTS/ArkUI code.

## Required steps

1. Detect target model/API from local project config first.
   - Prefer reading files such as `build-profile.json5`, `module.json5`, `app.json5`,
     and hvigor-related config.
   - Prefer running:
     `python3 scripts/detect_harmonyos_target.py --root <project-root>`
2. Do not assume API level.
3. If target API cannot be determined, fallback to API 17 and explicitly state this
   assumption in output.
4. Treat Stage model as default recommendation for new code paths.
5. If model/version mismatch exists (for example Stage project using FA-only pattern),
   block implementation and correct strategy first.
6. Do not use APIs that require version greater than current target API.
7. If only higher-version API can satisfy the requirement, add a TODO and ask user
   whether to raise target API.
8. Before coding, query Context7 for latest relevant guide updates and resolve version
   ambiguity first.

## Expected output fields (from detection)

- `model`: `stage` / `fa` / `mixed` / `unknown`
- `target_api`: inferred target API or `unknown`
- `assumption_required`: whether fallback API assumption is required
- `files`: evidence list with source config files
