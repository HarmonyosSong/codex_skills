# Objective-C to ArkTS Mapping (UI + VM)

## How to use

- Use this file when you need concrete mapping examples.
- Verify exact API names and imports against current HarmonyOS docs.
- Prefer behavior-preserving ports; note TODOs when an API has no direct match.

## Harmony skill alignment checklist

- Before mapping, run the `harmonyos-arkts-coding` workflow first.
- Use Context7 with `/websites/developer_huawei_consumer_cn_doc_harmonyos-guides` and extract ArkTS constraints from the introduction guide.
- Treat extracted ArkTS constraints as hard rules during migration.
- Default to API 17 compatibility and avoid using APIs introduced after API 17.
- Use ArkUI V2 decorators by default (`@ComponentV2`, `@Local`, `@Param`, `@Event`).
- Avoid V1 decorators by default (`@Component`, `@State`, `@Prop`, `@Link`, `@Provide`, `@Consume`) unless user explicitly requests V1.
- In `build()` / `@Builder`, keep only UI component syntax; move non-UI logic outside.
- Avoid untyped object literals; define an explicit interface/class for object literals.
- After conversion, do a final guardrail pass; when official guidance is missing, add TODOs instead of inventing patterns.

## UIKit to ArkUI mapping quick list

- UIView -> ArkUI component (Column/Row/Stack/etc.)
- UILabel -> Text
- UIButton -> Button
- UIImageView -> Image
- UITextField/UITextView -> TextInput/TextArea
- UITableView -> List with ForEach
- UICollectionView -> Grid or List + custom layout
- UIScrollView -> Scroll
- UIStackView -> Row/Column
- Auto Layout constraints -> layout containers + modifiers (width/height/align/flex)
- UIViewController -> @Entry/@Component page + lifecycle hooks
- NavigationController -> ArkUI navigation (router or Navigation component)

## VM / logic patterns

- Properties -> typed fields with explicit nullability
- Delegates -> interface + injected callback or event handler
- Blocks -> function types / arrow functions
- KVO -> explicit state updates; use ArkUI state decorators when needed
- NSNotificationCenter -> EventHub/event bus or shared store
- GCD/NSOperation -> async/await, Promise, TaskPool for heavy work
- NSTimer -> setTimeout/setInterval; clear on lifecycle exit

## Data and services

- Networking (NSURLSession) -> HarmonyOS http module (verify import)
- User defaults -> Preferences storage
- Database (CoreData/SQLite) -> RDB or other HarmonyOS storage
- File system -> HarmonyOS file APIs

## Sample conversion: VM method

Objective-C (concept):

- has an items array
- loads data asynchronously
- calls completion with error

ArkTS (concept):

- items: string[] = []
- async loadItems(): Promise<void>
- update items and surface errors via returned Promise or state

## Sample conversion: delegate

Objective-C:

- view.delegate = self
- delegate method called on selection

ArkTS:

- define interface SelectionListener { onSelect(id: string): void }
- pass listener into component/VM
- call listener.onSelect(id)

## Notes

- Prefer small, testable VM methods. Keep UI state updates explicit.
- Document any API gaps with TODOs and suggested HarmonyOS alternatives.
