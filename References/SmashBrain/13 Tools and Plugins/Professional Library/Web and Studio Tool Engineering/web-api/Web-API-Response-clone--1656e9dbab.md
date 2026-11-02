---
title: 'MDN — Response: clone() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Response/clone
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 7a0c7e388d81cdb6599107820c66a88ffaa91328a982d2624c9718839abcb62e
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 290
---

# MDN — Response: clone() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [ReadableStream: tee() method](Web-API-ReadableStream-tee--3da9cf3306.md) · [Request](Web-API-Request--770242b0f7.md) · [Request: Request() constructor](Web-API-Request-Request--407a86aee6.md) · [Response](Web-API-Response--3be930f95e.md) · [Response: blob() method](Web-API-Response-blob--ed4032fdfe.md) · [Response: body property](Web-API-Response-body--a1c3317f9c.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Response/clone) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/response/clone/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/response/clone/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.Response.clone`

## Reference text

*[worker availability: see upstream page]*

The **`clone()`** method of the [Response](Web-API-Response--3be930f95e.md) interface creates a clone of a response object, identical in every way, but stored in a different variable.

Like the underlying [ReadableStream.tee](Web-API-ReadableStream-tee--3da9cf3306.md) api,
the [body](Web-API-Response-body--a1c3317f9c.md) of a cloned `Response`
will signal backpressure at the rate of the _faster_ consumer of the two bodies,
and unread data is enqueued internally on the slower consumed `body`
without any limit or backpressure.
Backpressure refers to the mechanism by which the streaming consumer of data
(in this case, the code that reads the body)
slows down the producer of data (such as the TCP server)
so as not to load large amounts of data in memory
that is waiting to be used by the application.
If only one cloned branch is consumed, then the entire body will be buffered in memory.
Therefore, `clone()` is one way to read a response twice in sequence,
but you should not use it to read very large bodies
in parallel at different speeds.

`clone()` throws a [TypeError](../web-javascript/Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md) if the response body has already been used.
In fact, the main reason `clone()` exists is to allow multiple uses of body objects (when they are one-use only.)

## Syntax

```js-nolint
clone()
```

### Parameters

None.

### Return value

A [Response](Web-API-Response--3be930f95e.md) object.

## Examples

In our [Fetch Response clone example](https://github.com/mdn/dom-examples/blob/main/fetch/fetch-response-clone/index.html) (see [Fetch Response clone live](https://mdn.github.io/dom-examples/fetch/fetch-response-clone/)) we create a new [Request](Web-API-Request--770242b0f7.md) object using the [Request()](Web-API-Request-Request--407a86aee6.md) constructor, passing it a JPG path.
We then fetch this request using [fetch()](Web-API-Window-fetch--920006feb5.md).
When the fetch resolves successfully, we clone it, extract a blob from both responses using two [Response.blob](Web-API-Response-blob--ed4032fdfe.md) calls, create object URLs out of the blobs using
[URL.createObjectURL()](Web-API-URL-createObjectURL_static--a6930fe5f6.md), and display them in two separate [img](../web-html/Web-HTML-Reference-Elements-img--54b84efd38.md) elements.

```js
const image1 = document.querySelector(".img1");
const image2 = document.querySelector(".img2");

const myRequest = new Request("flowers.jpg");

fetch(myRequest).then((response) => {
  const response2 = response.clone();

  response.blob().then((myBlob) => {
    const objectURL = URL.createObjectURL(myBlob);
    image1.src = objectURL;
  });

  response2.blob().then((myBlob) => {
    const objectURL = URL.createObjectURL(myBlob);
    image2.src = objectURL;
  });
});
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Response/clone)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Response/clone)

## See also

- [ServiceWorker API](Web-API-Service_Worker_API--dd1581f80f.md)
- [HTTP access control (CORS)](../web-http/Web-HTTP-Guides-CORS--171fb169f5.md)
- [HTTP](../web-http/Web-HTTP--b32a60486b.md)
