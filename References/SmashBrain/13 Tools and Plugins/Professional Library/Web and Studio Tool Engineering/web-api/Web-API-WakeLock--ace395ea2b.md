---
title: MDN — WakeLock
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/WakeLock
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: e104589bacec49ed51d96b3882c9832624842f6091d5f97625de8a4d1940984a
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 168
---

# MDN — WakeLock

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Screen Wake Lock API](Web-API-Screen_Wake_Lock_API--d8c23a22cc.md) · [WakeLock: request() method](Web-API-WakeLock-request--2201643afe.md) · [WakeLockSentinel](Web-API-WakeLockSentinel--72033696cf.md) · [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/WakeLock) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/wakelock/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/wakelock/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.WakeLock`

## Reference text

*[secure context required]*

The **`WakeLock`** interface of the [Screen Wake Lock API](Web-API-Screen_Wake_Lock_API--d8c23a22cc.md) can be used to request a lock that prevents device screens from dimming or locking when an application needs to keep running.

This interface, and hence the system wake lock, is exposed through the [Navigator.wakeLock](https://developer.mozilla.org/en-US/docs/Web/API/Navigator/wakeLock) property.

## Instance methods

- [request()](Web-API-WakeLock-request--2201643afe.md)
  - : Returns a [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that fulfills with a [WakeLockSentinel](Web-API-WakeLockSentinel--72033696cf.md) object if the screen wake lock is granted.

## Examples

The following code `awaits` the request for a [WakeLockSentinel](Web-API-WakeLockSentinel--72033696cf.md) object, and continues if the request is granted.

The [WakeLock.request()](Web-API-WakeLock-request--2201643afe.md) method is wrapped in a `try...catch` statement to catch [cases when the promise might be rejected](Web-API-WakeLock-request--2201643afe.md), such as due to low device power.

```js
try {
  const wakeLock = await navigator.wakeLock.request("screen");
} catch (err) {
  // the wake lock request fails - usually system related, such being low on battery
  console.log(`${err.name}, ${err.message}`);
}
```

Note that the screen wake lock may be revoked by the device after it has been granted.
The returned [WakeLockSentinel](Web-API-WakeLockSentinel--72033696cf.md) can be used to check the status of the lock, and/or to manually cancel a held screen wake lock.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/WakeLock)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/WakeLock)

## See also

- [Stay awake with the Screen Wake Lock API](https://developer.chrome.com/docs/capabilities/web-apis/wake-lock/)
