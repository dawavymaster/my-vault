---
title: 'MDN — Response: formData() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Response/formData
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: df6dd80f64ca8b6307899f01b11bbdb09d4bf81e06aef3101633b93cb2ce6f96
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 209
---

# MDN — Response: formData() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [Using the Fetch API](Web-API-Fetch_API-Using_Fetch--4d07fe6327.md) · [FormData](Web-API-FormData--8065b9d797.md) · [Response](Web-API-Response--3be930f95e.md) · [Service Worker API](Web-API-Service_Worker_API--dd1581f80f.md) · [HTTP: Hypertext Transfer Protocol](../web-http/Web-HTTP--b32a60486b.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Response/formData) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/response/formdata/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/response/formdata/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.Response.formData`

## Reference text

*[worker availability: see upstream page]*

The **`formData()`** method of the [Response](Web-API-Response--3be930f95e.md) interface
takes a [Response](Web-API-Response--3be930f95e.md) stream and reads it to completion. It returns a promise
that resolves with a [FormData](Web-API-FormData--8065b9d797.md) object.

> [!NOTE]
> This is mainly relevant to [service workers](Web-API-Service_Worker_API--dd1581f80f.md). If a user submits
> a form and a service worker intercepts the request, you could for example call
> `formData()` on it to obtain a key-value map, modify some fields, then send
> the form onwards to the server (or use it locally).

## Syntax

```js-nolint
formData()
```

### Parameters

None.

### Return value

A [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that resolves with a [FormData](Web-API-FormData--8065b9d797.md) object.

### Exceptions

- `AbortError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : The request was [aborted](Web-API-Fetch_API-Using_Fetch--4d07fe6327.md).
- [TypeError](../web-javascript/Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md)
  - : Thrown for one of the following reasons:
    - The response body is [disturbed or locked](Web-API-Fetch_API-Using_Fetch--4d07fe6327.md).
    - There was an error decoding the body content (for example, because the [Content-Encoding](../web-http/Web-HTTP-Reference-Headers-Content-Encoding--943fa9c90b.md) header is incorrect).
    - The [MIME](https://developer.mozilla.org/en-US/docs/Glossary/MIME) type of the body cannot be determined from the [Content-Type](../web-http/Web-HTTP-Reference-Headers-Content-Type--a54bfbf41d.md) headers included in the response, or is not `application/x-www-form-urlencoded` or `multipart/form-data`.
    - The body cannot be parsed as a `FormData` object.

## Examples

TBD.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Response/formData)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Response/formData)

## See also

- [ServiceWorker API](Web-API-Service_Worker_API--dd1581f80f.md)
- [HTTP access control (CORS)](../web-http/Web-HTTP-Guides-CORS--171fb169f5.md)
- [HTTP](../web-http/Web-HTTP--b32a60486b.md)
