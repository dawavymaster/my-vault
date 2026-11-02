---
title: MDN — 501 Not Implemented
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status/501
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 4bfd76c1d13d9498ea1b2b4099f835f5846bd506e805b65a646a6b7224f04908
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 319
---

# MDN — 501 Not Implemented

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [HTTP headers](Web-HTTP-Reference-Headers--37f11ec82c.md) · [Connection header](Web-HTTP-Reference-Headers-Connection--695b84850e.md) · [Retry-After header](Web-HTTP-Reference-Headers-Retry-After--7f9245879b.md) · [GET request method](Web-HTTP-Reference-Methods-GET--ad23c6f3bd.md) · [HEAD request method](Web-HTTP-Reference-Methods-HEAD--3f1e6df4e6.md) · [HTTP response status codes](Web-HTTP-Reference-Status--c471266999.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status/501) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/reference/status/501/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/reference/status/501/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `http-status-code`
- spec-urls: `https://www.rfc-editor.org/info/rfc9110/#status.501`

## Reference text

The HTTP **`501 Not Implemented`** [server error response](Web-HTTP-Reference-Status--c471266999.md) status code means that the server does not support the functionality required to fulfill the request.

A response with this status may also include a [Retry-After](Web-HTTP-Reference-Headers-Retry-After--7f9245879b.md) header, telling the client that they can retry the request after the specified time has elapsed.
A `501` response is cacheable by default unless caching headers instruct otherwise.

`501` is the appropriate response when the server does not recognize the request method and is incapable of supporting it for any resource.
Servers are required to support [GET](Web-HTTP-Reference-Methods-GET--ad23c6f3bd.md) and [HEAD](Web-HTTP-Reference-Methods-HEAD--3f1e6df4e6.md), and therefore must not return `501` in response to requests with these methods.
If the server does recognize the method, but intentionally does not allow it, the appropriate response is [405 Method Not Allowed](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status/405).

If you have visited a web page and you are seeing `501` errors, these issues require investigation and fixing by server owners or administrators.
You can clear your browser cache for the domain, disable proxies if you are using one, or try again later to see if it works as expected.

A `501` response can occur if proxies cannot not handle request methods used in the context of HTTP Extension Framework ([RFC 2774](https://www.rfc-editor.org/rfc/rfc2774.html)) applications.
This status can also occur in Web Distributed Authoring and Versioning ([WebDAV](https://developer.mozilla.org/en-US/docs/Glossary/WebDAV)) when a request method (`SEARCH`, `PROPFIND`) does not have a URL handler configured to process it.

## Status

```http
501 Not Implemented
```

## Examples

### Extension method not supported

In the following HTTP Extension Framework example, a client sends a request with a mandatory extension specified in the `C-MAN` header.
The [Connection](Web-HTTP-Reference-Headers-Connection--695b84850e.md) header specifies that these extensions are to be handled on a [hop-by-hop](Web-HTTP-Reference-Headers--37f11ec82c.md) basis.
A proxy refuses to forward the `M-GET` method, and sends a `501` error in response:

```http
M-GET /document HTTP/1.1
Host: example.com
C-Man: "http://www.example.org/"
Connection: C-Man
```

```http
HTTP/1.1 501 Not Implemented
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status/501)

## See also

- [HTTP response status codes](Web-HTTP-Reference-Status--c471266999.md)
- [510 Not Extended](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status/510)
- [HTTP 501 errors](https://learn.microsoft.com/en-us/aspnet/web-api/overview/testing-and-debugging/troubleshooting-http-405-errors-after-publishing-web-api-applications) in Microsoft ASP.NET documentation
