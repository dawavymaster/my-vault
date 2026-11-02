---
title: MDN — 100 Continue
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status/100
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 172e53e6f3aaec905420ab3659f95a7b991265991b17c33202c54562af25b1dc
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 189
---

# MDN — 100 Continue

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Expect header](Web-HTTP-Reference-Headers-Expect--41ed4763ba.md) · [PUT request method](Web-HTTP-Reference-Methods-PUT--e2f7affe00.md) · [HTTP response status codes](Web-HTTP-Reference-Status--c471266999.md) · [401 Unauthorized](Web-HTTP-Reference-Status-401--1d4721811e.md) · [403 Forbidden](Web-HTTP-Reference-Status-403--dd923126a6.md) · [417 Expectation Failed](Web-HTTP-Reference-Status-417--0882fc1c37.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status/100) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/reference/status/100/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/reference/status/100/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `http-status-code`
- spec-urls: `https://www.rfc-editor.org/info/rfc9110/#status.100`

## Reference text

The HTTP **`100 Continue`** [informational response](Web-HTTP-Reference-Status--c471266999.md) status code indicates that the initial part of a request has been received and has not yet been rejected by the server.
The client should continue with a request or discard the 100 response if the request is already finished.

When a request has an [Expect: 100-continue](Web-HTTP-Reference-Headers-Expect--41ed4763ba.md) header, the 100 Continue response indicates that the server is ready or capable of receiving the request content.
Waiting for a 100 Continue response can be helpful if a client anticipates that an error is likely, for example, when sending state-changing operations without previously verified authentication credentials.

## Status

```http
100 Continue
```

## Examples

### PUT request with 100 Continue

The following [PUT](Web-HTTP-Reference-Methods-PUT--e2f7affe00.md) request sends information to a server about a file upload.
The client is indicating that it will proceed with the content if it receives a 100 response to avoid sending data over the network that could result in an error like [405](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status/405), [401](Web-HTTP-Reference-Status-401--1d4721811e.md), or [403](Web-HTTP-Reference-Status-403--dd923126a6.md).
At first, the client sends headers only, including an [Expect: 100-continue](Web-HTTP-Reference-Headers-Expect--41ed4763ba.md) header:

```http
PUT /videos HTTP/1.1
Host: uploads.example.com
Content-Type: video/h264
Content-Length: 123456789
Expect: 100-continue
```

The server indicates that the request can proceed:

```http
HTTP/1.1 100 Continue
```

The client completes the request by sending the actual data:

```http
[Video data as content for PUT request]
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status/100)

## See also

- [Expect](Web-HTTP-Reference-Headers-Expect--41ed4763ba.md)
- [417](Web-HTTP-Reference-Status-417--0882fc1c37.md)
