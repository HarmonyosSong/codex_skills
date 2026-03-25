# Context7 Crash Search Playbook

Use Context7 before broader diagnosis, and prioritize Huawei official doc-center mirrors.

## Goal

Read official Huawei / HarmonyOS crash-analysis guidance first, then use that guidance to interpret the user's log.

## Step 1: Query crash-analysis docs directly

Start with Huawei official Context7 libraries for `developer.huawei.com/consumer/cn/doc/`:

- `/websites/developer_huawei_consumer_cn_doc_harmonyos-guides`
- `/websites/developer_huawei_consumer_cn_doc_harmonyos-references`
- `/websites/developer_huawei_consumer_cn_doc_harmonyos-faqs`
- `/websites/developer_huawei_consumer_cn_doc_app_agc-help-`

Start with one or more of these searches:

- `HarmonyOS crash analysis`
- `HarmonyOS fault log`
- `HarmonyOS AppFault`
- `HarmonyOS AppFreeze`
- `HarmonyOS faultlogger`
- `OpenHarmony crash analysis`
- `OpenHarmony fault log`
- `OpenHarmony AppFreeze`
- `OpenHarmony native crash`
- `OpenHarmony ArkTS exception`

Then use `/openharmony/docs` unless the user gives a more specific official OpenHarmony library ID.

Prioritize pages that explain:

- fault log structure
- crash vs freeze distinctions
- field meanings
- official troubleshooting workflow
- native crash and signal interpretation
- AppFreeze diagnosis process

## Step 2: Query exact symbols from the user's log

After reading the crash-analysis docs, search the concrete identifiers from the log:

- exact class name
- exact method name
- exact API name
- exact component name
- exact error text
- exact signal or abort message

Examples:

- `Web component lifecycle HarmonyOS`
- `PixelMap release HarmonyOS`
- `SIGSEGV native crash HarmonyOS`
- `UIAbility lifecycle crash HarmonyOS`
- `ArkTS uncaught exception HarmonyOS`

## Step 2.5: Add Huawei official workflow docs when useful

After the Huawei Context7 pass, add direct `developer.huawei.com` browsing only when one of these is true:

- the user supplied an official Huawei URL
- the task needs issue-analysis workflow beyond raw platform rules
- you need impact-scope, clustering, version/device, or user-path guidance

Read `huawei-official-doc-seeds.md`, map the URL to the closest Context7 Huawei library first, and only then fall back to the live page or doc ID search.

## Step 3: Tie docs back to the log

For every major conclusion:

- name the log evidence
- name the official doc concept or rule
- state whether the conclusion is direct evidence or inference

## If Context7 results are weak

Fallback to browsing only official domains from `official-sources.md`.
