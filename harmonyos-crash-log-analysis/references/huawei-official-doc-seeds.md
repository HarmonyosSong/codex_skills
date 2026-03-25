# Huawei Official Crash-Analysis Doc Seeds

Use this file when the user wants Huawei official guidance beyond OpenHarmony platform rules, or when a `developer.huawei.com` URL is supplied.

## Context7 first

Prefer these Context7 libraries before any direct web fetch:

- `/websites/developer_huawei_consumer_cn_doc_harmonyos-guides`
- `/websites/developer_huawei_consumer_cn_doc_harmonyos-references`
- `/websites/developer_huawei_consumer_cn_doc_harmonyos-faqs`
- `/websites/developer_huawei_consumer_cn_doc_app_agc-help-`

Use direct web access only if the page or topic is missing from the Context7 mirror.

## Primary seeds

### 1. AGC / APM crash-analysis guidance

- Exact URL:
  - `https://developer.huawei.com/consumer/cn/doc/app/agc-help-apms-crash-analyse-0000002271413041`
- Preferred Context7 library:
  - `/websites/developer_huawei_consumer_cn_doc_app_agc-help-`
- Nearby official landing pages that are often easier to read:
  - `https://developer.huawei.com/consumer/cn/doc/harmonyos-guides/apm`
  - `https://developer.huawei.com/consumer/cn/doc/harmonyos-guides/crash-service`
- Use for:
  - post-release crash or freeze triage workflow
  - issue clustering / classification
  - affected version, device, and OS dimensions
  - stack, log, and issue-detail correlation
- Directly confirmed official points:
  - App performance management provides minute-level real-time reports and issue details for root-cause analysis.
  - Crash service collects crash issues in real time and classifies them automatically.
  - Crash service can surface stack traces, related logs, and NDK crash information.

### 2. Huawei architecture guide exception-analysis workflow

- Exact URL:
  - `https://developer.huawei.com/consumer/cn/doc/architecture-guides/convenient-life-v1_2-ts_c119-0000002550124635#section1377754112442`
- Preferred Context7 library:
  - start with `/websites/developer_huawei_consumer_cn_doc_harmonyos-guides`
  - if not found, try other Huawei website libraries or live official fetch by doc ID / title
- Nearby official landing page that is easier to read:
  - `https://developer.huawei.com/consumer/cn/doc/architecture-guides/solution_120`
- Use for:
  - structuring the root-cause analysis section
  - turning raw crash logs into a process that includes data collection, path analysis, and fix verification
  - strengthening recommendations around issue replay and validation
- Directly confirmed official steps:
  - record exception information
  - upload to an exception-analysis platform
  - analyze user paths, logs, and issue details
  - locate root cause
  - fix and verify

## Retrieval notes

- `developer.huawei.com/consumer/cn/doc/...` pages are often SPA pages and may render as a shell in non-browser fetches.
- If the exact URL does not expose readable content:
  - search the same domain by doc ID, for example `0000002271413041`
  - search by title keywords such as `APMS 崩溃分析`, `异常管理`, `崩溃服务`
  - use nearby official landing pages first, then map the confirmed workflow back to the exact crash at hand
- Always distinguish:
  - what the official page directly confirms
  - what you infer from the user's crash log

## When to cite these docs

- The user explicitly links Huawei official docs.
- The crash analysis needs product-side workflow guidance, not just platform API rules.
- You want to explain how to prioritize by impact scope, affected versions/devices, or user path.
- You are writing a report file and want the "官方文档依据" section to include both:
  - OpenHarmony platform rules from Context7
  - Huawei official issue-analysis workflow guidance
