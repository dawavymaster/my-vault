---
title: MDN — WakeLockSentinel
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/WakeLockSentinel
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: f9dc4520d685b7a2602a3b63a5ac0d689a27c25bf8144fc5d1d9514f0bd7f632
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 337
---

# MDN — WakeLockSentinel

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [EventTarget](Web-API-EventTarget--2559768534.md) · [Screen Wake Lock API](Web-API-Screen_Wake_Lock_API--d8c23a22cc.md) · [WakeLock: request() method](Web-API-WakeLock-request--2201643afe.md) · [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/WakeLockSentinel) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/wakelocksentinel/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/wakelocksentinel/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.WakeLockSentinel`

## Reference text

*[secure context required]*

The **`WakeLockSentinel`** interface of the [Screen Wake Lock API](Web-API-Screen_Wake_Lock_API--d8c23a22cc.md) can be used to monitor the status of the platform screen wake lock, and manually release the lock when needed.

The screen wake lock prevents device screens from dimming or locking when an application needs to keep running.

A screen wake lock is requested using the [navigator.wakeLock.request()](Web-API-WakeLock-request--2201643afe.md) method, which returns a [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that fulfills with a `WakeLockSentinel` object if the lock is granted.

An acquired screen wake lock can be released manually via the [release()](https://developer.mozilla.org/en-US/docs/Web/API/WakeLockSentinel/release) method, or automatically via the platform screen wake lock. The latter may occur if the document becomes inactive or loses visibility, if the device is low on power, or if the user turns on a power save mode.
A released `WakeLockSentinel` cannot be re-used: a new sentinel must be requested using [navigator.wakeLock.request()](Web-API-WakeLock-request--2201643afe.md) if a new lock is needed.
Releasing all `WakeLockSentinel` instances of a given wake lock type will cause the underlying platform wake lock to be released.

An event is fired at the `WakeLockSentinel` if the platform lock is released, allowing applications to configure their UI, and re-request the lock if needed.

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/WakeLockSentinel)

## Instance properties

_Also inherits properties from its parent interface, [EventTarget](Web-API-EventTarget--2559768534.md)._

- [released](https://developer.mozilla.org/en-US/docs/Web/API/WakeLockSentinel/released) *[read-only]*
  - : Returns a boolean indicating whether the `WakeLockSentinel` has been released.
- [type](https://developer.mozilla.org/en-US/docs/Web/API/WakeLockSentinel/type) *[read-only]*
  - : Returns a string representation of the currently acquired `WakeLockSentinel` type.
    Return values are:
    - `screen`: A screen wake lock.
      Prevents devices from dimming or locking the screen.

## Instance methods

_Also inherits methods from its parent interface, [EventTarget](Web-API-EventTarget--2559768534.md)._

- [release()](https://developer.mozilla.org/en-US/docs/Web/API/WakeLockSentinel/release)
  - : Releases the `WakeLockSentinel`, returning a [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that is resolved once the sentinel has been successfully released.

## Events

- [release](https://developer.mozilla.org/en-US/docs/Web/API/WakeLockSentinel/release_event)
  - : Fired when the [release()](https://developer.mozilla.org/en-US/docs/Web/API/WakeLockSentinel/release) method is called or the wake lock is released by the user agent.

## Examples

In this example, we create an asynchronous function that requests a `WakeLockSentinel`.
Once the screen wake lock is acquired we listen for the `release` event, which can be used to give appropriate UI feedback.
The sentinel can be acquired or released via appropriate interactions.

```js
// create a reference for the wake lock
let wakeLock = null;

// create an async function to request a wake lock
const requestWakeLock = async () => {
  try {
    wakeLock = await navigator.wakeLock.request("screen");

    // listen for our release event
    wakeLock.addEventListener("release", () => {
      // if wake lock is released alter the UI accordingly
    });
  } catch (err) {
    // if wake lock request fails - usually system related, such as battery
  }
};

wakeLockOnButton.addEventListener("click", () => {
  requestWakeLock();
});

wakeLockOffButton.addEventListener("click", () => {
  if (wakeLock !== null) {
    wakeLock.release().then(() => {
      wakeLock = null;
    });
  }
});
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/WakeLockSentinel)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/WakeLockSentinel)

## See also

- [Stay awake with the Screen Wake Lock API](https://developer.chrome.com/docs/capabilities/web-apis/wake-lock/)
