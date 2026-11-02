---
title: 'MDN — WakeLock: request() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/WakeLock/request
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 23664fb32e185d4cee4234124d924c5090406dafd2b6e434d5681b4d4ab3b166
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 239
---

# MDN — WakeLock: request() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [WakeLock](Web-API-WakeLock--ace395ea2b.md) · [WakeLockSentinel](Web-API-WakeLockSentinel--72033696cf.md) · [Permissions Policy](../web-http/Web-HTTP-Guides-Permissions_Policy--0160633b3a.md) · [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/WakeLock/request) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/wakelock/request/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/wakelock/request/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.WakeLock.request`

## Reference text

*[secure context required]*

The **`request()`** method of the [WakeLock](Web-API-WakeLock--ace395ea2b.md) interface returns a [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that fulfills with a [WakeLockSentinel](Web-API-WakeLockSentinel--72033696cf.md) object if the system screen wake lock is granted.

The screen wake lock prevents device screens from dimming or locking when an application needs to keep running.

## Syntax

```js-nolint
request(type)
```

### Parameters

- `type` *[optional]*
  - : A string specifying the screen wake lock type, from among the following enumerated types:
    - `screen`
      - : Prevents the screen from turning off.
        Only visible documents can acquire the screen wake lock.

If no `type` parameter is explicitly specified, the `request()` method defaults to using the `screen` type.

### Return value

A [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that resolves with a [WakeLockSentinel](Web-API-WakeLockSentinel--72033696cf.md) object.

### Exceptions

- `NotAllowedError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown when wake lock is not available, which can happen because:
    - Use of this feature is blocked by a [Permissions Policy](../web-http/Web-HTTP-Guides-Permissions_Policy--0160633b3a.md).
    - The document is not fully active.
    - The document's visibility state is `hidden`.
    - The [User Agent](https://developer.mozilla.org/en-US/docs/Glossary/User%20Agent) could not acquire platform's wake lock.
      For example, this might happen if the device is low on battery.

## Examples

The following asynchronous function requests a [WakeLockSentinel](Web-API-WakeLockSentinel--72033696cf.md) object.
The `request()` method is wrapped in a `try...catch` statement to handle cases where the browser refuses the request for any reason.

```js
const requestWakeLock = async () => {
  try {
    const wakeLock = await navigator.wakeLock.request("screen");
  } catch (err) {
    // The wake lock request fails - usually system-related, such as low battery.

    console.log(`${err.name}, ${err.message}`);
  }
};

requestWakeLock();
```

The screen wake lock may be revoked by the device after it has been granted.
The returned [WakeLockSentinel](Web-API-WakeLockSentinel--72033696cf.md) can be used to check the status of the lock, and/or to manually cancel a held screen wake lock.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/WakeLock/request)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/WakeLock/request)

## See also

- [Stay awake with the Screen Wake Lock API](https://developer.chrome.com/docs/capabilities/web-apis/wake-lock/)
