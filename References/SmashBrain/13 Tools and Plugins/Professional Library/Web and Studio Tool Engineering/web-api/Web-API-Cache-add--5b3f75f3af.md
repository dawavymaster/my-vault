---
title: 'MDN — Cache: add() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Cache/add
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 5cc163ce92293bd2ec97605e689ff8911a93c3fa3afd356359e1bc13be386f8e
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 239
---

# MDN — Cache: add() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Cache](Web-API-Cache--8ee2b05d75.md) · [Cache: put() method](Web-API-Cache-put--bfd9b06353.md) · [ExtendableEvent: waitUntil() method](Web-API-ExtendableEvent-waitUntil--a90188e257.md) · [InstallEvent](Web-API-InstallEvent--d24f1898a1.md) · [Node: baseURI property](Web-API-Node-baseURI--386fa301b5.md) · [Request](Web-API-Request--770242b0f7.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Cache/add) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/cache/add/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/cache/add/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.Cache.add`

## Reference text

*[secure context required]**[worker availability: see upstream page]*

The **`add()`** method of the [Cache](Web-API-Cache--8ee2b05d75.md) interface takes a URL, retrieves it, and adds the resulting response object to the given cache.

The `add()` method is functionally equivalent to the following:

```js
fetch(url).then((response) => {
  if (!response.ok) {
    throw new TypeError("bad response status");
  }
  return cache.put(url, response);
});
```

For more complex operations, you'll need to use [Cache.put()](Web-API-Cache-put--bfd9b06353.md) directly.

> [!NOTE]
> `add()` will overwrite any key/value pair previously stored in the cache that matches the request.

## Syntax

```js-nolint
add(request)
```

### Parameters

- `request`
  - : A request for the resource you want to add to the cache. This can be a [Request](Web-API-Request--770242b0f7.md) object or a URL.

    This parameter is used as a parameter to the [Request()](Web-API-Request-Request--407a86aee6.md) constructor, so URLs follow the same rules as for that constructor. In particular, URLs may be relative to the base URL, which is the document's [baseURI](Web-API-Node-baseURI--386fa301b5.md) in a window context, or [WorkerGlobalScope.location](https://developer.mozilla.org/en-US/docs/Web/API/WorkerGlobalScope/location) in a worker context.

### Return value

A [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that resolves with `undefined`.

### Exceptions

- [TypeError](../web-javascript/Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md)
  - : The URL scheme is not `http` or `https`.

    The Response status is not in the 200 range (i.e., not a successful response.) This occurs if the request does not return successfully, but also if the request is a _cross-origin no-cors_ request (in which case the reported status is always 0.)

## Examples

This code block waits for an [InstallEvent](Web-API-InstallEvent--d24f1898a1.md) to fire, then calls [waitUntil()](Web-API-ExtendableEvent-waitUntil--a90188e257.md) to handle the install process for the app. This consists of calling [CacheStorage.open](https://developer.mozilla.org/en-US/docs/Web/API/CacheStorage/open) to create a new cache, then using `Cache.add` to add an asset to it.

```js
this.addEventListener("install", (event) => {
  event.waitUntil(caches.open("v1").then((cache) => cache.add("/index.html")));
});
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Cache/add)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Cache/add)

## See also

- [Using Service Workers](Web-API-Service_Worker_API-Using_Service_Workers--82be93e4d0.md)
- [Cache](Web-API-Cache--8ee2b05d75.md)
- [Window.caches](https://developer.mozilla.org/en-US/docs/Web/API/Window/caches) and [WorkerGlobalScope.caches](https://developer.mozilla.org/en-US/docs/Web/API/WorkerGlobalScope/caches)
