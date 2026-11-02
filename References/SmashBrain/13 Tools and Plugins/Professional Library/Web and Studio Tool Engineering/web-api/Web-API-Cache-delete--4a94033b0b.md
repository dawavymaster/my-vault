---
title: 'MDN — Cache: delete() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Cache/delete
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 34092025b6065f85378d7d1f709ed36c45d2c65d19e4fd995132114865cb257d
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 235
---

# MDN — Cache: delete() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Cache](Web-API-Cache--8ee2b05d75.md) · [Request](Web-API-Request--770242b0f7.md) · [Response](Web-API-Response--3be930f95e.md) · [Using Service Workers](Web-API-Service_Worker_API-Using_Service_Workers--82be93e4d0.md) · [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Cache/delete) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/cache/delete/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/cache/delete/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.Cache.delete`

## Reference text

*[secure context required]**[worker availability: see upstream page]*

The **`delete()`** method of the [Cache](Web-API-Cache--8ee2b05d75.md) interface finds the [Cache](Web-API-Cache--8ee2b05d75.md) entry whose key is the request, and if found, deletes the [Cache](Web-API-Cache--8ee2b05d75.md) entry and returns a [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that resolves to `true`.
If no [Cache](Web-API-Cache--8ee2b05d75.md) entry is found, it resolves to `false`.

## Syntax

```js-nolint
delete(request)
delete(request, options)
```

### Parameters

- `request`
  - : The [Request](Web-API-Request--770242b0f7.md) you are looking to delete.
    This can be a `Request` object or a URL.
- `options` *[optional]*
  - : An object whose properties control how matching is done in the `delete` operation.
    The available options are:
    - `ignoreSearch`
      - : A boolean value that specifies whether the matching process should ignore the query string in the URL.
        If set to `true`, the `?value=bar` part of `https://example.com/?value=bar` would be ignored when performing a match.
        It defaults to `false`.
    - `ignoreMethod`
      - : A boolean value that, when set to
        `true`, prevents matching operations from validating the
        [Request](Web-API-Request--770242b0f7.md) `HTTP` method (normally only `GET`
        and `HEAD` are allowed.) It defaults to `false`.
    - `ignoreVary`
      - : A boolean value that, when set to
        `true`, tells the matching operation not to perform `VARY`
        header matching. In other words, if the URL matches you will get a match
        regardless of whether the [Response](Web-API-Response--3be930f95e.md) object has a `VARY`
        header. It defaults to `false`.
    - `cacheName`
      - : A string that represents a specific cache to search within. Note that this option is ignored by `Cache.delete()`.

### Return value

A [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that resolves to `true` if the cache entry is
deleted, or `false` otherwise.

## Examples

```js
caches
  .open("v1")
  .then((cache) => cache.delete("/images/image.png"))
  .then((response) => {
    someUIUpdateFunction();
  });
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Cache/delete)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Cache/delete)

## See also

- [Using Service Workers](Web-API-Service_Worker_API-Using_Service_Workers--82be93e4d0.md)
- [Cache](Web-API-Cache--8ee2b05d75.md)
- [Window.caches](https://developer.mozilla.org/en-US/docs/Web/API/Window/caches) and [WorkerGlobalScope.caches](https://developer.mozilla.org/en-US/docs/Web/API/WorkerGlobalScope/caches)
