---
title: 'MDN — Request: credentials property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Request/credentials
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 7d070fbb310580a8196408f091087596acbbd6aa61de22c9ec49a16c4e3bd4f2
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 184
---

# MDN — Request: credentials property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Transport Layer Security (TLS)](../glossary/Glossary-TLS--e0a20952b0.md) · [Using the Fetch API](Web-API-Fetch_API-Using_Fetch--4d07fe6327.md) · [Request](Web-API-Request--770242b0f7.md) · [Request: Request() constructor](Web-API-Request-Request--407a86aee6.md) · [RequestInit](Web-API-RequestInit--7425107633.md) · [Service Worker API](Web-API-Service_Worker_API--dd1581f80f.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Request/credentials) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/request/credentials/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/request/credentials/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.Request.credentials`

## Reference text

*[worker availability: see upstream page]*

The **`credentials`** read-only property of the [Request](Web-API-Request--770242b0f7.md) interface reflects the value given to the [Request()](Web-API-Request-Request--407a86aee6.md) constructor in the [`credentials`](Web-API-RequestInit--7425107633.md) option. It determines whether or not the browser sends credentials with the request, as well as whether any **`Set-Cookie`** response headers are respected.

Credentials are cookies, [TLS](../glossary/Glossary-TLS--e0a20952b0.md) client certificates, or authentication headers containing a username and password.

See [Including credentials](Web-API-Fetch_API-Using_Fetch--4d07fe6327.md) for more details.

## Value

A string with one of the following values:

- `omit`
  - : Never send credentials in the request or include credentials in the response.
- `same-origin`
  - : Only send and include credentials for same-origin requests.
    This is the default.
- `include`
  - : Always include credentials, even for cross-origin requests.

## Examples

In the following snippet, we create a new request using the [Request()](Web-API-Request-Request--407a86aee6.md) constructor (for an image file in the same directory as the script), then save the request credentials in a variable:

```js
const request = new Request("flowers.jpg");
const credentials = request.credentials; // returns "same-origin" by default
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Request/credentials)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Request/credentials)

## See also

- [ServiceWorker API](Web-API-Service_Worker_API--dd1581f80f.md)
- [HTTP access control (CORS)](../web-http/Web-HTTP-Guides-CORS--171fb169f5.md)
- [HTTP](../web-http/Web-HTTP--b32a60486b.md)
