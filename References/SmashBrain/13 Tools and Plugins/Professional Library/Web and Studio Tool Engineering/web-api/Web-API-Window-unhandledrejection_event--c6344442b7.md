---
title: 'MDN — Window: unhandledrejection event'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Window/unhandledrejection_event
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 613bf94610fa460d9dfa6751ffa278298738c4ab53b551d9f4d3e7a7fea97330
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 254
---

# MDN — Window: unhandledrejection event

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Event](Web-API-Event--dafe6b375e.md) · [Event: preventDefault() method](Web-API-Event-preventDefault--09dc14c50e.md) · [EventTarget: addEventListener() method](Web-API-EventTarget-addEventListener--62919e8c7d.md) · [HTMLBodyElement](Web-API-HTMLBodyElement--5a8559ca30.md) · [PromiseRejectionEvent](Web-API-PromiseRejectionEvent--34b18cdfeb.md) · [SVGSVGElement](Web-API-SVGSVGElement--c7b0305e60.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Window/unhandledrejection_event) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/window/unhandledrejection_event/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/window/unhandledrejection_event/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-event`
- browser-compat: `api.Window.unhandledrejection_event`

## Reference text

The **`unhandledrejection`** event is sent to the global scope of a script when a JavaScript [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that has no rejection handler is rejected; typically, this is the [window](Web-API-Window--0813be973f.md), but may also be a [Worker](Web-API-Worker--631c914a06.md).

This is useful for debugging and for providing fallback error handling for unexpected situations.

## Syntax

Use the event name in methods like [addEventListener()](Web-API-EventTarget-addEventListener--62919e8c7d.md), or set an event handler property.

```js-nolint
addEventListener("unhandledrejection", (event) => { })

onunhandledrejection = (event) => { }
```

## Event type

A [PromiseRejectionEvent](Web-API-PromiseRejectionEvent--34b18cdfeb.md). Inherits from [Event](Web-API-Event--dafe6b375e.md).

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Window/unhandledrejection_event)

## Event handler aliases

In addition to the `Window` interface, the event handler property `onunhandledrejection` is also available on the following targets:

- [HTMLBodyElement](Web-API-HTMLBodyElement--5a8559ca30.md)
- [HTMLFrameSetElement](https://developer.mozilla.org/en-US/docs/Web/API/HTMLFrameSetElement)
- [SVGSVGElement](Web-API-SVGSVGElement--c7b0305e60.md)

## Usage notes

Allowing the `unhandledrejection` event to bubble will eventually result in an error message being output to the console. You can prevent this by calling [preventDefault()](Web-API-Event-preventDefault--09dc14c50e.md) on the [PromiseRejectionEvent](Web-API-PromiseRejectionEvent--34b18cdfeb.md); see [Preventing default handling](#preventing_default_handling) below for an example.

Because this event can leak data, [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) rejections that originate from a cross-origin script won't fire this event.

## Examples

### Basic error logging

This example logs information about the unhandled promise rejection to the console.

```js
window.addEventListener("unhandledrejection", (event) => {
  console.warn(`UNHANDLED PROMISE REJECTION: ${event.reason}`);
});
```

You can also use the `onunhandledrejection` event handler property to set up the event listener:

```js
window.onunhandledrejection = (event) => {
  console.warn(`UNHANDLED PROMISE REJECTION: ${event.reason}`);
};
```

### Preventing default handling

Many environments (such as [Node.js](https://developer.mozilla.org/en-US/docs/Glossary/Node.js)) report unhandled promise rejections to the console by default. You can prevent that from happening by adding a handler for `unhandledrejection` events that—in addition to any other tasks you wish to perform—calls [preventDefault()](Web-API-Event-preventDefault--09dc14c50e.md) to cancel the event, preventing it from bubbling up to be handled by the runtime's logging code. This works because `unhandledrejection` is cancelable.

```js
window.addEventListener("unhandledrejection", (event) => {
  // code for handling the unhandled rejection
  // …

  // Prevent the default handling (such as outputting the
  // error to the console)

  event.preventDefault();
});
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Window/unhandledrejection_event)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Window/unhandledrejection_event)

## See also

- [Promise rejection events](../web-javascript/Web-JavaScript-Guide-Using_promises--2d66f58d30.md)
- [rejectionhandled](Web-API-Window-rejectionhandled_event--fa40acfe81.md) event
- [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md)
