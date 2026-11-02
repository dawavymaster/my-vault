---
title: MDN — SharedWorkerGlobalScope
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/SharedWorkerGlobalScope
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: e73c8d46ece7b20f999410377ff5e16ba012f919786a7bc42591101ce38f754c
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 175
---

# MDN — SharedWorkerGlobalScope

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [EventTarget](Web-API-EventTarget--2559768534.md) · [EventTarget: addEventListener() method](Web-API-EventTarget-addEventListener--62919e8c7d.md) · [SharedWorker](Web-API-SharedWorker--7e151cc5c5.md) · [SharedWorker: SharedWorker() constructor](Web-API-SharedWorker-SharedWorker--4e7c36e918.md) · [SharedWorkerGlobalScope: connect event](Web-API-SharedWorkerGlobalScope-connect_event--50f677d25b.md) · [Functions and classes available to Web Workers](Web-API-Web_Workers_API-Functions_and_classes_available_to_worker--aac14d9d59.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/SharedWorkerGlobalScope) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/sharedworkerglobalscope/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/sharedworkerglobalscope/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.SharedWorkerGlobalScope`

## Reference text

The **`SharedWorkerGlobalScope`** object (the [SharedWorker](Web-API-SharedWorker--7e151cc5c5.md) global scope) is accessible through the [self](https://developer.mozilla.org/en-US/docs/Web/API/window/self) keyword. Some additional global functions, namespaces objects, and constructors, not typically associated with the worker global scope, but available on it, are listed in the [JavaScript Reference](../web-javascript/Web-JavaScript-Reference--e79955d7b9.md). See the complete list of [functions available to workers](Web-API-Web_Workers_API-Functions_and_classes_available_to_worker--aac14d9d59.md).

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/SharedWorkerGlobalScope)

## Instance properties

_This interface inherits properties from the [WorkerGlobalScope](Web-API-WorkerGlobalScope--22f2def4ea.md) interface, and its parent [EventTarget](Web-API-EventTarget--2559768534.md)._

- [SharedWorkerGlobalScope.name](https://developer.mozilla.org/en-US/docs/Web/API/SharedWorkerGlobalScope/name) *[read-only]*
  - : The name that the [SharedWorker](Web-API-SharedWorker--7e151cc5c5.md) was (optionally) given when it was created using the [SharedWorker()](Web-API-SharedWorker-SharedWorker--4e7c36e918.md) constructor. This is mainly useful for debugging purposes.

## Instance methods

_This interface inherits methods from the [WorkerGlobalScope](Web-API-WorkerGlobalScope--22f2def4ea.md) interface, and its parent [EventTarget](Web-API-EventTarget--2559768534.md)._

- [SharedWorkerGlobalScope.close()](https://developer.mozilla.org/en-US/docs/Web/API/SharedWorkerGlobalScope/close)
  - : Discards any tasks queued in the `SharedWorkerGlobalScope`'s event loop, effectively closing this particular scope.

## Events

Listen to this event using [addEventListener()](Web-API-EventTarget-addEventListener--62919e8c7d.md) or by assigning an event listener to the `oneventname` property of this interface.

- [connect](Web-API-SharedWorkerGlobalScope-connect_event--50f677d25b.md)
  - : Fired on shared workers when a new client connects.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/SharedWorkerGlobalScope)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/SharedWorkerGlobalScope)

## See also

- [SharedWorker](Web-API-SharedWorker--7e151cc5c5.md)
- [WorkerGlobalScope](Web-API-WorkerGlobalScope--22f2def4ea.md)
- [Using Web workers](Web-API-Web_Workers_API-Using_web_workers--47f962bdea.md)
- [Functions available to workers](Web-API-Web_Workers_API-Functions_and_classes_available_to_worker--aac14d9d59.md)
