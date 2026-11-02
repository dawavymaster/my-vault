---
title: MDN — 416 Range Not Satisfiable
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status/416
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 6e1e9317171b258f382d238142153013c0145e5658f3f4bfeed937c7dc158234
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 199
---

# MDN — 416 Range Not Satisfiable

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [HTTP range requests](Web-HTTP-Guides-Range_requests--e850143ec2.md) · [Content-Range header](Web-HTTP-Reference-Headers-Content-Range--76e47a31af.md) · [Range header](Web-HTTP-Reference-Headers-Range--12573fa401.md) · [HTTP response status codes](Web-HTTP-Reference-Status--c471266999.md) · [206 Partial Content](Web-HTTP-Reference-Status-206--32d1cc2235.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status/416) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/reference/status/416/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/reference/status/416/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `http-status-code`
- spec-urls: `https://www.rfc-editor.org/info/rfc9110/#status.416`

## Reference text

The HTTP **`416 Range Not Satisfiable`** [client error response](Web-HTTP-Reference-Status--c471266999.md) status code indicates that a server could not serve the requested ranges.
The most likely reason for this response is that the document doesn't contain such [ranges](Web-HTTP-Guides-Range_requests--e850143ec2.md), or that the [Range](Web-HTTP-Reference-Headers-Range--12573fa401.md) header value, though syntactically correct, doesn't make sense.

The `416` response message should contain a [Content-Range](Web-HTTP-Reference-Headers-Content-Range--76e47a31af.md) indicating an unsatisfied range (that is a `'*'`) followed by a `'/'` and the current length of the resource, e.g., `Content-Range: bytes */12777`

When encountering this error, browsers typically either abort the operation (for example, a download will be considered non-resumable) or request the whole document again without ranges.

## Status

```http
416 Range Not Satisfiable
```

## Examples

### Malformed range request

The following request asks for a range of 1000-1999 bytes from a text file.
The first position unit (1000) is larger than the actual resource on the server (800 bytes):

```http
GET /files/prose.txt HTTP/1.1
Host: example.com
Range: bytes=1000-1999
```

The server supports range requests and sends back the current length of the selected representation in the [Content-Range](Web-HTTP-Reference-Headers-Content-Range--76e47a31af.md) header:

```http
HTTP/1.1 416 Range Not Satisfiable
Date: Fri, 28 Jun 2024 11:40:58 GMT
Content-Range: bytes */800
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status/416)

## See also

- [HTTP response status codes](Web-HTTP-Reference-Status--c471266999.md)
- [206 Partial Content](Web-HTTP-Reference-Status-206--32d1cc2235.md)
- [HTTP range requests](Web-HTTP-Guides-Range_requests--e850143ec2.md)
- [Content-Range](Web-HTTP-Reference-Headers-Content-Range--76e47a31af.md)
- [Range](Web-HTTP-Reference-Headers-Range--12573fa401.md)
