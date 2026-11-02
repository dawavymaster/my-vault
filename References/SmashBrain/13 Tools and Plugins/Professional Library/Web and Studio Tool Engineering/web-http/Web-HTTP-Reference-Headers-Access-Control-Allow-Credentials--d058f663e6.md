---
title: MDN — Access-Control-Allow-Credentials header
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Access-Control-Allow-Credentials
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 6c0a0e7f8768f46ca7840f9c8b6a6ac8451f782fbc24ab3c1ce8c6543ad7ec51
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 252
---

# MDN — Access-Control-Allow-Credentials header

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Cross-site request forgery (CSRF)](../glossary/Glossary-CSRF--b408b798ab.md) · [Preflight request](../glossary/Glossary-Preflight_request--5afe41706c.md) · [Transport Layer Security (TLS)](../glossary/Glossary-TLS--e0a20952b0.md) · [EventSource](../web-api/Web-API-EventSource--fdbc31ce4f.md) · [Request: Request() constructor](../web-api/Web-API-Request-Request--407a86aee6.md) · [RequestInit](../web-api/Web-API-RequestInit--7425107633.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Access-Control-Allow-Credentials) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/reference/headers/access-control-allow-credentials/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/reference/headers/access-control-allow-credentials/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `http-header`
- browser-compat: `http.headers.Access-Control-Allow-Credentials`

## Reference text

The HTTP **`Access-Control-Allow-Credentials`** [response header](https://developer.mozilla.org/en-US/docs/Glossary/response%20header) tells browsers whether the server allows credentials to be included in cross-origin HTTP requests.

Credentials include cookies, [Transport Layer Security (TLS)](../glossary/Glossary-TLS--e0a20952b0.md) client certificates, or authentication headers containing a username and password.
By default, these credentials are not sent in cross-origin requests, and doing so can make a site vulnerable to [Cross-Site Request Forgery (CSRF)](../glossary/Glossary-CSRF--b408b798ab.md) attacks.

A client can ask for credentials to be included in cross-site requests in several ways:

- Using [fetch()](../web-api/Web-API-Window-fetch--920006feb5.md), by setting the [`credentials`](../web-api/Web-API-RequestInit--7425107633.md) option to `"include"`.
- Using [XMLHttpRequest](../web-api/Web-API-XMLHttpRequest--5aa22a9d3f.md), by setting the [XMLHttpRequest.withCredentials](../web-api/Web-API-XMLHttpRequest-withCredentials--7f29627b19.md) property to `true`.
- Using [EventSource()](../web-api/Web-API-EventSource--fdbc31ce4f.md), by setting the [EventSource.withCredentials](https://developer.mozilla.org/en-US/docs/Web/API/EventSource/withCredentials) property to `true`.

When credentials are included:

- For [preflighted](../glossary/Glossary-Preflight_request--5afe41706c.md) requests: The preflight request does not include credentials.
  If the server's response to the preflight request sets the `Access-Control-Allow-Credentials` header to `true`, then the real request will include credentials; otherwise, the browser reports a network error.
- For non-preflighted requests: The request will include credentials, and if the server's response does not set the `Access-Control-Allow-Credentials` header to `true`, the browser reports a network error.

<table class="properties">
  <tbody>
    <tr>
      <th scope="row">Header type</th>
      <td>[Response header](https://developer.mozilla.org/en-US/docs/Glossary/Response%20header)</td>
    </tr>
  </tbody>
</table>

## Syntax

```http
Access-Control-Allow-Credentials: true
```

## Directives

- `true`
  - : The server allows credentials to be included in cross-origin HTTP requests.
    This is the only valid value for this header and is case-sensitive.
    If you don't need credentials, omit this header entirely rather than setting its value to `false`.

## Examples

Allow credentials:

```http
Access-Control-Allow-Credentials: true
```

Using [fetch()](../web-api/Web-API-Window-fetch--920006feb5.md) with credentials:

```js
fetch(url, {
  credentials: "include",
});
```

Using [XMLHttpRequest](../web-api/Web-API-XMLHttpRequest--5aa22a9d3f.md) with credentials:

```js
const xhr = new XMLHttpRequest();
xhr.open("GET", "http://example.com/", true);
xhr.withCredentials = true;
xhr.send(null);
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Access-Control-Allow-Credentials)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Access-Control-Allow-Credentials)

## See also

- [XMLHttpRequest.withCredentials](../web-api/Web-API-XMLHttpRequest-withCredentials--7f29627b19.md)
- [Request()](../web-api/Web-API-Request-Request--407a86aee6.md)
