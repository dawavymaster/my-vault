---
title: 'MDN — CacheStorage: match() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/CacheStorage/match
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: d61ad64b1ce16780aba445ef64ef1a195f806c203a9b069a92dfacc55b6f5aac
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 387
---

# MDN — CacheStorage: match() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Cache](Web-API-Cache--8ee2b05d75.md) · [Cache: match() method](Web-API-Cache-match--2b3b1d5b98.md) · [Cache: put() method](Web-API-Cache-put--bfd9b06353.md) · [CacheStorage](Web-API-CacheStorage--e131246ef0.md) · [CacheStorage: keys() method](Web-API-CacheStorage-keys--d2ed1ba7fd.md) · [FetchEvent](Web-API-FetchEvent--91be10df86.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/CacheStorage/match) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/cachestorage/match/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/cachestorage/match/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.CacheStorage.match`

## Reference text

*[secure context required]**[worker availability: see upstream page]*

The **`match()`** method of the [CacheStorage](Web-API-CacheStorage--e131246ef0.md) interface checks if a given [Request](Web-API-Request--770242b0f7.md) or URL string is a key for a stored [Response](Web-API-Response--3be930f95e.md).
This method returns a [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) for a [Response](Web-API-Response--3be930f95e.md), or a [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) which resolves to `undefined` if no match is found.

You can access `CacheStorage` through the [Window.caches](https://developer.mozilla.org/en-US/docs/Web/API/Window/caches) property in windows or through the [WorkerGlobalScope.caches](https://developer.mozilla.org/en-US/docs/Web/API/WorkerGlobalScope/caches) property in workers.

`Cache` objects are searched in creation order.

> [!NOTE]
> `caches.match()` is a convenience method.
> Equivalent functionality is to call [cache.match()](Web-API-Cache-match--2b3b1d5b98.md) on each cache (in the order returned by [caches.keys()](Web-API-CacheStorage-keys--d2ed1ba7fd.md)) until a [Response](Web-API-Response--3be930f95e.md) is returned.

## Syntax

```js-nolint
match(request)
match(request, options)
```

### Parameters

- `request`
  - : The [Request](Web-API-Request--770242b0f7.md) you want to match. This can be a [Request](Web-API-Request--770242b0f7.md)
    object or a URL string.
- `options` *[optional]*
  - : An object whose properties control how matching is done in the `match`
    operation. The available options are:
    - `ignoreSearch`
      - : A boolean value that specifies whether the
        matching process should ignore the query string in the URL. For example, if set
        to `true`, the `?value=bar` part of
        `https://example.com/?value=bar` would be ignored when performing a match.
        It defaults to `false`.
    - `ignoreMethod`
      - : A boolean value that, when set to
        `true`, prevents matching operations from validating the
        [Request](Web-API-Request--770242b0f7.md) `http` method (normally only `GET`
        and `HEAD` are allowed.) It defaults to `false`.
    - `ignoreVary`
      - : A boolean value that, when set to
        `true`, tells the matching operation not to perform `VARY`
        header matching. In other words, if the URL matches you will get a match
        regardless of whether the [Response](Web-API-Response--3be930f95e.md) object has a `VARY`
        header or not. It defaults to `false`.
    - `cacheName`
      - : A string that represents a specific
        cache to search within.

### Return value

A [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that resolves to the matching [Response](Web-API-Response--3be930f95e.md). If
no matching response to the specified request is found, the promise resolves
with `undefined`.

## Examples

This example is from the MDN [simple service worker example](https://github.com/mdn/dom-examples/tree/main/service-worker/simple-service-worker) (see [simple service worker running live](https://bncb2v.csb.app/)).
Here we wait for a [FetchEvent](Web-API-FetchEvent--91be10df86.md) to fire. We construct a custom response
like so:

1. Check whether a match for the request is found in the [CacheStorage](Web-API-CacheStorage--e131246ef0.md)
   using `CacheStorage.match()`. If so, serve that.
2. If not, open the `v1` cache using `open()`, put the default
   network request in the cache using [Cache.put()](Web-API-Cache-put--bfd9b06353.md) and return a
   clone of the default network request using `return response.clone()`. The
   last is necessary because `put()` consumes the response body.
3. If this fails (e.g., because the network is down), return a fallback response.

```js
self.addEventListener("fetch", (event) => {
  event.respondWith(
    caches.match(event.request).then((response) => {
      // caches.match() always resolves
      // but in case of success response will have value
      if (response !== undefined) {
        return response;
      }
      return fetch(event.request)
        .then((response) => {
          // response may be used only once
          // we need to save clone to put one copy in cache
          // and serve second one
          let responseClone = response.clone();

          caches
            .open("v1")
            .then((cache) => cache.put(event.request, responseClone));
          return response;
        })
        .catch(() => caches.match("/gallery/myLittleVader.jpg"));
    }),
  );
});
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/CacheStorage/match)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/CacheStorage/match)

## See also

- [Using Service Workers](Web-API-Service_Worker_API-Using_Service_Workers--82be93e4d0.md)
- [Cache](Web-API-Cache--8ee2b05d75.md)
- [Window.caches](https://developer.mozilla.org/en-US/docs/Web/API/Window/caches) and [WorkerGlobalScope.caches](https://developer.mozilla.org/en-US/docs/Web/API/WorkerGlobalScope/caches)
