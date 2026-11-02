---
title: MDN — WorkerGlobalScope
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/WorkerGlobalScope
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 8448ed08b46867a0cd1eea1f31f43ee7f076f254c7c8d1ad3694e1bf82435c58
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 751
---

# MDN — WorkerGlobalScope

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Deep copy](../glossary/Glossary-Deep_copy--b6da7a0dc7.md) · [CacheStorage](Web-API-CacheStorage--e131246ef0.md) · [DedicatedWorkerGlobalScope](Web-API-DedicatedWorkerGlobalScope--c75a0b4001.md) · [EventTarget](Web-API-EventTarget--2559768534.md) · [FontFaceSet](Web-API-FontFaceSet--82dc585964.md) · [IDBFactory](Web-API-IDBFactory--3e45feb387.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/WorkerGlobalScope) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/workerglobalscope/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/workerglobalscope/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.WorkerGlobalScope`

## Reference text

*[worker availability: see upstream page]*

The **`WorkerGlobalScope`** interface of the [Web Workers API](Web-API-Web_Workers_API--375311b38e.md) is an interface representing the scope of any worker. Workers have no browsing context; this scope contains the information usually conveyed by [Window](Web-API-Window--0813be973f.md) objects — in this case event handlers, the console or the associated [WorkerNavigator](Web-API-WorkerNavigator--25bfc519f1.md) object. Each `WorkerGlobalScope` has its own event loop.

This interface is usually specialized by each worker type: [DedicatedWorkerGlobalScope](Web-API-DedicatedWorkerGlobalScope--c75a0b4001.md) for dedicated workers, [SharedWorkerGlobalScope](Web-API-SharedWorkerGlobalScope--cc1de6fd89.md) for shared workers, and [ServiceWorkerGlobalScope](Web-API-ServiceWorkerGlobalScope--0c19e75bbd.md) for [ServiceWorker](Web-API-Service_Worker_API--dd1581f80f.md). The `self` property returns the specialized scope for each context.

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/WorkerGlobalScope)

## Instance properties

_This interface inherits properties from the [EventTarget](Web-API-EventTarget--2559768534.md) interface._

- [WorkerGlobalScope.caches](https://developer.mozilla.org/en-US/docs/Web/API/WorkerGlobalScope/caches) *[read-only]* *[secure context required]*
  - : Returns the [CacheStorage](Web-API-CacheStorage--e131246ef0.md) object associated with the current context. This object enables functionality such as storing assets for offline use, and generating custom responses to requests.
- [WorkerGlobalScope.crossOriginIsolated](Web-API-WorkerGlobalScope-crossOriginIsolated--36936fa450.md) *[read-only]*
  - : Returns a boolean value that indicates whether the website is in a cross-origin isolation state.
- [WorkerGlobalScope.crypto](https://developer.mozilla.org/en-US/docs/Web/API/WorkerGlobalScope/crypto) *[read-only]*
  - : Returns the [Crypto](https://developer.mozilla.org/en-US/docs/Web/API/Crypto) object associated to the global object.
- [WorkerGlobalScope.fonts](https://developer.mozilla.org/en-US/docs/Web/API/WorkerGlobalScope/fonts) *[read-only]*
  - : Returns the [FontFaceSet](Web-API-FontFaceSet--82dc585964.md) associated with the worker.
- [WorkerGlobalScope.indexedDB](https://developer.mozilla.org/en-US/docs/Web/API/WorkerGlobalScope/indexedDB) *[read-only]*
  - : Provides a mechanism for workers to asynchronously access capabilities of indexed databases; returns an [IDBFactory](Web-API-IDBFactory--3e45feb387.md) object.
- [WorkerGlobalScope.isSecureContext](https://developer.mozilla.org/en-US/docs/Web/API/WorkerGlobalScope/isSecureContext) *[read-only]*
  - : Returns a boolean indicating whether the current context is secure (`true`) or not (`false`).
- [WorkerGlobalScope.location](https://developer.mozilla.org/en-US/docs/Web/API/WorkerGlobalScope/location) *[read-only]*
  - : Returns the [WorkerLocation](Web-API-WorkerLocation--32008f1c6d.md) associated with the worker. It is a specific location object, mostly a subset of the [Location](Web-API-Location--bc5c94c778.md) for browsing scopes, but adapted to workers.
- [WorkerGlobalScope.navigator](https://developer.mozilla.org/en-US/docs/Web/API/WorkerGlobalScope/navigator) *[read-only]*
  - : Returns the [WorkerNavigator](Web-API-WorkerNavigator--25bfc519f1.md) associated with the worker. It is a specific navigator object, mostly a subset of the [Navigator](Web-API-Navigator--b2cd0cceb8.md) for browsing scopes, but adapted to workers.
- [WorkerGlobalScope.origin](https://developer.mozilla.org/en-US/docs/Web/API/WorkerGlobalScope/origin) *[read-only]*
  - : Returns the global object's origin, serialized as a string.
- [WorkerGlobalScope.performance](https://developer.mozilla.org/en-US/docs/Web/API/WorkerGlobalScope/performance) *[read-only]*
  - : Returns the [Performance](Web-API-Performance--756d1d4876.md) associated with the worker. Only a subset of the properties and methods of the `Performance` interface are available to workers.
- [WorkerGlobalScope.scheduler](https://developer.mozilla.org/en-US/docs/Web/API/WorkerGlobalScope/scheduler) *[read-only]*
  - : Returns the [Scheduler](Web-API-Scheduler--579ef306b1.md) object associated with the current context. This is the entry point for using the [Prioritized Task Scheduling API](Web-API-Prioritized_Task_Scheduling_API--3ceca7ecfd.md).
- [WorkerGlobalScope.trustedTypes](https://developer.mozilla.org/en-US/docs/Web/API/WorkerGlobalScope/trustedTypes) *[read-only]*
  - : Returns the [TrustedTypePolicyFactory](Web-API-TrustedTypePolicyFactory--67be3cbe1c.md) object associated with the global object, providing the entry point for using the [Trusted Types API](https://developer.mozilla.org/en-US/docs/Web/API/Trusted%20Types%20API).
- [WorkerGlobalScope.self](https://developer.mozilla.org/en-US/docs/Web/API/WorkerGlobalScope/self) *[read-only]*
  - : Returns a reference to the `WorkerGlobalScope` itself. Most of the time it is a specific scope like [DedicatedWorkerGlobalScope](Web-API-DedicatedWorkerGlobalScope--c75a0b4001.md), [SharedWorkerGlobalScope](Web-API-SharedWorkerGlobalScope--cc1de6fd89.md) or [ServiceWorkerGlobalScope](Web-API-ServiceWorkerGlobalScope--0c19e75bbd.md).

## Instance methods

_This interface inherits methods from the [EventTarget](Web-API-EventTarget--2559768534.md) interface._

- [WorkerGlobalScope.atob()](https://developer.mozilla.org/en-US/docs/Web/API/WorkerGlobalScope/atob)
  - : Decodes a string of data which has been encoded using base-64 encoding.
- [WorkerGlobalScope.btoa()](Web-API-WorkerGlobalScope-btoa--a9fbc99c2e.md)
  - : Creates a base-64 encoded [ASCII](https://developer.mozilla.org/en-US/docs/Glossary/ASCII) string from a string of binary data.
- [WorkerGlobalScope.clearInterval()](https://developer.mozilla.org/en-US/docs/Web/API/WorkerGlobalScope/clearInterval)
  - : Cancels the repeated execution set using [WorkerGlobalScope.setInterval()](Web-API-WorkerGlobalScope-setInterval--7c97564419.md).
- [WorkerGlobalScope.clearTimeout()](https://developer.mozilla.org/en-US/docs/Web/API/WorkerGlobalScope/clearTimeout)
  - : Cancels the delayed execution set using [WorkerGlobalScope.setTimeout()](Web-API-WorkerGlobalScope-setTimeout--644197f5b3.md).
- [WorkerGlobalScope.createImageBitmap()](Web-API-WorkerGlobalScope-createImageBitmap--4d1fb7885a.md)
  - : Accepts a variety of different image sources, and returns a [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) which resolves to an [ImageBitmap](https://developer.mozilla.org/en-US/docs/Web/API/ImageBitmap). Optionally the source is cropped to the rectangle of pixels originating at _(sx, sy)_ with width sw, and height sh.
- [WorkerGlobalScope.dump()](https://developer.mozilla.org/en-US/docs/Web/API/WorkerGlobalScope/dump) *[deprecated]* [Upstream template: non-standard_inline]
  - : Allows you to write a message to stdout — i.e., in your terminal. This is the same as Firefox's [window.dump](https://developer.mozilla.org/en-US/docs/Web/API/window/dump), but for workers.
- [WorkerGlobalScope.fetch()](Web-API-WorkerGlobalScope-fetch--708be0e989.md)
  - : Starts the process of fetching a resource from the network.
- [WorkerGlobalScope.importScripts()](Web-API-WorkerGlobalScope-importScripts--a3babe0af0.md)
  - : Imports one or more scripts into the worker's scope. You can specify as many as you'd like, separated by commas. For example: `importScripts('foo.js', 'bar.js');`.
- [WorkerGlobalScope.queueMicrotask()](Web-API-WorkerGlobalScope-queueMicrotask--5c481d237a.md)
  - : Queues a microtask to be executed at a safe time prior to control returning to the browser's event loop.
- [WorkerGlobalScope.setInterval()](Web-API-WorkerGlobalScope-setInterval--7c97564419.md)
  - : Schedules a function to execute every time a given number of milliseconds elapses.
- [WorkerGlobalScope.setTimeout()](Web-API-WorkerGlobalScope-setTimeout--644197f5b3.md)
  - : Schedules a function to execute in a given amount of time.
- [WorkerGlobalScope.structuredClone()](Web-API-WorkerGlobalScope-structuredClone--afa1b83751.md)
  - : Creates a [deep clone](../glossary/Glossary-Deep_copy--b6da7a0dc7.md) of a given value using the [structured clone algorithm](Web-API-Web_Workers_API-Structured_clone_algorithm--7ad2cc7a93.md).
- [WorkerGlobalScope.reportError()](https://developer.mozilla.org/en-US/docs/Web/API/WorkerGlobalScope/reportError)
  - : Reports an error in a script, emulating an unhandled exception.

## Events

- [error](https://developer.mozilla.org/en-US/docs/Web/API/WorkerGlobalScope/error_event)
  - : Fired when an error occurred.
- [languagechange](https://developer.mozilla.org/en-US/docs/Web/API/WorkerGlobalScope/languagechange_event)
  - : Fired at the global/worker scope object when the user's preferred languages change.
- [offline](https://developer.mozilla.org/en-US/docs/Web/API/WorkerGlobalScope/offline_event)
  - : Fired when the browser has lost access to the network and the value of `navigator.onLine` switched to `false`.
- [online](https://developer.mozilla.org/en-US/docs/Web/API/WorkerGlobalScope/online_event)
  - : Fired when the browser has gained access to the network and the value of `navigator.onLine` switched to `true`.
- [rejectionhandled](https://developer.mozilla.org/en-US/docs/Web/API/WorkerGlobalScope/rejectionhandled_event)
  - : Fired on handled [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) rejection events.
- [securitypolicyviolation](https://developer.mozilla.org/en-US/docs/Web/API/WorkerGlobalScope/securitypolicyviolation_event)
  - : Fired when a [Content Security Policy](../web-http/Web-HTTP-Guides-CSP--5295cefa75.md) is violated.
- [unhandledrejection](Web-API-WorkerGlobalScope-unhandledrejection_event--2ca3aab168.md)
  - : Fired on unhandled [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) rejection events.

## Example

You won't access `WorkerGlobalScope` directly in your code; however, its properties and methods are inherited by more specific global scopes such as [DedicatedWorkerGlobalScope](Web-API-DedicatedWorkerGlobalScope--c75a0b4001.md) and [SharedWorkerGlobalScope](Web-API-SharedWorkerGlobalScope--cc1de6fd89.md). For example, you could import another script into the worker and print out the contents of the worker scope's `navigator` object using the following two lines:

```js
importScripts("foo.js");
console.log(navigator);
```

> [!NOTE]
> Since the global scope of the worker script is effectively the global scope of the worker you are running ([DedicatedWorkerGlobalScope](Web-API-DedicatedWorkerGlobalScope--c75a0b4001.md) or whatever) and all worker global scopes inherit methods, properties, etc. from `WorkerGlobalScope`, you can run lines such as those above without specifying a parent object.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/WorkerGlobalScope)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/WorkerGlobalScope)

## See also

- Other global object interface: [Window](Web-API-Window--0813be973f.md), [DedicatedWorkerGlobalScope](Web-API-DedicatedWorkerGlobalScope--c75a0b4001.md), [SharedWorkerGlobalScope](Web-API-SharedWorkerGlobalScope--cc1de6fd89.md), [ServiceWorkerGlobalScope](Web-API-ServiceWorkerGlobalScope--0c19e75bbd.md)
- Other Worker-related interfaces: [Worker](Web-API-Worker--631c914a06.md), [WorkerLocation](Web-API-WorkerLocation--32008f1c6d.md) and [WorkerNavigator](Web-API-WorkerNavigator--25bfc519f1.md)
- [Using web workers](Web-API-Web_Workers_API-Using_web_workers--47f962bdea.md)
