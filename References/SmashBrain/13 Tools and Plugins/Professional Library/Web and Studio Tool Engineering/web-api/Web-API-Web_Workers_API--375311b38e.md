---
title: MDN — Web Workers API
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Web_Workers_API
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: e3e2e55d8e51f84ab7734eccccea746d737ff233ee66e77d9ecd59b8aeb43947
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 636
---

# MDN — Web Workers API

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Origin](../glossary/Glossary-Origin--63ebd9f4a6.md) · [DedicatedWorkerGlobalScope](Web-API-DedicatedWorkerGlobalScope--c75a0b4001.md) · [ServiceWorkerGlobalScope](Web-API-ServiceWorkerGlobalScope--0c19e75bbd.md) · [Service Worker API](Web-API-Service_Worker_API--dd1581f80f.md) · [SharedWorker](Web-API-SharedWorker--7e151cc5c5.md) · [SharedWorkerGlobalScope](Web-API-SharedWorkerGlobalScope--cc1de6fd89.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Web_Workers_API) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/web_workers_api/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/web_workers_api/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-overview`
- spec-urls: `https://html.spec.whatwg.org/multipage/workers.html#workers`

## Reference text

[MDN DefaultAPISidebar — Web Workers API](https://developer.mozilla.org/en-US/docs/Web/API/Web_Workers_API)

**Web Workers** makes it possible to run a script operation in a background thread separate from the main execution thread of a web application. The advantage of this is that laborious processing can be performed in a separate thread, allowing the main (usually the UI) thread to run without being blocked/slowed down.

## Concepts and usage

A worker is an object created using a constructor (e.g., [Worker()](Web-API-Worker-Worker--4ec6c69720.md)) that runs a named JavaScript file — this file contains the code that will run in the worker thread.

In addition to the standard [JavaScript](../web-javascript/Web-JavaScript--814772e047.md) set of functions (such as [String](../web-javascript/Web-JavaScript-Reference-Global_Objects-String--f51671f85b.md), [Array](../web-javascript/Web-JavaScript-Reference-Global_Objects-Array--7d63b9ddc6.md), [Object](../web-javascript/Web-JavaScript-Reference-Global_Objects-Object--55db2b39ff.md), [JSON](../web-javascript/Web-JavaScript-Reference-Global_Objects-JSON--75bab3eb88.md), etc.), you can run almost any code you like inside a worker thread. There are some exceptions: for example, you can't directly manipulate the DOM from inside a worker, or use some default methods and properties of the [Window](Web-API-Window--0813be973f.md) object. For information about the code that you _can_ run see [supported functions](Web-API-Web_Workers_API-Functions_and_classes_available_to_worker--aac14d9d59.md), and [supported Web APIs](Web-API-Web_Workers_API-Functions_and_classes_available_to_worker--aac14d9d59.md).

Data is sent between workers and the main thread via a system of messages — both sides send their messages using the `postMessage()` method, and respond to messages via the `onmessage` event handler (the message is contained within the [message](https://developer.mozilla.org/en-US/docs/Web/API/Worker/message_event) event's `data` property). The data is copied rather than shared.

Workers may in turn spawn new workers, as long as those workers are hosted within the same [origin](../glossary/Glossary-Origin--63ebd9f4a6.md) as the parent page.

In addition, workers can make network requests using the [fetch()](Web-API-WorkerGlobalScope-fetch--708be0e989.md) or [XMLHttpRequest](Web-API-XMLHttpRequest--5aa22a9d3f.md) APIs (although note that the [responseXML](Web-API-XMLHttpRequest-responseXML--b1fdfa4daf.md) attribute of `XMLHttpRequest` will always be `null`).

### Worker types

There are a number of different types of workers:

- [Dedicated workers](Web-API-Worker--631c914a06.md) are workers that are utilized by a single script. This context is represented by a [DedicatedWorkerGlobalScope](Web-API-DedicatedWorkerGlobalScope--c75a0b4001.md) object.
- [Shared workers](Web-API-SharedWorker--7e151cc5c5.md) are workers that can be utilized by multiple scripts running in different windows, IFrames, etc., as long as they are in the same domain as the worker. They are a little more complex than dedicated workers — scripts must communicate via an active port.
- [Service Workers](https://developer.mozilla.org/en-US/docs/Web/API/Service%20Worker%20API) essentially act as proxy servers that sit between web applications, the browser, and the network (when available). They are intended, among other things, to enable the creation of effective offline experiences, intercept network requests and take appropriate action based on whether the network is available, and update assets residing on the server. They will also allow access to push notifications and background sync APIs.

### Worker contexts

While [Window](Web-API-Window--0813be973f.md) is not directly available to workers, many of the same methods are defined in a shared mixin (`WindowOrWorkerGlobalScope`), and made available to workers through their own [WorkerGlobalScope](Web-API-WorkerGlobalScope--22f2def4ea.md)-derived contexts:

- [DedicatedWorkerGlobalScope](Web-API-DedicatedWorkerGlobalScope--c75a0b4001.md) for dedicated workers
- [SharedWorkerGlobalScope](Web-API-SharedWorkerGlobalScope--cc1de6fd89.md) for shared workers
- [ServiceWorkerGlobalScope](Web-API-ServiceWorkerGlobalScope--0c19e75bbd.md) for [service workers](Web-API-Service_Worker_API--dd1581f80f.md)

## Interfaces

- [Worker](Web-API-Worker--631c914a06.md)
  - : Represents a running worker thread, allowing you to pass messages to the running worker code.
- [WorkerLocation](Web-API-WorkerLocation--32008f1c6d.md)
  - : Defines the absolute location of the script executed by the [Worker](Web-API-Worker--631c914a06.md).
- [SharedWorker](Web-API-SharedWorker--7e151cc5c5.md)
  - : Represents a specific kind of worker that can be accessed from several [browsing contexts](https://developer.mozilla.org/en-US/docs/Glossary/browsing%20context) (i.e., windows, tabs, or iframes) or even other workers.
- [WorkerGlobalScope](Web-API-WorkerGlobalScope--22f2def4ea.md)
  - : Represents the generic scope of any worker (doing the same job as [Window](Web-API-Window--0813be973f.md) does for normal web content). Different types of worker have scope objects that inherit from this interface and add more specific features.
- [DedicatedWorkerGlobalScope](Web-API-DedicatedWorkerGlobalScope--c75a0b4001.md)
  - : Represents the scope of a dedicated worker, inheriting from [WorkerGlobalScope](Web-API-WorkerGlobalScope--22f2def4ea.md) and adding some dedicated features.
- [SharedWorkerGlobalScope](Web-API-SharedWorkerGlobalScope--cc1de6fd89.md)
  - : Represents the scope of a shared worker, inheriting from [WorkerGlobalScope](Web-API-WorkerGlobalScope--22f2def4ea.md) and adding some dedicated features.
- [WorkerNavigator](Web-API-WorkerNavigator--25bfc519f1.md)
  - : Represents the identity and state of the user agent (the client).

## Examples

We have created a couple of demos to show web worker usage:

- [Basic dedicated worker example](https://github.com/mdn/dom-examples/tree/main/web-workers/simple-web-worker) ([run dedicated worker](https://mdn.github.io/dom-examples/web-workers/simple-web-worker/)).
- [Basic shared worker example](https://github.com/mdn/dom-examples/tree/main/web-workers/simple-shared-worker) ([run shared worker](https://mdn.github.io/dom-examples/web-workers/simple-shared-worker/)).
- [OffscreenCanvas worker example](https://github.com/mdn/dom-examples/tree/main/web-workers/offscreen-canvas-worker) ([run OffscreenCanvas worker](https://mdn.github.io/dom-examples/web-workers/offscreen-canvas-worker/)).

You can find out more information on how these demos work in [Using Web Workers](Web-API-Web_Workers_API-Using_web_workers--47f962bdea.md).

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Web_Workers_API)

## See also

- [Using Web Workers](Web-API-Web_Workers_API-Using_web_workers--47f962bdea.md)
- [Worker](Web-API-Worker--631c914a06.md) interface
- [SharedWorker](Web-API-SharedWorker--7e151cc5c5.md) interface
- [Service Worker API](https://developer.mozilla.org/en-US/docs/Web/API/Service%20Worker%20API)
