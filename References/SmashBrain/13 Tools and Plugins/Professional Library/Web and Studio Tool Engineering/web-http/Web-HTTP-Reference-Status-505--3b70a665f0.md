---
title: MDN — 505 HTTP Version Not Supported
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status/505
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 204c3af73926adaf493e19499ede59b06ac348b1429eec2151a5a237177b3a47
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 188
---

# MDN — 505 HTTP Version Not Supported

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Percent-encoding](../glossary/Glossary-Percent-encoding--d7022a533d.md) · [Upgrade header](Web-HTTP-Reference-Headers-Upgrade--d06c91b239.md) · [HTTP response status codes](Web-HTTP-Reference-Status--c471266999.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status/505) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/reference/status/505/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/reference/status/505/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `http-status-code`
- spec-urls: `https://httpwg.org/specs/rfc9110.html#status.505`

## Reference text

The HTTP **`505 HTTP Version Not Supported`** [server error response](Web-HTTP-Reference-Status--c471266999.md) status code indicates that the HTTP version used in the request is not supported by the server.

It's common to see this error when a request line is improperly formed such as `GET /path to resource HTTP/1.1` or with `\n` terminating the request line instead of `\r\n`.
For example, intermediaries such as load balancers may not handle request lines of a forwarded request as illustrated in the example below.

## Status

```http
505 HTTP Version Not Supported
```

## Examples

### A 505 due to malformed request-line

In the following example, a client requests `example.com/dog%20trainers`, but due to incorrect load balancer configuration, the [percent encoding](../glossary/Glossary-Percent-encoding--d7022a533d.md) in the URL is not handled properly.
In this case, the origin server sees `trainers` instead of the HTTP version, and a `505` response is returned instead.
A request identifier is contained in the response body for illustration of a way that may help server administrators narrow down the root cause of the problem:

```http
GET /dog trainers HTTP/1.1
Host: example.com
```

```http
HTTP/1.1 505 HTTP Version Not Supported
Content-Type: text/html;
Content-Length: 123

<!doctype html>
<html lang="en">
<head>
  <title>505 HTTP Version Not Supported</title>
</head>
<body>
  <h1>505 HTTP Version Not Supported</h1>
  <p>If this problem persists, please <a href="https://example.com/support">contact support</a>.</p>
  <p>Server logs contain details of this error with request ID: ABC-123.</p>
</body>
</html>
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status/505)

## See also

- [HTTP response status codes](Web-HTTP-Reference-Status--c471266999.md)
- [Upgrade](Web-HTTP-Reference-Headers-Upgrade--d06c91b239.md) header
