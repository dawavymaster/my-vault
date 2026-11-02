---
title: MDN — Response
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Response
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 21b350d5b48d0c02fe2c3ffff7cfc472a023e0cc2c378bd04bc3bfdb689077aa
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 438
---

# MDN — Response

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Blob](Web-API-Blob--ebae84163e.md) · [FetchEvent: respondWith() method](Web-API-FetchEvent-respondWith--2b40a27dff.md) · [Fetch API](Web-API-Fetch_API--d5bc7c93f8.md) · [FormData](Web-API-FormData--8065b9d797.md) · [Headers](Web-API-Headers--e883701e06.md) · [ReadableStream](Web-API-ReadableStream--7dbce3b88a.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Response) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/response/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/response/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.Response`

## Reference text

*[worker availability: see upstream page]*

The **`Response`** interface of the [Fetch API](Web-API-Fetch_API--d5bc7c93f8.md) represents the response to a request.

You can create a new `Response` object using the [Response()](Web-API-Response-Response--9d25c8b52d.md) constructor, but you are more likely to encounter a `Response` object being returned as the result of another API operation—for example, a service worker [FetchEvent.respondWith](Web-API-FetchEvent-respondWith--2b40a27dff.md), or a simple [fetch()](Web-API-Window-fetch--920006feb5.md).

## Constructor

- [Response()](Web-API-Response-Response--9d25c8b52d.md)
  - : Creates a new `Response` object.

## Instance properties

- [Response.body](Web-API-Response-body--a1c3317f9c.md) *[read-only]*
  - : A [ReadableStream](Web-API-ReadableStream--7dbce3b88a.md) of the body contents.
- [Response.bodyUsed](Web-API-Response-bodyUsed--85282f43d7.md) *[read-only]*
  - : Stores a boolean value that declares whether the body has been used in a response yet.
- [Response.headers](https://developer.mozilla.org/en-US/docs/Web/API/Response/headers) *[read-only]*
  - : The [Headers](Web-API-Headers--e883701e06.md) object associated with the response.
- [Response.ok](https://developer.mozilla.org/en-US/docs/Web/API/Response/ok) *[read-only]*
  - : A boolean indicating whether the response was successful (status in the range `200` – `299`) or not.
- [Response.redirected](Web-API-Response-redirected--0d0c2b6f8d.md) *[read-only]*
  - : Indicates whether or not the response is the result of a redirect (that is, its URL list has more than one entry).
- [Response.status](Web-API-Response-status--cf1a13f0a0.md) *[read-only]*
  - : The status code of the response. (This will be `200` for a success).
- [Response.statusText](Web-API-Response-statusText--6cc74b0a9b.md) *[read-only]*
  - : The status message corresponding to the status code. (e.g., `OK` for `200`).
- [Response.type](Web-API-Response-type--e2e4755add.md) *[read-only]*
  - : The type of the response (e.g., `basic`, `cors`).
- [Response.url](https://developer.mozilla.org/en-US/docs/Web/API/Response/url) *[read-only]*
  - : The URL of the response.

## Static methods

- [Response.error()](Web-API-Response-error_static--87e4c46c33.md)
  - : Returns a new `Response` object associated with a network error.
- [Response.redirect()](https://developer.mozilla.org/en-US/docs/Web/API/Response/redirect_static)
  - : Returns a new response with a different URL.
- [Response.json()](Web-API-Response-json_static--cf658bf803.md)
  - : Returns a new `Response` object for returning the provided JSON encoded data.

## Instance methods

- [Response.arrayBuffer()](Web-API-Response-arrayBuffer--cfafdc0bb5.md)
  - : Returns a promise that resolves with an [ArrayBuffer](../web-javascript/Web-JavaScript-Reference-Global_Objects-ArrayBuffer--ec22024866.md) representation of the response body.
- [Response.blob()](Web-API-Response-blob--ed4032fdfe.md)
  - : Returns a promise that resolves with a [Blob](Web-API-Blob--ebae84163e.md) representation of the response body.
- [Response.bytes()](Web-API-Response-bytes--7882148371.md)
  - : Returns a promise that resolves with a [Uint8Array](../web-javascript/Web-JavaScript-Reference-Global_Objects-Uint8Array--6959d0332a.md) representation of the response body.
- [Response.clone()](Web-API-Response-clone--1656e9dbab.md)
  - : Creates a clone of a `Response` object.
- [Response.formData()](Web-API-Response-formData--a10a591321.md)
  - : Returns a promise that resolves with a [FormData](Web-API-FormData--8065b9d797.md) representation of the response body.
- [Response.json()](Web-API-Response-json--445652681c.md)
  - : Returns a promise that resolves with the result of parsing the response body text as [JSON](../web-javascript/Web-JavaScript-Reference-Global_Objects-JSON--75bab3eb88.md).
- [Response.text()](Web-API-Response-text--5e564b0ec2.md)
  - : Returns a promise that resolves with a text representation of the response body.
- [Response.textStream()](https://developer.mozilla.org/en-US/docs/Web/API/Response/textStream) *[experimental]*
  - : Returns a [ReadableStream](Web-API-ReadableStream--7dbce3b88a.md) that can be used to read the contents of the response body in chunks of UTF-8.

## Examples

### Fetching an image

In our [basic fetch example](https://github.com/mdn/dom-examples/tree/main/fetch/basic-fetch) ([run example live](https://mdn.github.io/dom-examples/fetch/basic-fetch/)) we use a simple `fetch()` call to grab an image and display it in an [img](../web-html/Web-HTML-Reference-Elements-img--54b84efd38.md) element.
The `fetch()` call returns a promise, which resolves to the `Response` object associated with the resource fetch operation.

You'll notice that since we are requesting an image, we need to run [Response.blob](Web-API-Response-blob--ed4032fdfe.md) to give the response its correct MIME type.

```js
const image = document.querySelector(".my-image");
fetch("flowers.jpg")
  .then((response) => {
    if (!response.ok) {
      throw new Error(`HTTP error! status: ${response.status}`);
    }
    return response.blob();
  })
  .then((blob) => {
    const objectURL = URL.createObjectURL(blob);
    image.src = objectURL;
  })
  .catch((error) => {
    console.error("Error fetching the image:", error);
  });
```

You can also use the [Response()](Web-API-Response-Response--9d25c8b52d.md) constructor to create your own custom `Response` object:

```js
const response = new Response();
```

### A PHP Call

Here we call a PHP program file that generates a JSON string, displaying the result as a JSON value.

```js
// Function to fetch JSON using PHP
const getJSON = async () => {
  // Generate the Response object
  const response = await fetch("getJSON.php");
  if (response.ok) {
    // Get JSON value from the response body
    return response.json();
  }
  throw new Error("*** PHP file not found");
};

// Call the function and output value or error message to console
getJSON()
  .then((result) => console.log(result))
  .catch((error) => console.error(error));
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Response)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Response)

## See also

- [ServiceWorker API](Web-API-Service_Worker_API--dd1581f80f.md)
- [HTTP access control (CORS)](../web-http/Web-HTTP-Guides-CORS--171fb169f5.md)
- [HTTP](../web-http/Web-HTTP--b32a60486b.md)
