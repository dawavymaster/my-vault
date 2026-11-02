---
title: 'MDN — Clients: claim() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Clients/claim
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 36c16982872fea911ee4a17c4ae4243d97b83920741cc71cdc044d758e0c4c6d
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 159
---

# MDN — Clients: claim() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [ServiceWorkerContainer](Web-API-ServiceWorkerContainer--1569890662.md) · [ServiceWorkerGlobalScope: skipWaiting() method](Web-API-ServiceWorkerGlobalScope-skipWaiting--7f0af45a32.md) · [Using Service Workers](Web-API-Service_Worker_API-Using_Service_Workers--82be93e4d0.md) · [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Clients/claim) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/clients/claim/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/clients/claim/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.Clients.claim`

## Reference text

*[worker availability: see upstream page]*

The **`claim()`** method of the [Clients](https://developer.mozilla.org/en-US/docs/Web/API/Clients) interface allows an active service worker to set itself as the [controller](https://developer.mozilla.org/en-US/docs/Web/API/ServiceWorkerContainer/controller) for all clients within its [scope](https://developer.mozilla.org/en-US/docs/Web/API/ServiceWorkerRegistration/scope).
This triggers a `controllerchange` event on [navigator.serviceWorker](Web-API-ServiceWorkerContainer--1569890662.md) in any clients that become controlled by this service worker.

When a service worker is initially registered, pages won't use it until they next
load. The `claim()` method causes those pages to be controlled immediately.
Be aware that this results in your service worker controlling pages that loaded
regularly over the network, or possibly via a different service worker.

## Syntax

```js-nolint
claim()
```

### Parameters

None.

### Return value

A [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that resolves to `undefined`.

## Examples

The following example uses `claim()` inside service worker's `activate` event listener so that clients loaded in the same scope do not need to be reloaded before their fetches will go through this service worker.

```js
self.addEventListener("activate", (event) => {
  event.waitUntil(clients.claim());
});
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Clients/claim)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Clients/claim)

## See also

- [Using Service Workers](Web-API-Service_Worker_API-Using_Service_Workers--82be93e4d0.md)
- [The service worker lifecycle](https://web.dev/articles/service-worker-lifecycle)
- [self.skipWaiting()](Web-API-ServiceWorkerGlobalScope-skipWaiting--7f0af45a32.md) - skip the service worker's waiting phase
