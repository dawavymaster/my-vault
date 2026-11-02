---
title: MDN — Functions and classes available to Web Workers
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Web_Workers_API/Functions_and_classes_available_to_workers
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 84d557bc5db12f7b87c5383fd63f17420e3c87ccfd605d19050e6ca818d2b2de
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 153
---

# MDN — Functions and classes available to Web Workers

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DedicatedWorkerGlobalScope: cancelAnimationFrame() method](Web-API-DedicatedWorkerGlobalScope-cancelAnimationFrame--62cf442169.md) · [DedicatedWorkerGlobalScope: postMessage() method](Web-API-DedicatedWorkerGlobalScope-postMessage--3280c83f24.md) · [DedicatedWorkerGlobalScope: requestAnimationFrame() method](Web-API-DedicatedWorkerGlobalScope-requestAnimationFrame--2b1ce907cb.md) · [Using Web Workers](Web-API-Web_Workers_API-Using_web_workers--47f962bdea.md) · [Worker](Web-API-Worker--631c914a06.md) · [WorkerGlobalScope](Web-API-WorkerGlobalScope--22f2def4ea.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Web_Workers_API/Functions_and_classes_available_to_workers) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/web_workers_api/functions_and_classes_available_to_workers/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/web_workers_api/functions_and_classes_available_to_workers/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `guide`

## Reference text

[MDN DefaultAPISidebar — Web Workers API](https://developer.mozilla.org/en-US/docs/Web/API/Web_Workers_API/Functions_and_classes_available_to_workers)

In addition to the standard [JavaScript](../web-javascript/Web-JavaScript--814772e047.md) set of functions (such as [String](../web-javascript/Web-JavaScript-Reference-Global_Objects-String--f51671f85b.md), [Array](../web-javascript/Web-JavaScript-Reference-Global_Objects-Array--7d63b9ddc6.md), [Object](../web-javascript/Web-JavaScript-Reference-Global_Objects-Object--55db2b39ff.md), [JSON](../web-javascript/Web-JavaScript-Reference-Global_Objects-JSON--75bab3eb88.md), etc.), there are a variety of functions (and APIs) available in the workers. This article provides a list of those.

## Functions available in workers

The following functions are available to workers:

- [WorkerGlobalScope.atob()](https://developer.mozilla.org/en-US/docs/Web/API/WorkerGlobalScope/atob)
- [WorkerGlobalScope.btoa()](Web-API-WorkerGlobalScope-btoa--a9fbc99c2e.md)
- [WorkerGlobalScope.clearInterval()](https://developer.mozilla.org/en-US/docs/Web/API/WorkerGlobalScope/clearInterval)
- [WorkerGlobalScope.clearTimeout()](https://developer.mozilla.org/en-US/docs/Web/API/WorkerGlobalScope/clearTimeout)
- [WorkerGlobalScope.createImageBitmap()](Web-API-WorkerGlobalScope-createImageBitmap--4d1fb7885a.md)
- [WorkerGlobalScope.dump()](https://developer.mozilla.org/en-US/docs/Web/API/WorkerGlobalScope/dump) [Upstream template: non-standard_inline]
- [WorkerGlobalScope.fetch()](Web-API-WorkerGlobalScope-fetch--708be0e989.md)
- [WorkerGlobalScope.queueMicrotask()](Web-API-WorkerGlobalScope-queueMicrotask--5c481d237a.md)
- [WorkerGlobalScope.reportError()](https://developer.mozilla.org/en-US/docs/Web/API/WorkerGlobalScope/reportError)
- [WorkerGlobalScope.setInterval()](Web-API-WorkerGlobalScope-setInterval--7c97564419.md)
- [WorkerGlobalScope.setTimeout()](Web-API-WorkerGlobalScope-setTimeout--644197f5b3.md)
- [WorkerGlobalScope.structuredClone()](Web-API-WorkerGlobalScope-structuredClone--afa1b83751.md)
- [DedicatedWorkerGlobalScope.postMessage()](Web-API-DedicatedWorkerGlobalScope-postMessage--3280c83f24.md) (dedicated workers only)
- [DedicatedWorkerGlobalScope.requestAnimationFrame()](Web-API-DedicatedWorkerGlobalScope-requestAnimationFrame--2b1ce907cb.md) (dedicated workers only)
- [DedicatedWorkerGlobalScope.cancelAnimationFrame()](Web-API-DedicatedWorkerGlobalScope-cancelAnimationFrame--62cf442169.md) (dedicated workers only)

The following functions are **only** available to workers:

- [WorkerGlobalScope.importScripts()](Web-API-WorkerGlobalScope-importScripts--a3babe0af0.md)

## Web APIs available in workers

> [!NOTE]
> If a listed API is supported by a platform in a particular version, then it can generally be assumed to be available in web workers. You can test support for a particular object or function using the [Worker Playground](https://mdn.github.io/dom-examples/web-workers/worker-playground/).

The following Web APIs are available to workers:

- [Background Fetch API](https://developer.mozilla.org/en-US/docs/Web/API/Background%20Fetch%20API)
- [Background Synchronization API](https://developer.mozilla.org/en-US/docs/Web/API/Background%20Synchronization%20API)
- [Barcode Detection API](https://developer.mozilla.org/en-US/docs/Web/API/Barcode%20Detection%20API)
- [Broadcast Channel API](https://developer.mozilla.org/en-US/docs/Web/API/Broadcast%20Channel%20API)
- [Canvas API](https://developer.mozilla.org/en-US/docs/Web/API/Canvas%20API)
- [Channel Messaging API](https://developer.mozilla.org/en-US/docs/Web/API/Channel%20Messaging%20API)
- [Compression Streams API](https://developer.mozilla.org/en-US/docs/Web/API/Compression%20Streams%20API)
- [Compute Pressure API](https://developer.mozilla.org/en-US/docs/Web/API/Compute%20Pressure%20API)
- [Console API](https://developer.mozilla.org/en-US/docs/Web/API/Console%20API)
- [Content Index API](https://developer.mozilla.org/en-US/docs/Web/API/Content%20Index%20API)
- [Cookie Store API](https://developer.mozilla.org/en-US/docs/Web/API/Cookie%20Store%20API) (service workers only)
- [CSS Font Loading API](https://developer.mozilla.org/en-US/docs/Web/API/CSS%20Font%20Loading%20API)
- [CSS Typed Object Model API](https://developer.mozilla.org/en-US/docs/Web/API/CSS%20Typed%20Object%20Model%20API) (excluding [StylePropertyMap](https://developer.mozilla.org/en-US/docs/Web/API/StylePropertyMap))
- [Encoding API](https://developer.mozilla.org/en-US/docs/Web/API/Encoding%20API)
- [Fetch API](https://developer.mozilla.org/en-US/docs/Web/API/Fetch%20API)
- [File API](https://developer.mozilla.org/en-US/docs/Web/API/File%20API)
- [File System API](https://developer.mozilla.org/en-US/docs/Web/API/File%20System%20API)
- [Idle Detection API](https://developer.mozilla.org/en-US/docs/Web/API/Idle%20Detection%20API)
- [IndexedDB API](https://developer.mozilla.org/en-US/docs/Web/API/IndexedDB%20API)
- [Media Capabilities API](https://developer.mozilla.org/en-US/docs/Web/API/Media%20Capabilities%20API)
- [Media Source Extensions API](https://developer.mozilla.org/en-US/docs/Web/API/Media%20Source%20Extensions%20API) (dedicated workers only)
- [Network Information API](https://developer.mozilla.org/en-US/docs/Web/API/Network%20Information%20API)
- [Notifications API](https://developer.mozilla.org/en-US/docs/Web/API/Notifications%20API)
- [Payment Handler API](https://developer.mozilla.org/en-US/docs/Web/API/Payment%20Handler%20API)
- [Performance API](https://developer.mozilla.org/en-US/docs/Web/API/Performance%20API)
- [Permissions API](https://developer.mozilla.org/en-US/docs/Web/API/Permissions%20API)
- [Prioritized Task Scheduling API](https://developer.mozilla.org/en-US/docs/Web/API/Prioritized%20Task%20Scheduling%20API)
- [Push API](https://developer.mozilla.org/en-US/docs/Web/API/Push%20API)
- [Reporting API](https://developer.mozilla.org/en-US/docs/Web/API/Reporting%20API)
- [Server-Sent Events](https://developer.mozilla.org/en-US/docs/Web/API/Server-Sent%20Events)
- [Service Worker API](https://developer.mozilla.org/en-US/docs/Web/API/Service%20Worker%20API)
- [Streams API](https://developer.mozilla.org/en-US/docs/Web/API/Streams%20API)
- [Trusted Types API](https://developer.mozilla.org/en-US/docs/Web/API/Trusted%20Types%20API)
- [URL API](https://developer.mozilla.org/en-US/docs/Web/API/URL%20API)
- [URL Pattern API](https://developer.mozilla.org/en-US/docs/Web/API/URL%20Pattern%20API)
- [User-Agent Client Hints API](https://developer.mozilla.org/en-US/docs/Web/API/User-Agent%20Client%20Hints%20API)
- [Web Crypto API](https://developer.mozilla.org/en-US/docs/Web/API/Web%20Crypto%20API)
- [Web Locks API](https://developer.mozilla.org/en-US/docs/Web/API/Web%20Locks%20API)
- [Web Serial API](https://developer.mozilla.org/en-US/docs/Web/API/Web%20Serial%20API)
- [Web Periodic Background Synchronization API](https://developer.mozilla.org/en-US/docs/Web/API/Web%20Periodic%20Background%20Synchronization%20API)
- [WebCodecs API](https://developer.mozilla.org/en-US/docs/Web/API/WebCodecs%20API)
- [WebGL API](https://developer.mozilla.org/en-US/docs/Web/API/WebGL%20API)
- [WebGPU API](https://developer.mozilla.org/en-US/docs/Web/API/WebGPU%20API)
- [WebHID API](https://developer.mozilla.org/en-US/docs/Web/API/WebHID%20API) (dedicated and service workers only)
- [WebUSB API](https://developer.mozilla.org/en-US/docs/Web/API/WebUSB%20API)
- [WebSockets API](https://developer.mozilla.org/en-US/docs/Web/API/WebSockets%20API)
- [XMLHttpRequest API](https://developer.mozilla.org/en-US/docs/Web/API/XMLHttpRequest%20API)

Workers can also spawn other workers, so these APIs are also available:

- [Worker](Web-API-Worker--631c914a06.md)
- [WorkerGlobalScope](Web-API-WorkerGlobalScope--22f2def4ea.md)
- [WorkerLocation](Web-API-WorkerLocation--32008f1c6d.md)
- [WorkerNavigator](Web-API-WorkerNavigator--25bfc519f1.md)

## See also

- [Using web workers](Web-API-Web_Workers_API-Using_web_workers--47f962bdea.md)
- [Worker](Web-API-Worker--631c914a06.md)
