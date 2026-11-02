---
title: MDN — 421 Misdirected Request
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status/421
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 861fbb9df6ba644ed2b438a6b109586b94d44d92adca5e1576546e8fba814c03
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 171
---

# MDN — 421 Misdirected Request

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [HTTP response status codes](Web-HTTP-Reference-Status--c471266999.md) · [Transport Layer Security (TLS)](../web-security/Web-Security-Defenses-Transport_Layer_Security--8546cf37eb.md) · [Transport Layer Security (TLS) configuration](../web-security/Web-Security-Practical_implementation_guides-TLS--1fe2af6893.md) · [URI authority](../web-uri/Web-URI-Reference-Authority--8688bdb4c1.md) · [URI schemes](../web-uri/Web-URI-Reference-Schemes--0465d15070.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status/421) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/reference/status/421/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/reference/status/421/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `http-status-code`
- spec-urls: `https://www.rfc-editor.org/info/rfc9110/#name-421-misdirected-request`

## Reference text

The HTTP **`421 Misdirected Request`** [client error response](Web-HTTP-Reference-Status--c471266999.md) status code indicates that the request was directed to a server that is not able to produce a response.
This can be sent by a server that is not configured to produce responses for the combination of [scheme](../web-uri/Web-URI-Reference-Schemes--0465d15070.md) and [authority](../web-uri/Web-URI-Reference-Authority--8688bdb4c1.md) that are included in the request URI.

Clients may retry the request over a different connection.

## Status

```http
421 Misdirected Request
```

## Examples

### Apache SNI error

Given the following request:

```http
GET / HTTP/1.1
Host: abc.example.com
```

In cases such as a wildcard certificate (`*.example.com`) where a connection is reused for multiple domains (`abc.example.com`, `def.example.com`), the server may respond with a 421:

```http
HTTP/1.1 421 Misdirected Request
Date: Wed, 26 Jun 2024 12:00:00 GMT
Server: Apache/2.4.1 (Unix)
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status/421)

## See also

- [HTTP response status codes](Web-HTTP-Reference-Status--c471266999.md)
- [Multiple hosts and misdirected requests](https://httpd.apache.org/docs/2.4/mod/mod_http2.html#misdirected) Apache Server documentation
- [TLS](../web-security/Web-Security-Defenses-Transport_Layer_Security--8546cf37eb.md)
- [Server Name Indication (SNI)](https://en.wikipedia.org/wiki/Server_Name_Indication)
- [Transport Layer Security (TLS) configuration](../web-security/Web-Security-Practical_implementation_guides-TLS--1fe2af6893.md)
