---
name: ios-oc-to-arkts
description: 用于将 iOS Objective-C（含 UIKit 与业务逻辑）迁移为 HarmonyOS ArkTS + ArkUI。Use when rewriting or porting Objective-C classes/views/view-model logic to ArkTS.
---

# iOS Objective-C to ArkTS

## Pattern

- ADK 5-pattern tags: `Generator` + `Pipeline` + `Inversion`
- `Generator`: generate structured ArkTS outputs from migration templates/mappings
- `Pipeline`: input scope -> rule gate -> mapping -> code -> guardrail pass
- `Inversion`: ask/confirm missing architecture constraints before acting

## Input Contract

- Objective-C source input (files or snippets)
- target HarmonyOS baseline/API constraints
- expected output scope (UI, VM, service layer, or full migration)

## Output Contract

- ArkTS/ArkUI code artifacts with file-level structure
- migration assumptions and unresolved TODO items
- compatibility notes (especially API/decorator constraints)

## Overview

Convert UIKit UI and Objective-C VM/business logic into ArkTS + ArkUI components, preserving behavior while replacing platform APIs with HarmonyOS equivalents.

When generating ArkTS/ArkUI code, always align with the `harmonyos-arkts-coding` skill workflow and guardrails first, then apply iOS-to-ArkTS mapping rules.

## Quick Start

- Ask for Objective-C sources/snippets, target HarmonyOS version, and desired architecture (for example MVVM).
- Default target baseline is API 17 and ArkUI V2 decorators unless user explicitly overrides.
- Separate UI, VM/business logic, models, and platform services (networking, storage, notifications, timers).
- Map iOS patterns to ArkTS/ArkUI patterns and confirm ArkTS language/API details via official docs when unsure.
- Produce ArkTS/ArkUI code plus a short TODO list for unmatched APIs or missing inputs.

## References

- Load `references/oc_to_arkts_mapping.md` for concrete mapping examples (UIKit -> ArkUI, delegates/blocks, KVO, async, storage).
- Also load `/Users/tal/.codex/skills/harmonyos-arkts-coding/SKILL.md` and follow its Context7-first rule extraction flow before outputting ArkTS code.

## Skill Coordination

- Order of application:
  1. `harmonyos-arkts-coding`: fetch ArkTS constraints from official docs, collect guardrails.
  2. `ios-oc-to-arkts`: perform UIKit/Objective-C migration based on those constraints.
- If there is any conflict between migration convenience and ArkTS constraints, prefer `harmonyos-arkts-coding`.
- Enforce ArkUI V2 decorator output by default (`@ComponentV2`, `@Local`, `@Param`, `@Event`, etc.).
- Keep generated APIs compatible with API 17; if feature needs > API 17, block by default and mark TODO.
- In `build()` and `@Builder`, keep pure UI syntax and move non-UI computations outside.
- Do not use `any` or `unknown`; all migrated fields/params/locals must have explicit
  concrete ArkTS types to satisfy `arkts-no-any-unknown`.
- If official ArkTS docs are missing required details, clearly mark TODOs instead of inventing unsupported patterns.

## Workflow

1. Scope inputs and expected behavior (screens, navigation, state flow, edge cases).
2. Identify responsibilities by layer: UI layout, user events, state, data access, and side effects.
3. Run the `harmonyos-arkts-coding` doc-check flow first (Context7 -> rule extraction -> guardrail checklist).
4. Translate Objective-C constructs to ArkTS equivalents (V2-style state and component model):
   - Classes/properties/methods to typed ArkTS classes and functions.
   - Protocols/delegates to interfaces plus explicit callback wiring (`@Param` + `@Event` when component communication is needed).
   - Blocks to function types and arrow functions.
   - Categories/macros to helper modules and typed constants/enums.
   - KVC/KVO/NSNotification to explicit state updates or HarmonyOS event mechanisms.
   - GCD/NSOperation to async/await or HarmonyOS task APIs.
5. Replace platform APIs with HarmonyOS equivalents; document any gaps with TODOs.
6. Assemble ArkUI components and VM classes; wire data flow and lifecycle hooks.
7. Final guardrail pass against `harmonyos-arkts-coding` (especially V2 decorators, API 17 compatibility, and `build()`/`@Builder` constraints).

## UI Mapping Checklist

- Map view hierarchy to ArkUI component tree and layout containers.
- Convert Auto Layout constraints to ArkUI layout primitives (Row/Column/Stack/Flex/Grid) and modifiers.
- Translate UITableView/UICollectionView to ArkUI list/grid rendering with data-driven iteration.
- Map navigation and lifecycle patterns to ArkUI routing and component lifecycle hooks.

## VM and Logic Checklist

- Convert Objective-C properties to typed ArkTS fields (nullable when needed).
- Preserve data flow and mutability rules; expose state updates explicitly.
- Replace platform services (networking, storage, timers) with HarmonyOS equivalents.
- Keep error handling and thread/async behavior consistent with the original.

## Output Requirements

- Provide ArkTS/ArkUI code blocks with file names or paths.
- Code must default to ArkUI V2 decorators and API 17-compatible APIs.
- List assumptions, required follow-ups, and TODOs for unknown APIs.
- Keep changes minimal and behavior-preserving unless the user requests refactors.
