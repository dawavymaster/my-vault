---
title: 'MDN — Response: type property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Response/type
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 17b329a9c3e77b1a9a5628ad5280c8b56d85973f3a5316a28638c4c1221875da
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 327
---

# MDN — Response: type property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Request: mode property](Web-API-Request-mode--ccf8750b05.md) · [Response](Web-API-Response--3be930f95e.md) · [Response: body property](Web-API-Response-body--a1c3317f9c.md) · [Response: error() static method](Web-API-Response-error_static--87e4c46c33.md) · [Response: status property](Web-API-Response-status--cf1a13f0a0.md) · [Service Worker API](Web-API-Service_Worker_API--dd1581f80f.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Response/type) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/response/type/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/response/type/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.Response.type`

## Reference text

*[worker availability: see upstream page]*

The **`type`** read-only property of the [Response](Web-API-Response--3be930f95e.md) interface contains the type of the response. The type determines whether scripts are able to access the response body and headers.

## Value

A string, which may be any of the following values:

- `basic`
  - : This applies in any of the following cases:
    - The request is same-origin.
    - The requested URL's scheme is [`data:`](../web-uri/Web-URI-Reference-Schemes-data--70936cbe8a.md).
    - The request's [mode](Web-API-Request-mode--ccf8750b05.md) is `navigate` or `websocket`.

    With this type, all response headers are exposed except [Set-Cookie](../web-http/Web-HTTP-Reference-Headers-Set-Cookie--f9fb63b10d.md).

- `cors`
  - : The request was cross-origin and was successfully processed using [CORS](../web-http/Web-HTTP-Guides-CORS--171fb169f5.md). With this type, only [CORS-safelisted response headers](https://developer.mozilla.org/en-US/docs/Glossary/CORS-safelisted%20response%20header) are exposed.
- `error`
  - : A network error occurred. The [status](Web-API-Response-status--cf1a13f0a0.md) property is set to `0`, [body](Web-API-Response-body--a1c3317f9c.md) is `null`, headers are empty and immutable.

    This is the type of response returned by [Response.error()](Web-API-Response-error_static--87e4c46c33.md). A response of this type is not returned by a call to [fetch()](Web-API-Window-fetch--920006feb5.md), because if a network error occurs, the promise is rejected.

- `opaque`
  - : A response to a cross-origin request whose [mode](Web-API-Request-mode--ccf8750b05.md) was set to `no-cors`. The [status](Web-API-Response-status--cf1a13f0a0.md) property is set to `0`, [body](Web-API-Response-body--a1c3317f9c.md) is `null`, headers are empty and immutable.
- `opaqueredirect`
  - : A response to a request whose [redirect](https://developer.mozilla.org/en-US/docs/Web/API/Request/redirect) option was set to `manual`, and which was redirected by the server. The [status](Web-API-Response-status--cf1a13f0a0.md) property is set to `0`, [body](Web-API-Response-body--a1c3317f9c.md) is `null`, headers are empty and immutable.

## Examples

### A basic response

The following same-origin request will return a `basic` response:

```js
const response = await fetch("flowers.jpg");

console.log(response.type); // "basic"
```

### A CORS response

Assuming `https://example.org` is not the requester's origin, and that the server responds with the appropriate CORS headers, this request will return a `cors` response:

```js
const response = await fetch("https://example.org/flowers.jpg");

console.log(response.type); // "cors"
```

### An opaque response

The following request is made with the [`no-cors`](Web-API-Request-mode--ccf8750b05.md) option, so it returns an `opaque` response:

```js
const response = await fetch("https://example.org/flowers.jpg", {
  mode: "no-cors",
});

console.log(response.type); // "opaque"
console.log(response.body); // null
console.log(response.status); // 0
```

### An error response

The following code uses [Response.error()](Web-API-Response-error_static--87e4c46c33.md) to create an `error` response:

```js
const response = Response.error();

console.log(response.type); // "error"
console.log(response.body); // null
console.log(response.status); // 0
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Response/type)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Response/type)

## See also

- [ServiceWorker API](Web-API-Service_Worker_API--dd1581f80f.md)
- [HTTP access control (CORS)](../web-http/Web-HTTP-Guides-CORS--171fb169f5.md)
- [HTTP](../web-http/Web-HTTP--b32a60486b.md)
