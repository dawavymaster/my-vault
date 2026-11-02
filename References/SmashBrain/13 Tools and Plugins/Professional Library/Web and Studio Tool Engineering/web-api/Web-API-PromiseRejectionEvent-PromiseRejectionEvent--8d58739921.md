---
title: 'MDN — PromiseRejectionEvent: PromiseRejectionEvent() constructor'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/PromiseRejectionEvent/PromiseRejectionEvent
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 0ae9d3daa50184f6763378d790b2bdfa6934b4bb9424c90373e0ee092929394a
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 257
---

# MDN — PromiseRejectionEvent: PromiseRejectionEvent() constructor

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [PromiseRejectionEvent](Web-API-PromiseRejectionEvent--34b18cdfeb.md) · [Window: rejectionhandled event](Web-API-Window-rejectionhandled_event--fa40acfe81.md) · [Window: unhandledrejection event](Web-API-Window-unhandledrejection_event--c6344442b7.md) · [Using promises](../web-javascript/Web-JavaScript-Guide-Using_promises--2d66f58d30.md) · [Object](../web-javascript/Web-JavaScript-Reference-Global_Objects-Object--55db2b39ff.md) · [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/PromiseRejectionEvent/PromiseRejectionEvent) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/promiserejectionevent/promiserejectionevent/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/promiserejectionevent/promiserejectionevent/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-constructor`
- browser-compat: `api.PromiseRejectionEvent.PromiseRejectionEvent`

## Reference text

*[worker availability: see upstream page]*

The **`PromiseRejectionEvent()`**
constructor returns a new [PromiseRejectionEvent](Web-API-PromiseRejectionEvent--34b18cdfeb.md) object, which
represents events fired when a JavaScript [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) is rejected.

With promise rejection events, it becomes possible to detect and report promises which
fail and whose failures go unnoticed. It also becomes easier to write a global handler
for errors.

There are two types of `PromiseRejectionEvent`:
[unhandledrejection](Web-API-Window-unhandledrejection_event--c6344442b7.md) is sent by the JavaScript runtime when a promise is
rejected but the rejection goes unhandled. A [rejectionhandled](Web-API-Window-rejectionhandled_event--fa40acfe81.md) event is
emitted if a promise is rejected but the rejection is caught by a rejection handler.

## Syntax

```js-nolint
new PromiseRejectionEvent(type, options)
```

### Parameters

- `type`
  - : A string with the name of the event.
    It is case-sensitive and browsers set it to `rejectionhandled` or `unhandledrejection`.
- `options`
  - : An object that, _in addition of the properties defined in [Event()](https://developer.mozilla.org/en-US/docs/Web/API/Event/Event)_, can have the following properties:
    - `promise`
      - : The [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that was rejected.
    - `reason`
      - : Any value or [Object](../web-javascript/Web-JavaScript-Reference-Global_Objects-Object--55db2b39ff.md) which represents the reason the promise was
        rejected. This can be anything from a numeric error code to an error
        string to an object which contains detailed information
        describing the situation resulting in the promise being rejected.

### Return value

A new `PromiseRejectionEvent` object configured as specified by the parameters.

## Examples

This example creates a new [unhandledrejection](Web-API-Window-unhandledrejection_event--c6344442b7.md) event for the promise
`myPromise` with the reason being the string "My house is on fire". The
`reason` could just as easily be a number, or even an object with detailed
information including the home address, how serious the fire is, and the phone number of
an emergency contact who should be notified.

```js
let myRejectionEvent = new PromiseRejectionEvent("unhandledrejection", {
  promise: myPromise,
  reason: "My house is on fire",
});
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/PromiseRejectionEvent/PromiseRejectionEvent)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/PromiseRejectionEvent/PromiseRejectionEvent)

## See also

- [Using promises](../web-javascript/Web-JavaScript-Guide-Using_promises--2d66f58d30.md)
- [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md)
- [PromiseRejectionEvent](Web-API-PromiseRejectionEvent--34b18cdfeb.md)
