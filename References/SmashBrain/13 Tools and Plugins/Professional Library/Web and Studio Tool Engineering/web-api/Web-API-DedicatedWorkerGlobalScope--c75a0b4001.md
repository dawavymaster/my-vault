---
title: MDN — DedicatedWorkerGlobalScope
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/DedicatedWorkerGlobalScope
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 3363d850eb038d15326e1b16ce01b1bb2310a2d3b8a42eca83522b350d71dd60
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 246
---

# MDN — DedicatedWorkerGlobalScope

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DedicatedWorkerGlobalScope: cancelAnimationFrame() method](Web-API-DedicatedWorkerGlobalScope-cancelAnimationFrame--62cf442169.md) · [DedicatedWorkerGlobalScope: message event](Web-API-DedicatedWorkerGlobalScope-message_event--6ef49b7a2b.md) · [DedicatedWorkerGlobalScope: postMessage() method](Web-API-DedicatedWorkerGlobalScope-postMessage--3280c83f24.md) · [DedicatedWorkerGlobalScope: requestAnimationFrame() method](Web-API-DedicatedWorkerGlobalScope-requestAnimationFrame--2b1ce907cb.md) · [DedicatedWorkerGlobalScope: rtctransform event](Web-API-DedicatedWorkerGlobalScope-rtctransform_event--baf575602b.md) · [EventTarget](Web-API-EventTarget--2559768534.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/DedicatedWorkerGlobalScope) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/dedicatedworkerglobalscope/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/dedicatedworkerglobalscope/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.DedicatedWorkerGlobalScope`

## Reference text

*[worker availability: see upstream page]*

The **`DedicatedWorkerGlobalScope`** object (the [Worker](Web-API-Worker--631c914a06.md) global scope) is accessible through the [self](https://developer.mozilla.org/en-US/docs/Web/API/WorkerGlobalScope/self) keyword. Some additional global functions, namespaces objects, and constructors, not typically associated with the worker global scope, but available on it, are listed in the [JavaScript Reference](../web-javascript/Web-JavaScript-Reference--e79955d7b9.md). See also: [Functions available to workers](Web-API-Web_Workers_API-Functions_and_classes_available_to_worker--aac14d9d59.md).

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/DedicatedWorkerGlobalScope)

## Instance properties

_This interface inherits properties from the [WorkerGlobalScope](Web-API-WorkerGlobalScope--22f2def4ea.md) interface, and its parent [EventTarget](Web-API-EventTarget--2559768534.md)._

- [DedicatedWorkerGlobalScope.name](https://developer.mozilla.org/en-US/docs/Web/API/DedicatedWorkerGlobalScope/name) *[read-only]*
  - : The name that the [Worker](Web-API-Worker--631c914a06.md) was (optionally) given when it was created using the [Worker()](Web-API-Worker-Worker--4ec6c69720.md) constructor. This is mainly useful for debugging purposes.

## Instance methods

_This interface inherits methods from the [WorkerGlobalScope](Web-API-WorkerGlobalScope--22f2def4ea.md) interface, and its parent [EventTarget](Web-API-EventTarget--2559768534.md)._

- [DedicatedWorkerGlobalScope.close()](https://developer.mozilla.org/en-US/docs/Web/API/DedicatedWorkerGlobalScope/close)
  - : Discards any tasks queued in the `WorkerGlobalScope`'s event loop, effectively closing this particular scope.
- [DedicatedWorkerGlobalScope.postMessage()](Web-API-DedicatedWorkerGlobalScope-postMessage--3280c83f24.md)
  - : Sends a message — which can consist of `any` JavaScript object — to the parent document that first spawned the worker.
- [DedicatedWorkerGlobalScope.cancelAnimationFrame()](Web-API-DedicatedWorkerGlobalScope-cancelAnimationFrame--62cf442169.md)
  - : Cancels an animation frame request previously scheduled through a call to [requestAnimationFrame()](Web-API-DedicatedWorkerGlobalScope-requestAnimationFrame--2b1ce907cb.md).
- [DedicatedWorkerGlobalScope.requestAnimationFrame()](Web-API-DedicatedWorkerGlobalScope-requestAnimationFrame--2b1ce907cb.md)
  - : Perform an animation frame request and call a user-supplied callback function before the next repaint.

## Events

Listen to this event using [addEventListener()](Web-API-EventTarget-addEventListener--62919e8c7d.md) or by assigning an event listener to the `oneventname` property of this interface.

- [message](Web-API-DedicatedWorkerGlobalScope-message_event--6ef49b7a2b.md)
  - : Fired when the worker receives a message from its parent.
- [messageerror](https://developer.mozilla.org/en-US/docs/Web/API/DedicatedWorkerGlobalScope/messageerror_event)
  - : Fired when a worker receives a message that can't be deserialized.
- [rtctransform](Web-API-DedicatedWorkerGlobalScope-rtctransform_event--baf575602b.md)
  - : Fired when an encoded video or audio frame has been queued for processing by a [WebRTC Encoded Transform](https://developer.mozilla.org/en-US/docs/Web/API/WebRTC%20API/Using%20Encoded%20Transforms).

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/DedicatedWorkerGlobalScope)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/DedicatedWorkerGlobalScope)

## See also

- [Worker](Web-API-Worker--631c914a06.md)
- [WorkerGlobalScope](Web-API-WorkerGlobalScope--22f2def4ea.md)
- [Using web workers](Web-API-Web_Workers_API-Using_web_workers--47f962bdea.md)
- [Functions available to workers](Web-API-Web_Workers_API-Functions_and_classes_available_to_worker--aac14d9d59.md)
