# Official Source Policy

## Source priority

1. Context7 Huawei official doc-center libraries for `developer.huawei.com/consumer/cn/doc/`
2. Context7 official HarmonyOS / OpenHarmony docs
3. User-supplied official Huawei developer doc URLs
4. Official web docs only
5. Local code / symbols / user-provided logs

Do not rely on blogs, forums, or reposted snippets unless the user explicitly asks.

## Official domains

- `developer.huawei.com`
- `docs.openharmony.cn`

## Preferred official source mix

- Use Context7 Huawei doc-center libraries first for:
  - HarmonyOS guide pages
  - Huawei official crash-analysis workflow
  - AGC / APM crash and exception-management guidance
  - crash-service, issue clustering, affected-version and device analysis
- Main library IDs to try first:
  - `/websites/developer_huawei_consumer_cn_doc_harmonyos-guides`
  - `/websites/developer_huawei_consumer_cn_doc_harmonyos-references`
  - `/websites/developer_huawei_consumer_cn_doc_harmonyos-faqs`
  - `/websites/developer_huawei_consumer_cn_doc_app_agc-help-`
- Use Context7 `/openharmony/docs` next for:
  - AppFault / AppFreeze semantics
  - fault log structure
  - main-thread / worker-thread rules
  - lifecycle and API contract rules
- Use direct `developer.huawei.com` fetch next only when Context7 cannot provide the needed page or quote for:
  - AGC / APM crash-analysis workflow
  - issue clustering and impact-scope analysis
  - user-path and exception-management process
  - any official doc URL provided by the user

If browsing is needed, restrict to those domains unless the user overrides that requirement.

## What to search

Search using the most concrete terms from the crash first:

- exact API or class name from the stack
- exact error text
- exact component name
- exact signal or failure phrase
- exact lifecycle callback or method name

Good search patterns:

- `<API or class> HarmonyOS`
- `<error text> HarmonyOS`
- `<component> lifecycle HarmonyOS`
- `<component> thread HarmonyOS`
- `<signal or failure phrase> OpenHarmony`
- `<native module or napi api> HarmonyOS`
- `site:developer.huawei.com <doc id>`
- `site:developer.huawei.com <official page title keywords>`
- `site:developer.huawei.com APMS 崩溃 分析`
- `site:developer.huawei.com 异常管理 HarmonyOS`

## Huawei doc-center fallback

- Prefer Context7 mirror libraries before any direct web fetch of `developer.huawei.com/consumer/cn/doc/...`.
- Map official URL prefixes to Context7 libraries first:
  - `/consumer/cn/doc/harmonyos-guides/` -> `/websites/developer_huawei_consumer_cn_doc_harmonyos-guides`
  - `/consumer/cn/doc/harmonyos-references/` -> `/websites/developer_huawei_consumer_cn_doc_harmonyos-references`
  - `/consumer/cn/doc/harmonyos-faqs/` -> `/websites/developer_huawei_consumer_cn_doc_harmonyos-faqs`
  - `/consumer/cn/doc/app/agc-help-` -> `/websites/developer_huawei_consumer_cn_doc_app_agc-help-`
- If the exact page is still unreadable or absent:
  - search by doc ID first
  - then search by title keywords
  - then use adjacent official landing pages on the same domain
- In the final output, say which page was directly confirmed and which guidance was mapped from an adjacent official page.

## What to verify with docs

- lifecycle restrictions
- UI thread / worker thread rules
- component creation and destruction rules
- async callback ordering rules
- native bridge ownership and release rules
- memory, PixelMap, Web, media, surface, and rendering constraints

## When docs are incomplete

- say what the docs confirm
- say what remains inference from the log
- request more artifacts if symbolication or full context is required
