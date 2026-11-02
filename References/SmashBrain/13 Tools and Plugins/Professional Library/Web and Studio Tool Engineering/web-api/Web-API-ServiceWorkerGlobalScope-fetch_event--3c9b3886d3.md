---
title: 'MDN — ServiceWorkerGlobalScope: fetch event'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/ServiceWorkerGlobalScope/fetch_event
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 5bce765ea14de502cc65fb6ef692688445508adb2207048225b028d4b3054cc5
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 448
---

# MDN — ServiceWorkerGlobalScope: fetch event

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Cache](Web-API-Cache--8ee2b05d75.md) · [EventTarget: addEventListener() method](Web-API-EventTarget-addEventListener--62919e8c7d.md) · [FetchEvent](Web-API-FetchEvent--91be10df86.md) · [FetchEvent: respondWith() method](Web-API-FetchEvent-respondWith--2b40a27dff.md) · [Request](Web-API-Request--770242b0f7.md) · [Request: destination property](Web-API-Request-destination--0e9848a408.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/ServiceWorkerGlobalScope/fetch_event) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/serviceworkerglobalscope/fetch_event/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/serviceworkerglobalscope/fetch_event/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-event`
- browser-compat: `api.ServiceWorkerGlobalScope.fetch_event`

## Reference text

*[secure context required]**[worker availability: see upstream page]*

The **`fetch`** event of the [ServiceWorkerGlobalScope](Web-API-ServiceWorkerGlobalScope--0c19e75bbd.md) interface is fired in the service worker's global scope when the main app thread makes a network request. It enables the service worker to intercept network requests and send customized responses (for example, from a local cache).

This event is not cancelable and does not bubble.

## Syntax

Use the event name in methods like [addEventListener()](Web-API-EventTarget-addEventListener--62919e8c7d.md), or set an event handler property.

```js-nolint
addEventListener("fetch", (event) => { })

onfetch = (event) => { }
```

## Description

The `fetch` event is fired in the service worker's global scope when the main app thread makes a network request. This includes not only explicit [fetch()](Web-API-WorkerGlobalScope-fetch--708be0e989.md) calls from the main thread, but also implicit network requests to load pages and subresources (such as JavaScript, CSS, and images) made by the browser following page navigation.

The event handler is passed a [FetchEvent](Web-API-FetchEvent--91be10df86.md) object, which provides access to the request as a [Request](Web-API-Request--770242b0f7.md) instance.

The `FetchEvent` also provides a [respondWith()](Web-API-FetchEvent-respondWith--2b40a27dff.md) method, that takes a [Response](Web-API-Response--3be930f95e.md) (or a `Promise` that resolves to a `Response`) as a parameter.
This enables the service worker event handler to provide the response that is returned to the request in the main thread.

For example, the service worker can return:

- A locally cached response retrieved from the [Cache](Web-API-Cache--8ee2b05d75.md) interface.
- A response that the service worker synthesizes, using methods like [Response.json()](Web-API-Response-json--445652681c.md) or the [Response()](Web-API-Response-Response--9d25c8b52d.md) constructor.
- A network error, using the [Response.error()](Web-API-Response-error_static--87e4c46c33.md) method. This will cause the `fetch()` call to reject.

The `respondWith()` method can only be called once for a given request. If multiple `fetch` event listeners are added, they will be called in the order they were registered until one of them calls `respondWith()`.

The `respondWith()` method must be called synchronously: that is, you can't call it in a `then` handler.

Typically, a `fetch` event handler will execute different strategies depending on features of the request such as its URL:

```js
function strategy1() {
  return fetch("picnic.jpg");
}

function strategy2() {
  return Response.error();
}

const pattern1 = /^\/salamander/;
const pattern2 = /^\/lizard/;

self.addEventListener("fetch", (event) => {
  const url = new URL(event.request.url);
  if (pattern1.test(url.pathname)) {
    event.respondWith(strategy1());
  } else if (pattern2.test(url.pathname)) {
    event.respondWith(strategy2());
  }
});
```

If `respondWith()` is not called in the handler, then the user agent automatically makes the original network request.
For example, in the code above, all requests that do not match `pattern1` or `pattern2` are made as if the service worker did not exist.

## Event type

A [FetchEvent](Web-API-FetchEvent--91be10df86.md).

## Examples

### Cache falling back to network

This `fetch` event handler first tries to find the response in the cache. If a response is found, it returns the cached response. Otherwise, it tries to fetch the resource from the network.

```js
async function cacheThenNetwork(request) {
  const cachedResponse = await caches.match(request);
  if (cachedResponse) {
    console.log("Found response in cache:", cachedResponse);
    return cachedResponse;
  }
  console.log("Falling back to network");
  return fetch(request);
}

self.addEventListener("fetch", (event) => {
  console.log(`Handling fetch event for ${event.request.url}`);
  event.respondWith(cacheThenNetwork(event.request));
});
```

### Cache only

This `fetch` event handler implements a "cache only" policy for scripts and stylesheets. If the request's [destination](Web-API-Request-destination--0e9848a408.md) property is `"script"` or `"style"`, the handler only looks in the cache, returning an error if the response was not found.
All other requests go through to the network.

```js
async function cacheOnly(request) {
  const cachedResponse = await caches.match(request);
  if (cachedResponse) {
    console.log("Found response in cache:", cachedResponse);
    return cachedResponse;
  }
  return Response.error();
}

self.addEventListener("fetch", (event) => {
  if (
    event.request.destination === "script" ||
    event.request.destination === "style"
  ) {
    event.respondWith(cacheOnly(event.request));
  }
});
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/ServiceWorkerGlobalScope/fetch_event)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/ServiceWorkerGlobalScope/fetch_event)

## See also

- [Using Service Workers](Web-API-Service_Worker_API-Using_Service_Workers--82be93e4d0.md)
- [Service workers basic code example](https://github.com/mdn/dom-examples/tree/main/service-worker/simple-service-worker)
- [fetch()](Web-API-WorkerGlobalScope-fetch--708be0e989.md) method
- [Request](Web-API-Request--770242b0f7.md) interface
- [Response](Web-API-Response--3be930f95e.md) interface
