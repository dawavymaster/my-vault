---
title: 'MDN — Response: status property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Response/status
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: b78b34990770721c78b4f81c7e3b1100bb0806e724eef97603ad72020911accd
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 170
---

# MDN — Response: status property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Request](Web-API-Request--770242b0f7.md) · [Request: Request() constructor](Web-API-Request-Request--407a86aee6.md) · [Response](Web-API-Response--3be930f95e.md) · [Response: blob() method](Web-API-Response-blob--ed4032fdfe.md) · [Response: type property](Web-API-Response-type--e2e4755add.md) · [Service Worker API](Web-API-Service_Worker_API--dd1581f80f.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Response/status) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/response/status/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/response/status/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.Response.status`

## Reference text

*[worker availability: see upstream page]*

The **`status`** read-only property of the [Response](Web-API-Response--3be930f95e.md) interface contains the [HTTP status code](../web-http/Web-HTTP-Reference-Status--c471266999.md) of the response.

For example, `200` for success or `404` if the resource could not be found.

## Value

An unsigned short number.
This is one of the [HTTP response status codes](../web-http/Web-HTTP-Reference-Status--c471266999.md).

A value of `0` is returned for a response whose [type](Web-API-Response-type--e2e4755add.md) is `opaque`, `opaqueredirect`, or `error`.

## Examples

In our [Fetch Response example](https://github.com/mdn/dom-examples/tree/main/fetch/fetch-response) (see [Fetch Response live](https://mdn.github.io/dom-examples/fetch/fetch-response/))
we create a new [Request](Web-API-Request--770242b0f7.md) object using the [Request()](Web-API-Request-Request--407a86aee6.md) constructor, passing it a JPG path.
We then fetch this request using [fetch()](Web-API-Window-fetch--920006feb5.md), extract a blob from the response using [Response.blob](Web-API-Response-blob--ed4032fdfe.md), create an object URL out of it using [URL.createObjectURL()](Web-API-URL-createObjectURL_static--a6930fe5f6.md), and display this in an [img](../web-html/Web-HTML-Reference-Elements-img--54b84efd38.md).

Note that at the top of the `fetch()` block we log the response `status` value to the console.

```js
const myImage = document.querySelector("img");

const myRequest = new Request("flowers.jpg");

fetch(myRequest)
  .then((response) => {
    console.log("response.status =", response.status); // response.status = 200
    return response.blob();
  })
  .then((myBlob) => {
    const objectURL = URL.createObjectURL(myBlob);
    myImage.src = objectURL;
  });
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Response/status)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Response/status)

## See also

- [ServiceWorker API](Web-API-Service_Worker_API--dd1581f80f.md)
- [HTTP access control (CORS)](../web-http/Web-HTTP-Guides-CORS--171fb169f5.md)
- [HTTP](../web-http/Web-HTTP--b32a60486b.md)
