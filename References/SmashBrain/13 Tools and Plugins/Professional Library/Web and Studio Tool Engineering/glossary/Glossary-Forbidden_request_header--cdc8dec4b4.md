---
title: MDN — Forbidden request header
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Glossary/Forbidden_request_header
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 609e6fc53374ff3d7ce67ef39de169c644aa4ff236345eb3383d8d736475279f
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 238
---

# MDN — Forbidden request header

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [API](Glossary-API--8158c5fcfb.md) · [RequestInit](../web-api/Web-API-RequestInit--7425107633.md) · [Window: fetch() method](../web-api/Web-API-Window-fetch--920006feb5.md) · [HTTP headers](../web-http/Web-HTTP-Reference-Headers--37f11ec82c.md) · [Accept-Encoding header](../web-http/Web-HTTP-Reference-Headers-Accept-Encoding--1afaa705e2.md) · [Connection header](../web-http/Web-HTTP-Reference-Headers-Connection--695b84850e.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Glossary/Forbidden_request_header) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/glossary/forbidden_request_header/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/glossary/forbidden_request_header/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `glossary-definition`

## Reference text

A **forbidden request header** is an [HTTP header](../web-http/Web-HTTP-Reference-Headers--37f11ec82c.md) name-value pair that cannot be set or modified programmatically in a request. For headers forbidden to be modified in responses, see [forbidden response header name](https://developer.mozilla.org/en-US/docs/Glossary/forbidden%20response%20header%20name).

Modifying such headers is forbidden because the user agent retains full control over them.
For example, the [Date](../web-http/Web-HTTP-Reference-Headers-Date--0ffc24cc9e.md) header is a forbidden request header, so this code cannot set the message `Date` field:

```js example-bad
fetch("https://httpbin.org/get", {
  headers: {
    Date: new Date().toUTCString(),
  },
});
```

Names starting with `Sec-` are reserved for creating new headers safe from [APIs](Glossary-API--8158c5fcfb.md) that grant developers control over headers, such as [fetch()](../web-api/Web-API-Window-fetch--920006feb5.md).
Forbidden headers are one of the following:

- `Accept-Charset`
- [Accept-Encoding](../web-http/Web-HTTP-Reference-Headers-Accept-Encoding--1afaa705e2.md)
- [Access-Control-Request-Headers](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Access-Control-Request-Headers)
- [Access-Control-Request-Method](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Access-Control-Request-Method)
- [Connection](../web-http/Web-HTTP-Reference-Headers-Connection--695b84850e.md)
- [Content-Length](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Content-Length)
- [Cookie](../web-http/Web-HTTP-Reference-Headers-Cookie--9a086dc7d9.md)
- [Date](../web-http/Web-HTTP-Reference-Headers-Date--0ffc24cc9e.md)
- [DNT](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/DNT)
- [Expect](../web-http/Web-HTTP-Reference-Headers-Expect--41ed4763ba.md)
- [Host](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Host)
- [Keep-Alive](../web-http/Web-HTTP-Reference-Headers-Keep-Alive--f361189d3a.md)
- [Origin](../web-http/Web-HTTP-Reference-Headers-Origin--4fe477d212.md)
- `Proxy-` headers
- `Sec-` headers
- [Referer](../web-http/Web-HTTP-Reference-Headers-Referer--03accde115.md)
- [Set-Cookie](../web-http/Web-HTTP-Reference-Headers-Set-Cookie--f9fb63b10d.md)
- [TE](../web-http/Web-HTTP-Reference-Headers-TE--84610e6a74.md)
- [Trailer](../web-http/Web-HTTP-Reference-Headers-Trailer--d763087653.md)
- [Transfer-Encoding](../web-http/Web-HTTP-Reference-Headers-Transfer-Encoding--d9e8c7b447.md)
- [Upgrade](../web-http/Web-HTTP-Reference-Headers-Upgrade--d06c91b239.md)
- [Via](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Via)
- `X-HTTP-Method`, but only when it contains a forbidden method name ([CONNECT](../web-http/Web-HTTP-Reference-Methods-CONNECT--980780a3a1.md), [TRACE](../web-http/Web-HTTP-Reference-Methods-TRACE--b02d1d34f0.md), `TRACK`)
- `X-HTTP-Method-Override`, but only when it contains a forbidden method name
- `X-Method-Override`, but only when it contains a forbidden method name

> [!NOTE]
> The [User-Agent](../web-http/Web-HTTP-Reference-Headers-User-Agent--bbcdf139e1.md) header used to be forbidden, but no longer is. However, Chrome still silently drops the header from Fetch requests (see [Chromium bug 571722](https://crbug.com/571722)).

> [!NOTE]
> While the [Referer](../web-http/Web-HTTP-Reference-Headers-Referer--03accde115.md) header is listed as a forbidden header [in the spec](https://fetch.spec.whatwg.org/#forbidden-request-header), the user agent does not retain full control over it and the header can be programmatically modified. For example, when using [`fetch()`](../web-api/Web-API-Window-fetch--920006feb5.md), the [Referer](../web-http/Web-HTTP-Reference-Headers-Referer--03accde115.md) header can be programmatically modified via the [`referrer` option](../web-api/Web-API-RequestInit--7425107633.md).

> [!NOTE]
> Chrome also forbids `Access-Control-Request-Private-Network`

## See also

- Related glossary terms:
  - [Forbidden response header name](https://developer.mozilla.org/en-US/docs/Glossary/Forbidden%20response%20header%20name)
