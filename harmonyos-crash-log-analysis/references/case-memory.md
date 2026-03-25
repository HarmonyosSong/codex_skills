# Crash Case Memory

Use this file for two things:

1. Remember concise reusable crash patterns after a completed case.
2. Enforce the ownership boundary for unsupported SDK / vendor crashes.

Keep entries short and normalized. Prefer stable signatures over verbose narratives.

When storing or reusing a pattern, always keep these fields distinct:

- `trigger_path`
- `direct_blocking_point`
- `ownership`

## Ownership boundary

### Supported scope

- HarmonyOS / OpenHarmony platform crashes
- ArkTS / ArkUI crashes and freezes
- app business-code crashes
- app-owned native crashes that are not in the excluded list below

### Unsupported scope

If the dominant frames, shared libraries, or components are mainly from any of these, stop and return a short boundary verdict:

- `zego`
- `libvolcengine`
- `rtcengine`
- `livecore`
- `omnirtc`
- `libomnirtc`
- `lele`

### Unsupported response shape

- `Boundary`: excluded SDK / vendor crash
- `Matched keywords`: list the matched keyword(s)
- `Evidence`: quote 2-4 short stack or log lines
- `Verdict`: say the crash is outside this skill's handling scope and will not be analyzed further

## Excluded signature memory

## Learned supported patterns

Add new supported patterns below this line.

### SP-001 livepage log freeze by encrypt path

- failure_class: `AppFreeze / THREAD_BLOCK_6S`
- trigger_path: `LivePage -> high-frequency log reporting`
- direct_blocking_point: `XOLCryptoJSUtil.AesEncrypt -> SLSTJGLogService.getOneLog`
- ownership: `business logging / encryption path`
- caveat: `RTC threads may coexist, but do not attribute to RTC unless the failing thread top frames are in RTC`

### SP-002 livepage seat swiper freeze by render pressure

- failure_class: `AppFreeze / THREAD_BLOCK_6S`
- trigger_path: `common/browser -> OnlinePage -> LivePage -> seat swiper rebuild`
- direct_blocking_point: `ArkUISwiperSetLazyLoadFeature -> OtherUserSeatView.initialRender -> libark_jsruntime GC/Allocate`
- ownership: `business UI rendering / seat swiper cache strategy`
- caveat: `do not attribute to RTC or third-party libs when the failing main-thread top frames are in Swiper, ArkUI render, and app seat-view code; if Swiper children are built with plain ForEach, do not treat cachedCount as direct evidence without extra logs`

### SP-003 livepage app input block by cryptojs under uv storm

- failure_class: `AppFreeze / APP_INPUT_BLOCK`
- trigger_path: `common/browser -> OnlinePage -> LivePage -> rtc/pomelo/courseware recovery storm`
- direct_blocking_point: `uv_io_cb -> @ohos/crypto-js -> XOLCryptoJSUtil.AesEncrypt`
- ownership: `business-side synchronous encryption on main-thread event callbacks`
- caveat: `RTC or OmniRtc errors may be the trigger source, but do not assign ownership to excluded SDKs when the main-thread top frame is crypto-js and the app codebase maps that path to business encryption`
