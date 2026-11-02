---
title: MDN — Access-Control-Allow-Headers header
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Access-Control-Allow-Headers
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 051c6888435669992285af797a93faf31370e710b175f6f8e836c339badedf8e
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 384
---

# MDN — Access-Control-Allow-Headers header

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CORS-safelisted request header](../glossary/Glossary-CORS-safelisted_request_header--7469dd381f.md) · [Using HTTP cookies](Web-HTTP-Guides-Cookies--2b8b00f01b.md) · [Access-Control-Allow-Origin header](Web-HTTP-Reference-Headers-Access-Control-Allow-Origin--35bf33a11b.md) · [Access-Control-Expose-Headers header](Web-HTTP-Reference-Headers-Access-Control-Expose-Headers--a0a75a1127.md) · [Authorization header](Web-HTTP-Reference-Headers-Authorization--9c85a2a5e5.md) · [Content-Type header](Web-HTTP-Reference-Headers-Content-Type--a54bfbf41d.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Access-Control-Allow-Headers) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/reference/headers/access-control-allow-headers/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/reference/headers/access-control-allow-headers/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `http-header`
- browser-compat: `http.headers.Access-Control-Allow-Headers`

## Reference text

The HTTP **`Access-Control-Allow-Headers`** [response header](https://developer.mozilla.org/en-US/docs/Glossary/response%20header) is used in response to a [preflight request](https://developer.mozilla.org/en-US/docs/Glossary/preflight%20request) to indicate the HTTP headers that can be used during the actual request.
This header is required if the preflight request contains [Access-Control-Request-Headers](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Access-Control-Request-Headers).

> [!NOTE]
> The [CORS-safelisted request headers](../glossary/Glossary-CORS-safelisted_request_header--7469dd381f.md) are always allowed and usually aren't listed in `Access-Control-Allow-Headers` unless there is a need to circumvent the [additional safelist restrictions](../glossary/Glossary-CORS-safelisted_request_header--7469dd381f.md).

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
Access-Control-Allow-Headers: <header-name>
Access-Control-Allow-Headers: <header-name>, <header-name>
Access-Control-Allow-Headers: *
```

## Directives

- `<header-name>`
  - : The name of a supported request header. The header may list any number of headers, separated by commas.
- `*` (wildcard)
  - : Any header.
    The value `*` only counts as a special wildcard value for requests without credentials (requests without [HTTP cookies](Web-HTTP-Guides-Cookies--2b8b00f01b.md) or HTTP authentication information).
    In requests with credentials, it is treated as the literal header name `*` without special semantics.
    The [Authorization](Web-HTTP-Reference-Headers-Authorization--9c85a2a5e5.md) header doesn't accept wildcard and always needs to be listed explicitly.

## Examples

### Implementing a custom header

Below is an example of an `Access-Control-Allow-Headers` header.
It indicates that a custom header named `X-Custom-Header` is supported by CORS requests to the server, in addition to the [CORS-safelisted request headers](../glossary/Glossary-CORS-safelisted_request_header--7469dd381f.md).

```http
Access-Control-Allow-Headers: X-Custom-Header
```

### Supporting multiple headers

This example shows `Access-Control-Allow-Headers` when it specifies support for multiple headers.

```http
Access-Control-Allow-Headers: X-Custom-Header, Upgrade-Insecure-Requests
```

### Bypassing additional restrictions on CORS-safelisted headers

Although [CORS-safelisted request headers](../glossary/Glossary-CORS-safelisted_request_header--7469dd381f.md) are always allowed and don't usually need to be listed in `Access-Control-Allow-Headers`, listing them anyway will circumvent the [additional restrictions](../glossary/Glossary-CORS-safelisted_request_header--7469dd381f.md) that apply.

```http
Access-Control-Allow-Headers: Accept
```

### Handling preflight requests

Let's look at an example of a [preflight request](https://developer.mozilla.org/en-US/docs/Glossary/preflight%20request) involving `Access-Control-Allow-Headers`.

#### Request

First, the preflight request is an [OPTIONS](Web-HTTP-Reference-Methods-OPTIONS--48ada60a56.md) request that includes some combination of the three preflight request headers: [Access-Control-Request-Method](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Access-Control-Request-Method), [Access-Control-Request-Headers](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Access-Control-Request-Headers), and [Origin](Web-HTTP-Reference-Headers-Origin--4fe477d212.md).

The preflight request below tells the server that we want to send a CORS `GET` request with the headers listed in [Access-Control-Request-Headers](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Access-Control-Request-Headers) ([Content-Type](Web-HTTP-Reference-Headers-Content-Type--a54bfbf41d.md) and `X-Requested-With`).

```http
OPTIONS /resource/foo
Access-Control-Request-Method: GET
Access-Control-Request-Headers: content-type,x-requested-with
Origin: https://www.example.com
```

#### Response

If the CORS request indicated by the preflight request is authorized, the server will respond to the preflight request with a message that indicates the allowed origin, methods, and headers. Below, we see that `Access-Control-Allow-Headers` includes the headers that were requested.

```http
HTTP/1.1 200 OK
Content-Length: 0
Connection: keep-alive
Access-Control-Allow-Origin: https://www.example.com
Access-Control-Allow-Methods: POST, GET, OPTIONS, DELETE
Access-Control-Allow-Headers: Content-Type, x-requested-with
Access-Control-Max-Age: 86400
```

If the requested method isn't supported, the server will respond with an error.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Access-Control-Allow-Headers)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Access-Control-Allow-Headers)

## See also

- [Access-Control-Allow-Origin](Web-HTTP-Reference-Headers-Access-Control-Allow-Origin--35bf33a11b.md)
- [Access-Control-Expose-Headers](Web-HTTP-Reference-Headers-Access-Control-Expose-Headers--a0a75a1127.md)
- [Access-Control-Allow-Methods](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Access-Control-Allow-Methods)
- [Access-Control-Request-Headers](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Access-Control-Request-Headers)
