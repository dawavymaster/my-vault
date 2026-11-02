---
title: MDN — Request
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Request
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 90ae286cd07b32731076615ce18c318ee3f7679a7916d1f1e97c4411bc42eaad
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 618
---

# MDN — Request

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [AbortSignal](Web-API-AbortSignal--c81bb27051.md) · [Blob](Web-API-Blob--ebae84163e.md) · [FetchEvent: request property](Web-API-FetchEvent-request--24970a6d1a.md) · [Fetch API](Web-API-Fetch_API--d5bc7c93f8.md) · [FormData](Web-API-FormData--8065b9d797.md) · [Headers](Web-API-Headers--e883701e06.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Request) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/request/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/request/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.Request`

## Reference text

*[worker availability: see upstream page]*

The **`Request`** interface of the [Fetch API](Web-API-Fetch_API--d5bc7c93f8.md) represents a resource request.

You can create a new `Request` object using the [Request()](Web-API-Request-Request--407a86aee6.md) constructor, but you are more likely to encounter a `Request` object being returned as the result of another API operation, such as a service worker [FetchEvent.request](Web-API-FetchEvent-request--24970a6d1a.md).

## Constructor

- [Request()](Web-API-Request-Request--407a86aee6.md)
  - : Creates a new `Request` object.

## Instance properties

- [Request.body](https://developer.mozilla.org/en-US/docs/Web/API/Request/body) *[read-only]*
  - : A [ReadableStream](Web-API-ReadableStream--7dbce3b88a.md) of the body contents.
- [Request.bodyUsed](https://developer.mozilla.org/en-US/docs/Web/API/Request/bodyUsed) *[read-only]*
  - : Stores `true` or `false` to indicate whether or not the body has been used in a request yet.
- [Request.cache](Web-API-Request-cache--c583562ccb.md) *[read-only]*
  - : Contains the cache mode of the request (e.g., `default`, `reload`, `no-cache`).
- [Request.credentials](Web-API-Request-credentials--6a56f4f003.md) *[read-only]*
  - : Contains a value controlling whether credentials should be included with the request (e.g., `omit`, `same-origin`, `include`). The default is `same-origin`.
- [Request.destination](Web-API-Request-destination--0e9848a408.md) *[read-only]*
  - : A string describing the type of content being requested.
- [Request.duplex](https://developer.mozilla.org/en-US/docs/Web/API/Request/duplex) *[read-only]* *[experimental]*
  - : The duplex mode of the request, which determines whether the browser must send the entire request before processing the response.
- [Request.headers](https://developer.mozilla.org/en-US/docs/Web/API/Request/headers) *[read-only]*
  - : Contains the associated [Headers](Web-API-Headers--e883701e06.md) object of the request.
- [Request.integrity](Web-API-Request-integrity--d38321a253.md) *[read-only]*
  - : Contains the [subresource integrity](../web-security/Web-Security-Defenses-Subresource_Integrity--d5d73e0bd9.md) value of the request (e.g., `sha256-BpfBw7ivV8q2jLiT13fxDYAe2tJllusRSZ273h2nFSE=`).
- [Request.isHistoryNavigation](https://developer.mozilla.org/en-US/docs/Web/API/Request/isHistoryNavigation) *[read-only]*
  - : A boolean indicating whether the request is a history navigation.
- [Request.isReloadNavigation](Web-API-Request-isReloadNavigation--a3bda62e04.md) *[read-only]* *[experimental]*
  - : A boolean indicating whether the request is a user-triggered reload.
- [Request.keepalive](Web-API-Request-keepalive--1c9ab9127b.md) *[read-only]*
  - : Contains the request's `keepalive` setting (`true` or `false`), which indicates whether the browser will keep the associated request alive if the page that initiated it is unloaded before the request is complete.
- [Request.method](https://developer.mozilla.org/en-US/docs/Web/API/Request/method) *[read-only]*
  - : Contains the request's method (`GET`, `POST`, etc.)
- [Request.mode](Web-API-Request-mode--ccf8750b05.md) *[read-only]*
  - : Contains the mode of the request (e.g., `cors`, `no-cors`, `same-origin`, `navigate`.)
- [Request.redirect](https://developer.mozilla.org/en-US/docs/Web/API/Request/redirect) *[read-only]*
  - : Contains the mode for how redirects are handled. It may be one of `follow`, `error`, or `manual`.
- [Request.referrer](https://developer.mozilla.org/en-US/docs/Web/API/Request/referrer) *[read-only]*
  - : Contains the referrer of the request (e.g., `client`).
- [Request.referrerPolicy](https://developer.mozilla.org/en-US/docs/Web/API/Request/referrerPolicy) *[read-only]*
  - : Contains the referrer policy of the request (e.g., `no-referrer`).
- [Request.signal](https://developer.mozilla.org/en-US/docs/Web/API/Request/signal) *[read-only]*
  - : Returns the [AbortSignal](Web-API-AbortSignal--c81bb27051.md) associated with the request.
- [Request.targetAddressSpace](Web-API-Request-targetAddressSpace--2a7b1643f3.md) *[read-only]* *[experimental]*
  - : Returns the request's target address space, which indicates whether it is a loopback, local, or public request.
- [Request.url](https://developer.mozilla.org/en-US/docs/Web/API/Request/url) *[read-only]*
  - : Contains the URL of the request.

## Instance methods

- [Request.arrayBuffer()](https://developer.mozilla.org/en-US/docs/Web/API/Request/arrayBuffer)
  - : Returns a promise that resolves with an [ArrayBuffer](../web-javascript/Web-JavaScript-Reference-Global_Objects-ArrayBuffer--ec22024866.md) representation of the request body.
- [Request.blob()](https://developer.mozilla.org/en-US/docs/Web/API/Request/blob)
  - : Returns a promise that resolves with a [Blob](Web-API-Blob--ebae84163e.md) representation of the request body.
- [Request.bytes()](https://developer.mozilla.org/en-US/docs/Web/API/Request/bytes)
  - : Returns a promise that resolves with a [Uint8Array](../web-javascript/Web-JavaScript-Reference-Global_Objects-Uint8Array--6959d0332a.md) representation of the request body.
- [Request.clone()](Web-API-Request-clone--f4fae317e9.md)
  - : Creates a copy of the current `Request` object.
- [Request.formData()](https://developer.mozilla.org/en-US/docs/Web/API/Request/formData)
  - : Returns a promise that resolves with a [FormData](Web-API-FormData--8065b9d797.md) representation of the request body.
- [Request.json()](https://developer.mozilla.org/en-US/docs/Web/API/Request/json)
  - : Returns a promise that resolves with the result of parsing the request body as [JSON](../web-javascript/Web-JavaScript-Reference-Global_Objects-JSON--75bab3eb88.md).
- [Request.text()](https://developer.mozilla.org/en-US/docs/Web/API/Request/text)
  - : Returns a promise that resolves with a text representation of the request body.
- [Request.textStream()](https://developer.mozilla.org/en-US/docs/Web/API/Request/textStream) *[experimental]*
  - : Returns a [ReadableStream](Web-API-ReadableStream--7dbce3b88a.md) that can be used to read the contents of the request body in chunks of UTF-8.

> [!NOTE]
> The request body functions can be run only once; subsequent calls will reject with TypeError showing that the body stream has already used.

## Examples

In the following snippet, we create a new request using the `Request()` constructor (for an image file in the same directory as the script), then return some property values of the request:

```js
const request = new Request("https://www.mozilla.org/favicon.ico");

const url = request.url;
const method = request.method;
const credentials = request.credentials;
```

You could then fetch this request by passing the `Request` object in as a parameter to a [fetch()](Web-API-Window-fetch--920006feb5.md) call, for example:

```js
fetch(request)
  .then((response) => response.blob())
  .then((blob) => {
    image.src = URL.createObjectURL(blob);
  });
```

In the following snippet, we create a new request using the `Request()` constructor with some initial data and body content for an API request which needs a body payload:

```js
const request = new Request("https://example.com", {
  method: "POST",
  body: '{"foo": "bar"}',
});

const url = request.url;
const method = request.method;
const credentials = request.credentials;
const bodyUsed = request.bodyUsed;
```

> [!NOTE]
> The body can only be a [Blob](Web-API-Blob--ebae84163e.md), an [ArrayBuffer](../web-javascript/Web-JavaScript-Reference-Global_Objects-ArrayBuffer--ec22024866.md), a [TypedArray](../web-javascript/Web-JavaScript-Reference-Global_Objects-TypedArray--9a96f6df75.md), a [DataView](../web-javascript/Web-JavaScript-Reference-Global_Objects-DataView--bbd870b5aa.md), a [FormData](Web-API-FormData--8065b9d797.md), a [URLSearchParams](Web-API-URLSearchParams--796a7aa970.md), a [ReadableStream](Web-API-ReadableStream--7dbce3b88a.md), or a [String](../web-javascript/Web-JavaScript-Reference-Global_Objects-String--f51671f85b.md) object, as well as a string literal, so for adding a JSON object to the payload you need to stringify that object.

You could then fetch this API request by passing the `Request` object in as a parameter to a [fetch()](Web-API-Window-fetch--920006feb5.md) call, for example and get the response:

```js
fetch(request)
  .then((response) => {
    if (response.status !== 200) {
      throw new Error("Something went wrong on API server!");
    }
    return response.json();
  })
  .then((response) => {
    console.debug(response);
    // …
  })
  .catch((error) => {
    console.error(error);
  });
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Request)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Request)

## See also

- [ServiceWorker API](Web-API-Service_Worker_API--dd1581f80f.md)
- [HTTP access control (CORS)](../web-http/Web-HTTP-Guides-CORS--171fb169f5.md)
- [HTTP](../web-http/Web-HTTP--b32a60486b.md)
