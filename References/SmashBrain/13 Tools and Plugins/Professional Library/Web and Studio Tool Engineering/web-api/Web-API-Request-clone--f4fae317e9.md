---
title: 'MDN — Request: clone() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Request/clone
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 49c178d948559da7d01481993e8db2e1450aafcf505657c10f591d04108b159f
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 189
---

# MDN — Request: clone() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [ReadableStream: tee() method](Web-API-ReadableStream-tee--3da9cf3306.md) · [Request](Web-API-Request--770242b0f7.md) · [Request: Request() constructor](Web-API-Request-Request--407a86aee6.md) · [Service Worker API](Web-API-Service_Worker_API--dd1581f80f.md) · [HTTP: Hypertext Transfer Protocol](../web-http/Web-HTTP--b32a60486b.md) · [Cross-Origin Resource Sharing (CORS)](../web-http/Web-HTTP-Guides-CORS--171fb169f5.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Request/clone) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/request/clone/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/request/clone/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.Request.clone`

## Reference text

*[worker availability: see upstream page]*

The **`clone()`** method of the [Request](Web-API-Request--770242b0f7.md) interface creates a copy of the current `Request` object.

Like the underlying [ReadableStream.tee](Web-API-ReadableStream-tee--3da9cf3306.md) api,
the [body](https://developer.mozilla.org/en-US/docs/Web/API/Request/body) of a cloned `Request`
will signal backpressure at the rate of the _faster_ consumer of the two bodies,
and unread data is enqueued internally on the slower consumed `body`
without any limit or backpressure.
Beware when you construct a `Request` from a stream and then `clone` it.

`clone()` throws a [TypeError](../web-javascript/Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md) if the request body has already been used. In fact, the main reason `clone()` exists is to allow multiple uses of body objects (when they are one-use only.)

If you intend to modify the request, you may prefer the [Request](Web-API-Request--770242b0f7.md) constructor.

## Syntax

```js-nolint
clone()
```

### Parameters

None.

### Return value

A [Request](Web-API-Request--770242b0f7.md) object, which is an exact copy of the `Request` that `clone()` was called on.

## Examples

In the following snippet, we create a new request using the [Request()](Web-API-Request-Request--407a86aee6.md) constructor (for an image file in the same directory as the script), then clone the request.

```js
const myRequest = new Request("flowers.jpg");
const newRequest = myRequest.clone(); // a copy of the request is now stored in newRequest
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Request/clone)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Request/clone)

## See also

- [Service Worker API](Web-API-Service_Worker_API--dd1581f80f.md)
- [HTTP access control (CORS)](../web-http/Web-HTTP-Guides-CORS--171fb169f5.md)
- [HTTP](../web-http/Web-HTTP--b32a60486b.md)
