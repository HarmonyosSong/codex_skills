# ArkTS/ArkUI Review Checklist (Concise)

## ArkTS language risks
- Null pointer: non-null assertions (`!`), unchecked optional chains, unsafe type assertions.
- Exception handling: missing `try/catch` around file/network/JSON operations; ignored promise rejections.
- Type safety: `any`/`unknown` overuse, double casts (`as unknown as`), `@ts-ignore`.

## ArkUI reliability/maintainability
- State correctness: mismatched `@State`/`@Prop`/`@Link` usage, updates in `build()` or in tight loops.
- Lifecycle: missing cleanup in `aboutToDisappear`, improper resource initialization in `aboutToAppear`.
- Data flow: mutable shared objects without change tracking; missing defensive copies.

## Performance and complexity
- Rendering: heavy computation or object allocation inside `build()`; avoid in-frame work.
- Lists: use stable keys in `ForEach`/`LazyForEach`; avoid rendering large lists without virtualization.
- State updates: batch updates; avoid repeated `@State` mutations per frame.
- Memory: large arrays/bitmaps kept in state; missing disposal or caching controls.

## Evidence expectations
- Provide `path/to/file.ets:line` plus <= 5-line snippet.
- If evidence is missing, state: "evidence insufficient/unable to locate".
