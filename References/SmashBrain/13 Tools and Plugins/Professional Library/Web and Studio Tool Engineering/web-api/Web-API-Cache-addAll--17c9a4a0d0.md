---
title: 'MDN — Cache: addAll() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Cache/addAll
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: e4249d4784c6c403f9bdb92516e902cb20f0b198ab4f3cb8c1ecb58f9491a7bc
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 255
---

# MDN — Cache: addAll() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Cache](Web-API-Cache--8ee2b05d75.md) · [ExtendableEvent: waitUntil() method](Web-API-ExtendableEvent-waitUntil--a90188e257.md) · [InstallEvent](Web-API-InstallEvent--d24f1898a1.md) · [Node: baseURI property](Web-API-Node-baseURI--386fa301b5.md) · [Request](Web-API-Request--770242b0f7.md) · [Request: Request() constructor](Web-API-Request-Request--407a86aee6.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Cache/addAll) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/cache/addall/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/cache/addall/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.Cache.addAll`

## Reference text

*[secure context required]**[worker availability: see upstream page]*

The **`addAll()`** method of the [Cache](Web-API-Cache--8ee2b05d75.md) interface takes an array of URLs, retrieves them, and adds the resulting response objects to the given cache. The request objects created during retrieval become keys to the stored response operations.

> [!NOTE]
> `addAll()` will overwrite any key/value pairs
> previously stored in the cache that match the request, but will fail if a
> resulting `put()` operation would overwrite a previous cache entry stored by the same `addAll()` method.

## Syntax

```js-nolint
addAll(requests)
```

### Parameters

- `requests`
  - : An array of requests for the resources you want to add to the cache. These can be [Request](Web-API-Request--770242b0f7.md) objects or URLs.

    These requests are used as parameters to the [Request()](Web-API-Request-Request--407a86aee6.md) constructor, so URLs follow the same rules as for that constructor. In particular, URLs may be relative to the base URL, which is the document's [baseURI](Web-API-Node-baseURI--386fa301b5.md) in a window context, or [WorkerGlobalScope.location](https://developer.mozilla.org/en-US/docs/Web/API/WorkerGlobalScope/location) in a worker context.

### Return value

A [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that resolves with `undefined`.

### Exceptions

- [TypeError](../web-javascript/Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md)
  - : The URL scheme is not `http` or `https`.

    The Response status is not in the 200 range (i.e., not a successful response.) This occurs if the request does not return successfully, but also if the request is a _cross-origin no-cors_ request (in which case the reported status is always 0.)

## Examples

This code block waits for an [InstallEvent](Web-API-InstallEvent--d24f1898a1.md) to fire, then runs
[waitUntil()](Web-API-ExtendableEvent-waitUntil--a90188e257.md) to handle the install process for
the app. This consists of calling [CacheStorage.open](https://developer.mozilla.org/en-US/docs/Web/API/CacheStorage/open) to create a new
cache, then using `addAll()` to add a series of assets to it.

```js
this.addEventListener("install", (event) => {
  event.waitUntil(
    caches
      .open("v1")
      .then((cache) =>
        cache.addAll([
          "/",
          "/index.html",
          "/style.css",
          "/app.js",
          "/image-list.js",
          "/star-wars-logo.jpg",
          "/gallery/",
          "/gallery/bountyHunters.jpg",
          "/gallery/myLittleVader.jpg",
          "/gallery/snowTroopers.jpg",
        ]),
      ),
  );
});
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Cache/addAll)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Cache/addAll)

## See also

- [Using Service Workers](Web-API-Service_Worker_API-Using_Service_Workers--82be93e4d0.md)
- [Cache](Web-API-Cache--8ee2b05d75.md)
- [Window.caches](https://developer.mozilla.org/en-US/docs/Web/API/Window/caches) and [WorkerGlobalScope.caches](https://developer.mozilla.org/en-US/docs/Web/API/WorkerGlobalScope/caches)
