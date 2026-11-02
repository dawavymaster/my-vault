---
title: 'MDN — Response: blob() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Response/blob
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 8aeda5d6b1f9848e369b41f74225c30b77c73e7e3693ac95887fef50658383a4
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 221
---

# MDN — Response: blob() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Blob](Web-API-Blob--ebae84163e.md) · [Blob: type property](Web-API-Blob-type--050c82230b.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [Using the Fetch API](Web-API-Fetch_API-Using_Fetch--4d07fe6327.md) · [Request: Request() constructor](Web-API-Request-Request--407a86aee6.md) · [Response](Web-API-Response--3be930f95e.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Response/blob) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/response/blob/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/response/blob/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.Response.blob`

## Reference text

*[worker availability: see upstream page]*

The **`blob()`** method of the [Response](Web-API-Response--3be930f95e.md) interface takes
a [Response](Web-API-Response--3be930f95e.md) stream and reads it to completion. It returns a promise that
resolves with a [Blob](Web-API-Blob--ebae84163e.md).

## Syntax

```js-nolint
blob()
```

### Parameters

None.

> [!NOTE]
> If the [Response](Web-API-Response--3be930f95e.md) has a
> [Response.type](Web-API-Response-type--e2e4755add.md) of `"opaque"`, the resulting [Blob](Web-API-Blob--ebae84163e.md)
> will have a [Blob.size](https://developer.mozilla.org/en-US/docs/Web/API/Blob/size) of `0` and a [Blob.type](Web-API-Blob-type--050c82230b.md) of
> empty string `""`, which renders it _useless_ for methods like
> [URL.createObjectURL()](Web-API-URL-createObjectURL_static--a6930fe5f6.md).

### Return value

A promise that resolves with a [Blob](Web-API-Blob--ebae84163e.md) whose data is the body's bytes and the media type is the response's `Content-Type` header's value.

### Exceptions

- `AbortError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : The request was [aborted](Web-API-Fetch_API-Using_Fetch--4d07fe6327.md).
- [TypeError](../web-javascript/Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md)
  - : Thrown for one of the following reasons:
    - The response body is [disturbed or locked](Web-API-Fetch_API-Using_Fetch--4d07fe6327.md).
    - There was an error decoding the body content (for example, because the [Content-Encoding](../web-http/Web-HTTP-Reference-Headers-Content-Encoding--943fa9c90b.md) header is incorrect).

## Examples

In our [fetch request example](https://github.com/mdn/dom-examples/tree/main/fetch/fetch-request) (run [fetch request live](https://mdn.github.io/dom-examples/fetch/fetch-request/)), we
create a new request using the [Request()](Web-API-Request-Request--407a86aee6.md) constructor,
then use it to fetch a JPG. When the fetch is successful, we read a [Blob](Web-API-Blob--ebae84163e.md)
out of the response using `blob()`, put it into an object URL using
[URL.createObjectURL()](Web-API-URL-createObjectURL_static--a6930fe5f6.md), and then set that URL as the source of an
[img](../web-html/Web-HTML-Reference-Elements-img--54b84efd38.md) element to display the image.

```js
const myImage = document.querySelector("img");

const myRequest = new Request("flowers.jpg");

fetch(myRequest)
  .then((response) => response.blob())
  .then((myBlob) => {
    const objectURL = URL.createObjectURL(myBlob);
    myImage.src = objectURL;
  });
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Response/blob)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Response/blob)

## See also

- [ServiceWorker API](Web-API-Service_Worker_API--dd1581f80f.md)
- [HTTP access control (CORS)](../web-http/Web-HTTP-Guides-CORS--171fb169f5.md)
- [HTTP](../web-http/Web-HTTP--b32a60486b.md)
