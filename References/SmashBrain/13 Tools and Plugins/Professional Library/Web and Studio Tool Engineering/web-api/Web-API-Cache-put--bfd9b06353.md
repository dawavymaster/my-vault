---
title: 'MDN — Cache: put() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Cache/put
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 7c7f50ad26b382808c1b7f809a1676a812bddcf237672294efba6117ed097b60
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 277
---

# MDN — Cache: put() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Cache](Web-API-Cache--8ee2b05d75.md) · [Cache: add() method](Web-API-Cache-add--5b3f75f3af.md) · [Cache: addAll() method](Web-API-Cache-addAll--17c9a4a0d0.md) · [CacheStorage](Web-API-CacheStorage--e131246ef0.md) · [CacheStorage: match() method](Web-API-CacheStorage-match--bc51398c12.md) · [FetchEvent](Web-API-FetchEvent--91be10df86.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Cache/put) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/cache/put/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/cache/put/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.Cache.put`

## Reference text

*[secure context required]**[worker availability: see upstream page]*

The **`put()`** method of the
[Cache](Web-API-Cache--8ee2b05d75.md) interface allows key/value pairs to be added to the current
[Cache](Web-API-Cache--8ee2b05d75.md) object.

Often, you will just want to [fetch()](Web-API-Window-fetch--920006feb5.md)
one or more requests, then add the result straight to your cache. In such cases you are
better off using
[Cache.add()](Web-API-Cache-add--5b3f75f3af.md)/[Cache.addAll()](Web-API-Cache-addAll--17c9a4a0d0.md), as
they are shorthand functions for one or more of these operations.

```js
fetch(url).then((response) => {
  if (!response.ok) {
    throw new TypeError("Bad response status");
  }
  return cache.put(url, response);
});
```

> [!NOTE]
> `put()` will overwrite any key/value pair
> previously stored in the cache that matches the request.

> [!NOTE]
> [Cache.add](Web-API-Cache-add--5b3f75f3af.md)/[Cache.addAll](Web-API-Cache-addAll--17c9a4a0d0.md) do not
> cache responses with `Response.status` values that are not in the 200
> range, whereas `Cache.put` lets you store any request/response pair. As a
> result, [Cache.add](Web-API-Cache-add--5b3f75f3af.md)/[Cache.addAll](Web-API-Cache-addAll--17c9a4a0d0.md) can't be used to store
> opaque responses, whereas `Cache.put` can.

## Syntax

```js-nolint
put(request, response)
```

### Parameters

- `request`
  - : The [Request](Web-API-Request--770242b0f7.md) object or URL that you want to add to the cache.
- `response`
  - : The [Response](Web-API-Response--3be930f95e.md) you want to match up to the request.

### Return value

A [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that resolves with `undefined`.

### Exceptions

- [TypeError](../web-javascript/Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md)
  - : Returned if the URL scheme is not `http` or `https`.

## Examples

This example is from the MDN [simple-service-worker example](https://github.com/mdn/dom-examples/tree/main/service-worker/simple-service-worker) (see [simple-service-worker running live](https://bncb2v.csb.app/)).
Here we wait for a [FetchEvent](Web-API-FetchEvent--91be10df86.md) to fire. We construct a custom response
like so:

1. Check whether a match for the request is found in the [CacheStorage](Web-API-CacheStorage--e131246ef0.md)
   using [CacheStorage.match()](Web-API-CacheStorage-match--bc51398c12.md). If so, serve that.
2. If not, open the `v1` cache using `open()`, put the default
   network request in the cache using `Cache.put()` and return a
   clone of the default network request using `return response.clone()`. Clone
   is needed because `put()` consumes the response body.
3. If this fails (e.g., because the network is down), return a fallback response.

```js
let response;
const cachedResponse = caches
  .match(event.request)
  .then((r) => (r !== undefined ? r : fetch(event.request)))
  .then((r) => {
    response = r;
    caches.open("v1").then((cache) => cache.put(event.request, response));
    return response.clone();
  })
  .catch(() => caches.match("/gallery/myLittleVader.jpg"));
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Cache/put)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Cache/put)

## See also

- [Using Service Workers](Web-API-Service_Worker_API-Using_Service_Workers--82be93e4d0.md)
- [Cache](Web-API-Cache--8ee2b05d75.md)
- [Window.caches](https://developer.mozilla.org/en-US/docs/Web/API/Window/caches) and [WorkerGlobalScope.caches](https://developer.mozilla.org/en-US/docs/Web/API/WorkerGlobalScope/caches)
