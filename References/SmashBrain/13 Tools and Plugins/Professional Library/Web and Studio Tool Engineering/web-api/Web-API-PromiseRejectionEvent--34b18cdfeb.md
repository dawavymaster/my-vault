---
title: MDN — PromiseRejectionEvent
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/PromiseRejectionEvent
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: a15836757fd93dc3d43c808f4a077fd00eb41bfe92e817ce27843fcddff8b51b
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 177
---

# MDN — PromiseRejectionEvent

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Event](Web-API-Event--dafe6b375e.md) · [PromiseRejectionEvent: PromiseRejectionEvent() constructor](Web-API-PromiseRejectionEvent-PromiseRejectionEvent--8d58739921.md) · [Window: rejectionhandled event](Web-API-Window-rejectionhandled_event--fa40acfe81.md) · [Window: unhandledrejection event](Web-API-Window-unhandledrejection_event--c6344442b7.md) · [Using promises](../web-javascript/Web-JavaScript-Guide-Using_promises--2d66f58d30.md) · [Object](../web-javascript/Web-JavaScript-Reference-Global_Objects-Object--55db2b39ff.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/PromiseRejectionEvent) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/promiserejectionevent/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/promiserejectionevent/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.PromiseRejectionEvent`

## Reference text

*[worker availability: see upstream page]*

The **`PromiseRejectionEvent`** interface represents events which are sent to the global script context when JavaScript [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md)s are rejected. These events are particularly useful for telemetry and debugging purposes.

For details, see [Promise rejection events](../web-javascript/Web-JavaScript-Guide-Using_promises--2d66f58d30.md).

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/PromiseRejectionEvent)

## Constructor

- [PromiseRejectionEvent()](Web-API-PromiseRejectionEvent-PromiseRejectionEvent--8d58739921.md)
  - : Creates a `PromiseRejectionEvent` event, given the type of event ([`unhandledrejection`](Web-API-Window-unhandledrejection_event--c6344442b7.md) or [`rejectionhandled`](Web-API-Window-rejectionhandled_event--fa40acfe81.md)) and other details.

## Instance properties

_Also inherits properties from its parent [Event](Web-API-Event--dafe6b375e.md)_.

- [PromiseRejectionEvent.promise](https://developer.mozilla.org/en-US/docs/Web/API/PromiseRejectionEvent/promise) *[read-only]*
  - : The JavaScript [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that was rejected.
- [PromiseRejectionEvent.reason](https://developer.mozilla.org/en-US/docs/Web/API/PromiseRejectionEvent/reason) *[read-only]*
  - : A value or [Object](../web-javascript/Web-JavaScript-Reference-Global_Objects-Object--55db2b39ff.md) indicating why the promise was rejected, as passed to [Promise.reject()](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise-reject--af0ef9107e.md).

## Instance methods

_This interface has no unique methods; inherits methods from its parent [Event](Web-API-Event--dafe6b375e.md)_.

## Events

- [rejectionhandled](Web-API-Window-rejectionhandled_event--fa40acfe81.md)
  - : Fired when a JavaScript [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) is rejected, and after the rejection is handled by the promise's rejection handling code.
- [unhandledrejection](Web-API-Window-unhandledrejection_event--c6344442b7.md)
  - : Fired when a JavaScript [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) is rejected but there is no rejection handler to deal with the rejection.

## Examples

This simple example catches unhandled promise rejections and logs them for debugging purposes.

```js
window.onunhandledrejection = (e) => {
  console.log(e.reason);
};
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/PromiseRejectionEvent)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/PromiseRejectionEvent)

## See also

- [Using promises](../web-javascript/Web-JavaScript-Guide-Using_promises--2d66f58d30.md)
- [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md)
- [rejectionhandled](Web-API-Window-rejectionhandled_event--fa40acfe81.md)
- [unhandledrejection](Web-API-Window-unhandledrejection_event--c6344442b7.md)
