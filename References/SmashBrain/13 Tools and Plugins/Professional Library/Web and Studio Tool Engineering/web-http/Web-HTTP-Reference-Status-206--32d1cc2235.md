---
title: MDN — 206 Partial Content
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status/206
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: d32abce3b0e500d022a23beca60f97ee09b628db046c99f58f96dbeaf24cc1d9
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 217
---

# MDN — 206 Partial Content

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [HTTP range requests](Web-HTTP-Guides-Range_requests--e850143ec2.md) · [Content-Range header](Web-HTTP-Reference-Headers-Content-Range--76e47a31af.md) · [Content-Type header](Web-HTTP-Reference-Headers-Content-Type--a54bfbf41d.md) · [If-Range header](Web-HTTP-Reference-Headers-If-Range--c1f13491b9.md) · [Range header](Web-HTTP-Reference-Headers-Range--12573fa401.md) · [HTTP request methods](Web-HTTP-Reference-Methods--8deb07e25e.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status/206) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/reference/status/206/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/reference/status/206/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `http-status-code`
- spec-urls: `https://www.rfc-editor.org/info/rfc9110/#status.206`

## Reference text

The HTTP **`206 Partial Content`** [successful response](Web-HTTP-Reference-Status--c471266999.md) status code is sent in response to a [range request](Web-HTTP-Guides-Range_requests--e850143ec2.md).
The response body contains the requested ranges of data as specified in the [Range](Web-HTTP-Reference-Headers-Range--12573fa401.md) header of the request.

The format of the response depends on the number of ranges requested.
If a single range is requested, the [Content-Type](Web-HTTP-Reference-Headers-Content-Type--a54bfbf41d.md) of the entire response is set to the type of the document, and a [Content-Range](Web-HTTP-Reference-Headers-Content-Range--76e47a31af.md) is provided.
If several ranges are requested, the [Content-Type](Web-HTTP-Reference-Headers-Content-Type--a54bfbf41d.md) is set to `multipart/byteranges`, and each fragment covers one range, with its own [Content-Range](Web-HTTP-Reference-Headers-Content-Range--76e47a31af.md) and [Content-Type](Web-HTTP-Reference-Headers-Content-Type--a54bfbf41d.md) headers describing it.

## Status

```http
206 Partial Content
```

## Examples

### Receiving a `206` response for a single requested range

The following is a sample `206` response when a single range of `21010-` (bytes 21010 to the end of file) of an image file is requested.
The response contains [Content-Type](Web-HTTP-Reference-Headers-Content-Type--a54bfbf41d.md) of `image/gif` and the [Content-Range](Web-HTTP-Reference-Headers-Content-Range--76e47a31af.md) is provided:

```http
GET /z4d4kWk.gif HTTP/1.1
Host: images.example.com
Range: bytes=21010-
```

```http
HTTP/1.1 206 Partial Content
Date: Wed, 15 Nov 2015 06:25:24 GMT
Last-Modified: Wed, 15 Nov 2015 04:58:08 GMT
Content-Range: bytes 21010-47021/47022
Content-Length: 26012
Content-Type: image/gif
ETag: "abc123"
Accept-Ranges: bytes

# 26012 bytes of partial image data…
```

### Receiving a `206` response for multiple requested ranges

Following is a sample `206` response when two ranges of a PDF file are requested.
The response contains the `multipart/byteranges` [Content-Type](Web-HTTP-Reference-Headers-Content-Type--a54bfbf41d.md) with a separate [Content-Type](Web-HTTP-Reference-Headers-Content-Type--a54bfbf41d.md) (`application/pdf`) and [Content-Range](Web-HTTP-Reference-Headers-Content-Range--76e47a31af.md) for each range.

```http
GET /price-list.pdf HTTP/1.1
Host: example.com
Range: bytes=234-639,4590-7999
```

```http
HTTP/1.1 206 Partial Content
Date: Wed, 15 Nov 2015 06:25:24 GMT
Last-Modified: Wed, 15 Nov 2015 04:58:08 GMT
Content-Length: 1741
Content-Type: multipart/byteranges; boundary=String_separator
ETag: "abc123"
Accept-Ranges: bytes

--String_separator
Content-Type: application/pdf
Content-Range: bytes 234-639/8000

# content of first range (406 bytes)
--String_separator
Content-Type: application/pdf
Content-Range: bytes 4590-7999/8000

# content of second range (3410 bytes)
--String_separator--
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status/206)

## See also

- [If-Range](Web-HTTP-Reference-Headers-If-Range--c1f13491b9.md)
- [Range](Web-HTTP-Reference-Headers-Range--12573fa401.md)
- [Content-Range](Web-HTTP-Reference-Headers-Content-Range--76e47a31af.md)
- [Content-Type](Web-HTTP-Reference-Headers-Content-Type--a54bfbf41d.md)
- [HTTP request methods](Web-HTTP-Reference-Methods--8deb07e25e.md)
- [HTTP response status codes](Web-HTTP-Reference-Status--c471266999.md)
