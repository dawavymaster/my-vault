---
title: MDN — 503 Service Unavailable
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status/503
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: f4c7b43c90601659af9293bfc5e75626a7e7fe9d72de0e1df96846d219c32ecf
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 275
---

# MDN — 503 Service Unavailable

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Retry-After header](Web-HTTP-Reference-Headers-Retry-After--7f9245879b.md) · [HTTP response status codes](Web-HTTP-Reference-Status--c471266999.md) · [429 Too Many Requests](Web-HTTP-Reference-Status-429--20815696e0.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status/503) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/reference/status/503/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/reference/status/503/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `http-status-code`
- spec-urls: `https://www.rfc-editor.org/info/rfc9110/#status.503`

## Reference text

The HTTP **`503 Service Unavailable`** [server error response](Web-HTTP-Reference-Status--c471266999.md) status code indicates that the server is not ready to handle the request.

Common causes are that a server is down for maintenance or overloaded.
During maintenance, server administrators may temporarily route all traffic to a `503` page, or this may happen automatically during software updates.
In overload cases, some server-side applications will reject requests with a `503` status when resource thresholds like memory, CPU, or connection pool limits are met.
Dropping incoming requests creates backpressure that prevents the server's compute resources from being exhausted, avoiding more severe failures.
If requests from specific clients are being restricted due to [rate limiting](https://developer.mozilla.org/en-US/docs/Glossary/Rate_limit), the appropriate response is [429 Too Many Requests](Web-HTTP-Reference-Status-429--20815696e0.md).

This response should be used for temporary conditions and the [Retry-After](Web-HTTP-Reference-Headers-Retry-After--7f9245879b.md) HTTP header should contain the estimated time for the recovery of the service, if possible.

A user-friendly page explaining the problem should be sent along with this response.

> [!NOTE]
> Caching-related headers sent with this response require special attention; a `503` indicates a temporary issue and responses shouldn't usually be cached as clients may receive outdated error pages after a fix has been deployed.

## Status

```http
503 Service Unavailable
```

## Examples

### 503 server error response

The following request tries to fetch a webpage, but receives a `503` response.
The response body contains a page describing the server state with a link to a support page for visitors.
An identifier is contained in the response body for illustration of a method that may help server administrators narrow down the root cause of the problem:

```http
GET /highlights HTTP/1.1
Host: example.com
User-Agent: curl/8.6.0
Accept: */*
```

```http
HTTP/1.1 503 Service Unavailable
Content-Type: text/html;
Content-Length: 123

<!doctype html>
<html lang="en">
<head>
  <title>503 Service Unavailable</title>
</head>
<body>
  <h1>503 Service Unavailable</h1>
  <p>The server was unable to complete your request. Please try again later.</p>
  <p>If this problem persists, please <a href="https://example.com/support">contact support</a>.</p>
  <p>Server logs contain details of this error with request ID: ABC-123.</p>
</body>
</html>
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status/503)

## See also

- [HTTP response status codes](Web-HTTP-Reference-Status--c471266999.md)
- [Retry-After](Web-HTTP-Reference-Headers-Retry-After--7f9245879b.md)
