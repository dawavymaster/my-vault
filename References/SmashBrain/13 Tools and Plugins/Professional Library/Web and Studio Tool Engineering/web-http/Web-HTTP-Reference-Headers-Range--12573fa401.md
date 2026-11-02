---
title: MDN — Range header
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Range
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 8b3ae62da81da4e3db852e968cb538927826799de219280ab9dab8b8eae4c917
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 678
---

# MDN — Range header

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CORS-safelisted request header](../glossary/Glossary-CORS-safelisted_request_header--7469dd381f.md) · [Preflight request](../glossary/Glossary-Preflight_request--5afe41706c.md) · [Window: fetch() method](../web-api/Web-API-Window-fetch--920006feb5.md) · [HTTP range requests](Web-HTTP-Guides-Range_requests--e850143ec2.md) · [Accept-Ranges header](Web-HTTP-Reference-Headers-Accept-Ranges--d9a5c4de4f.md) · [Content-Encoding header](Web-HTTP-Reference-Headers-Content-Encoding--943fa9c90b.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Range) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/reference/headers/range/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/reference/headers/range/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `http-header`
- browser-compat: `http.headers.Range`

## Reference text

The HTTP **`Range`** [request header](https://developer.mozilla.org/en-US/docs/Glossary/request%20header) indicates the part of a resource that the server should return.
Several parts can be requested at the same time in one `Range` header, and the server may send back these ranges in a multipart document.
If the server sends back ranges, it uses the [206 Partial Content](Web-HTTP-Reference-Status-206--32d1cc2235.md) status code for the response.
If the ranges are invalid, the server returns the [416 Range Not Satisfiable](Web-HTTP-Reference-Status-416--4ec0ecb24b.md) error.

A server that doesn't support range requests may ignore the `Range` header and return the whole resource with a [200](Web-HTTP-Reference-Status-200--6a89325454.md) status code.
Older browsers used a response header of [Accept-Ranges: none](Web-HTTP-Reference-Headers-Accept-Ranges--d9a5c4de4f.md) to disable features like 'pause' or 'resume' in download managers, but since a server ignoring the `Range` header has the same meaning as responding with `Accept-Ranges: none`, the header is rarely used in this way.

Currently only [`bytes` units are registered](https://www.iana.org/assignments/http-parameters#range-units) which are _offsets_ (zero-indexed & inclusive).
If the requested data has a [content coding](Web-HTTP-Reference-Headers-Content-Encoding--943fa9c90b.md) applied, each byte range represents the encoded sequence of bytes, not the bytes that would be obtained after decoding.

The header is a [CORS-safelisted request header](../glossary/Glossary-CORS-safelisted_request_header--7469dd381f.md) when the directive specifies a single byte range.

<table class="properties">
  <tbody>
    <tr>
      <th scope="row">Header type</th>
      <td>[Request header](https://developer.mozilla.org/en-US/docs/Glossary/Request%20header)</td>
    </tr>
    <tr>
      <th scope="row">[Forbidden request header](https://developer.mozilla.org/en-US/docs/Glossary/Forbidden%20request%20header)</th>
      <td>No</td>
    </tr>
  </tbody>
</table>

## Syntax

```http
Range: <unit>=<range-start>-
Range: <unit>=<range-start>-<range-end>
Range: <unit>=<range-start>-<range-end>, …, <range-startN>-<range-endN>
Range: <unit>=-<suffix-length>
```

## Directives

- `<unit>`
  - : The unit in which ranges are defined.
    Currently only `bytes` are a registered unit.
- `<range-start>`
  - : An integer in the given unit indicating the start position of the request range.
- `<range-end>`
  - : An integer in the given unit indicating the end position of the requested range.
    This value is optional and, if omitted, the end of the resource is used as the end of the range.
- `<suffix-length>`
  - : An integer indicating the number of units at the end of the resource to return.

## Examples

The following examples show how to make requests using the `Range` header for CORS-safelisted requests, and for requesting multiple ranges.
Other examples can be found in the [HTTP range requests](Web-HTTP-Guides-Range_requests--e850143ec2.md) guide.

### Single byte ranges and CORS-safelisted requests

The `Range` header is a [CORS-safelisted request header](../glossary/Glossary-CORS-safelisted_request_header--7469dd381f.md) when the value is a single byte range.
This means that it can be used in cross-origin requests without triggering a [preflight](../glossary/Glossary-Preflight_request--5afe41706c.md) request, which is useful for requesting media and resuming downloads.

The following example requests the first 500 bytes of a resource:

```http
Range: bytes=0-499
```

To request the second 500 bytes:

```http
Range: bytes=500-999
```

Omitting the end position requests all remaining units of the resource, so the last 100 bytes of a resource with a length of 1000 bytes can be requested using:

```http
Range: bytes=900-
```

Alternatively, if it's unknown how large a resource is, the last `n` bytes can be requested using a suffix range of `-n`:

```http
Range: bytes=-100
```

### Requesting multiple ranges

Given a resource with a length of 10000 bytes, the following example requests three separate ranges; `200`-`999` (800 bytes), `2000`-`2499` (500 bytes), and finally `9500-`.
The ranges-specifier value `9500-` omits an end position which indicates that all bytes from 9500 onward are part of the third range (500 bytes).

```http
Range: bytes=200-999, 2000-2499, 9500-
```

This example requests the first 500 and last 500 bytes of the file.
The request may be rejected by the server if these ranges overlap (if the requested resource was less than 1000 bytes long, for instance).

```http
Range: bytes=0-499, -500
```

### Checking if a server supports range requests

The following curl command makes a [HEAD](Web-HTTP-Reference-Methods-HEAD--3f1e6df4e6.md) request for an image:

```bash
curl -v --http1.1 -I https://i.imgur.com/z4d4kWk.jpg
# or using the OPTIONS method:
# curl -v --http1.1 -X OPTIONS https://i.imgur.com/z4d4kWk.jpg
```

This results in the following HTTP request:

```http
HEAD /z4d4kWk.jpg HTTP/1.1
Host: i.imgur.com
User-Agent: curl/8.7.1
Accept: */*
```

The server responds with a `200` response, and the `Accept-Ranges: bytes` header is present (some headers are omitted for brevity):

```http
HTTP/1.1 200 OK
Connection: keep-alive
Content-Length: 146515
Content-Type: image/jpeg
…
Accept-Ranges: bytes
```

### Fetching a range from a blob URL

The [`blob:`](../web-uri/Web-URI-Reference-Schemes-blob--d410b600bf.md) URL also supports range requests by using [`fetch()`](../web-api/Web-API-Window-fetch--920006feb5.md).

```js
const blob = new Blob(["Hello, world!"], { type: "text/plain" });
const url = URL.createObjectURL(blob);
fetch(url, {
  headers: {
    Range: "bytes=7-11",
  },
})
  .then((response) => response.text())
  .then((text) => console.log(text)); // "world"
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Range)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Range)

## See also

- [If-Range](Web-HTTP-Reference-Headers-If-Range--c1f13491b9.md) conditional request header
- [Content-Range](Web-HTTP-Reference-Headers-Content-Range--76e47a31af.md) response header
- [Content-Type](Web-HTTP-Reference-Headers-Content-Type--a54bfbf41d.md)
- [Accept-Ranges](Web-HTTP-Reference-Headers-Accept-Ranges--d9a5c4de4f.md)
- [206 Partial Content](Web-HTTP-Reference-Status-206--32d1cc2235.md)
- [416 Range Not Satisfiable](Web-HTTP-Reference-Status-416--4ec0ecb24b.md)
- [HTTP range requests](Web-HTTP-Guides-Range_requests--e850143ec2.md) guide
- [CORS-safelisted request header](../glossary/Glossary-CORS-safelisted_request_header--7469dd381f.md)
