---
title: 'MDN — Response: statusText property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Response/statusText
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 51ffd3b5cac3391f6ec5685895bfad4905db41f255f3345f51d81dd2e4b05b83
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 180
---

# MDN — Response: statusText property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Request](Web-API-Request--770242b0f7.md) · [Request: Request() constructor](Web-API-Request-Request--407a86aee6.md) · [Response](Web-API-Response--3be930f95e.md) · [Response: blob() method](Web-API-Response-blob--ed4032fdfe.md) · [Response: status property](Web-API-Response-status--cf1a13f0a0.md) · [Service Worker API](Web-API-Service_Worker_API--dd1581f80f.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Response/statusText) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/response/statustext/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/response/statustext/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.Response.statusText`

## Reference text

*[worker availability: see upstream page]*

The **`statusText`** read-only property of the [Response](Web-API-Response--3be930f95e.md) interface contains the status message corresponding to the HTTP status code in [Response.status](Web-API-Response-status--cf1a13f0a0.md).

For example, this would be `OK` for a status code `200`, `Continue` for `100`, `Not Found` for `404`.

## Value

A [String](../web-javascript/Web-JavaScript-Reference-Global_Objects-String--f51671f85b.md) containing the HTTP status message associated with the response.
The default value is "".

See [HTTP response status codes](../web-http/Web-HTTP-Reference-Status--c471266999.md) for a list of codes and their associated status messages.
Note that HTTP/2 [does not support](https://fetch.spec.whatwg.org/#concept-response-status-message) status messages.

## Examples

In our [Fetch Response example](https://github.com/mdn/dom-examples/tree/main/fetch/fetch-response) (see [Fetch Response live](https://mdn.github.io/dom-examples/fetch/fetch-response/)) we create a new [Request](Web-API-Request--770242b0f7.md) object using the [Request()](Web-API-Request-Request--407a86aee6.md) constructor, passing it a JPG path.
We then fetch this request using [fetch()](Web-API-Window-fetch--920006feb5.md), extract a blob from the response using [Response.blob](Web-API-Response-blob--ed4032fdfe.md), create an object URL out of it using [URL.createObjectURL()](Web-API-URL-createObjectURL_static--a6930fe5f6.md), and display this in an [img](../web-html/Web-HTML-Reference-Elements-img--54b84efd38.md).

Note that at the top of the `fetch()` block we log the response `statusText` value to the console.

```js
const myImage = document.querySelector("img");

const myRequest = new Request("flowers.jpg");

fetch(myRequest)
  .then((response) => {
    console.log("response.statusText =", response.statusText); // response.statusText = "OK"
    return response.blob();
  })
  .then((myBlob) => {
    const objectURL = URL.createObjectURL(myBlob);
    myImage.src = objectURL;
  });
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Response/statusText)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Response/statusText)

## See also

- [ServiceWorker API](Web-API-Service_Worker_API--dd1581f80f.md)
- [HTTP access control (CORS)](../web-http/Web-HTTP-Guides-CORS--171fb169f5.md)
- [HTTP](../web-http/Web-HTTP--b32a60486b.md)
