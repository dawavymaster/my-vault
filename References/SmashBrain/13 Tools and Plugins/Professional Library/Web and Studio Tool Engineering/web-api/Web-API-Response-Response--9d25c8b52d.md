---
title: 'MDN — Response: Response() constructor'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Response/Response
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 98c3b2588a6133d71e571bec3ef71e924c2b174f9b6f598338524655a7a20a37
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 194
---

# MDN — Response: Response() constructor

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Blob](Web-API-Blob--ebae84163e.md) · [FormData](Web-API-FormData--8065b9d797.md) · [Headers](Web-API-Headers--e883701e06.md) · [ReadableStream](Web-API-ReadableStream--7dbce3b88a.md) · [Response](Web-API-Response--3be930f95e.md) · [Service Worker API](Web-API-Service_Worker_API--dd1581f80f.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Response/Response) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/response/response/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/response/response/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-constructor`
- browser-compat: `api.Response.Response`

## Reference text

*[worker availability: see upstream page]*

The **`Response()`** constructor creates a new [Response](Web-API-Response--3be930f95e.md) object.

## Syntax

```js-nolint
new Response()
new Response(body)
new Response(body, options)
```

### Parameters

- `body` *[optional]*
  - : An object defining a body for the response. This can be `null` (which is
    the default value), or one of:
    - [Blob](Web-API-Blob--ebae84163e.md)
    - [ArrayBuffer](../web-javascript/Web-JavaScript-Reference-Global_Objects-ArrayBuffer--ec22024866.md)
    - [TypedArray](../web-javascript/Web-JavaScript-Reference-Global_Objects-TypedArray--9a96f6df75.md)
    - [DataView](../web-javascript/Web-JavaScript-Reference-Global_Objects-DataView--bbd870b5aa.md)
    - [FormData](Web-API-FormData--8065b9d797.md)
    - [ReadableStream](Web-API-ReadableStream--7dbce3b88a.md)
    - [URLSearchParams](Web-API-URLSearchParams--796a7aa970.md)
    - [String](../web-javascript/Web-JavaScript-Reference-Global_Objects-String--f51671f85b.md)
    - string literal

- `options` *[optional]*
  - : An options object containing any custom settings that you want to apply to the response, or an empty object (which is the default value). The possible options are:
    - `status`
      - : The status code for the response.
        The default value is `200`.
    - `statusText`
      - : The status message associated with the status code, such as `"OK"`.
        The default value is `""`.
    - `headers`
      - : Any headers you want to add to your response, contained within a [Headers](Web-API-Headers--e883701e06.md) object or object literal of [String](../web-javascript/Web-JavaScript-Reference-Global_Objects-String--f51671f85b.md) key/value pairs (see [HTTP headers](../web-http/Web-HTTP-Reference-Headers--37f11ec82c.md) for a reference).
        By default this is empty.

## Examples

In our [Fetch Response example](https://github.com/mdn/dom-examples/tree/main/fetch/fetch-response) (see [Fetch Response live](https://mdn.github.io/dom-examples/fetch/fetch-response/))
we create a new `Response` object using the constructor, passing it a new [Blob](Web-API-Blob--ebae84163e.md) as a body, and an init object containing a custom `status` and `statusText`:

```js
const myBlob = new Blob();
const myOptions = { status: 200, statusText: "SuperSmashingGreat!" };
const myResponse = new Response(myBlob, myOptions);
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Response/Response)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Response/Response)

## See also

- [ServiceWorker API](Web-API-Service_Worker_API--dd1581f80f.md)
- [HTTP access control (CORS)](../web-http/Web-HTTP-Guides-CORS--171fb169f5.md)
- [HTTP](../web-http/Web-HTTP--b32a60486b.md)
