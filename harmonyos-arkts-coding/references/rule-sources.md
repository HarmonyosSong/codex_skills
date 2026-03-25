# Rule Sources

## Official docs (via Context7)

- HarmonyOS knowledge map (latest feature/change entry): https://developer.huawei.com/consumer/cn/app/knowledge-map/
- Stage model overview: https://developer.huawei.com/consumer/cn/arkui/arkui-stage/
- ArkTS introduction: https://developer.huawei.com/consumer/cn/doc/harmonyos-guides/introduction-to-arkts
- TypeScript to ArkTS migration guide: https://developer.huawei.com/consumer/cn/doc/harmonyos-guides/typescript-to-arkts-migration-guide
- ArkTS adaptation cases (`arkts-more-cases`): https://developer.huawei.com/consumer/cn/doc/harmonyos-guides/arkts-more-cases
- ArkUI V1/V2 migration: https://developer.huawei.com/consumer/cn/doc/harmonyos-guides/arkts-v1-v2-migration
- ArkTS coding style guide (optional): https://developer.huawei.com/consumer/cn/doc/harmonyos-guides/arkts-coding-style-guide

## Mandatory fetch order

1. HarmonyOS knowledge map (for latest change entry points).
2. ArkTS introduction.
3. TS->ArkTS migration guide.
4. ArkTS adaptation cases (`arkts-more-cases`) for strict-rule mappings.
5. ArkUI V1/V2 migration for decorator/state rules.
6. Stage model overview when app-model decision is involved.
7. ArkTS coding style guide only for formatting/naming details.

## Fetch policy

- Use Context7 only, from official Huawei guide sources.
- Prioritize normative statements (`must`, `should`, `avoid`) as enforceable rules.
- If sources conflict, prefer introduction/migration constraints over style guidance.
