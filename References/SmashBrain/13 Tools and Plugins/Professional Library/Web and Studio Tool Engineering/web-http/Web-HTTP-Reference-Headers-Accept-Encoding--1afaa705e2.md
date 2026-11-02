---
title: MDN — Accept-Encoding header
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Accept-Encoding
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 04c26b7e1f922e949390e0827b0e14494581ce44e4491497d5108d136c3ceedd
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 596
---

# MDN — Accept-Encoding header

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Quality values](../glossary/Glossary-Quality_values--eab633d3e7.md) · [Compression Dictionary Transport](Web-HTTP-Guides-Compression_dictionary_transport--58551ba380.md) · [Content negotiation](Web-HTTP-Guides-Content_negotiation--115f3a92cb.md) · [Accept header](Web-HTTP-Reference-Headers-Accept--9b35a58863.md) · [Accept-Language header](Web-HTTP-Reference-Headers-Accept-Language--12b7491af4.md) · [Content-Encoding header](Web-HTTP-Reference-Headers-Content-Encoding--943fa9c90b.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Accept-Encoding) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/reference/headers/accept-encoding/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/reference/headers/accept-encoding/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `http-header`
- browser-compat: `http.headers.Accept-Encoding`

## Reference text

The HTTP **`Accept-Encoding`** [request](https://developer.mozilla.org/en-US/docs/Glossary/request%20header) and [response header](https://developer.mozilla.org/en-US/docs/Glossary/response%20header) indicates the content encoding (usually a compression algorithm) that the sender can understand.
In requests, the server uses [content negotiation](Web-HTTP-Guides-Content_negotiation--115f3a92cb.md) to select one of the encoding proposals from the client and informs the client of that choice with the [Content-Encoding](Web-HTTP-Reference-Headers-Content-Encoding--943fa9c90b.md) response header.
In responses, it provides information about which content encodings the server can understand in messages to the requested resource, so that the encoding can be used in subsequent requests to the resource.
For example, `Accept-Encoding` is included in a [415 Unsupported Media Type](Web-HTTP-Reference-Status-415--32ffd9dc16.md) response if a request to a resource (e.g., [PUT](Web-HTTP-Reference-Methods-PUT--e2f7affe00.md)) used an unsupported encoding.

Even if both the client and the server support the same compression algorithms, the server may choose not to compress the body of a response if the `identity` value is also acceptable.
This happens in two common cases:

1. The data is already compressed, meaning a second round of compression will not reduce the transmitted data size, and may actually increase the size of the content in some cases.
   This is true for pre-compressed image formats (JPEG, for instance).
2. The server is overloaded and cannot allocate computing resources to perform the compression. For example, Microsoft recommends not to compress if a server uses more than 80% of its computational power.

As long as the `identity;q=0` or `*;q=0` directives do not explicitly forbid the `identity` value that means no encoding, the server must never return a [406 Not Acceptable](Web-HTTP-Reference-Status-406--801ce547bd.md) error.

> [!NOTE]
> IANA maintains [a list of official content encodings](https://www.iana.org/assignments/http-parameters#content-coding).
> The `bzip` and `bzip2` encodings are non-standard, but may be used in some cases, particularly for legacy support.

<table class="properties">
  <tbody>
    <tr>
      <th scope="row">Header type</th>
      <td>[Request header](https://developer.mozilla.org/en-US/docs/Glossary/Request%20header), [Response header](https://developer.mozilla.org/en-US/docs/Glossary/Response%20header)</td>
    </tr>
    <tr>
      <th scope="row">[Forbidden request header](https://developer.mozilla.org/en-US/docs/Glossary/Forbidden%20request%20header)</th>
      <td>Yes</td>
    </tr>
  </tbody>
</table>

## Syntax

```http
Accept-Encoding: gzip
Accept-Encoding: compress
Accept-Encoding: deflate
Accept-Encoding: br
Accept-Encoding: zstd
Accept-Encoding: dcb
Accept-Encoding: dcz
Accept-Encoding: identity
Accept-Encoding: *

// Multiple algorithms, weighted with the quality value syntax:
Accept-Encoding: deflate, gzip;q=1.0, *;q=0.5
```

## Directives

- `gzip`
  - : A compression format that uses the [Lempel-Ziv coding](https://en.wikipedia.org/wiki/LZ77_and_LZ78#LZ77) (LZ77) with a 32-bit CRC.
- `compress`
  - : A compression format that uses the [Lempel-Ziv-Welch](https://en.wikipedia.org/wiki/LZW) (LZW) algorithm.
- `deflate`
  - : A compression format that uses the [zlib](https://en.wikipedia.org/wiki/Zlib) structure with the [_deflate_](https://en.wikipedia.org/wiki/DEFLATE) compression algorithm.
- `br`
  - : A compression format that uses the [Brotli](https://en.wikipedia.org/wiki/Brotli) algorithm.
- `zstd`
  - : A compression format that uses the [Zstandard](https://en.wikipedia.org/wiki/Zstd) algorithm.
- `dcb` *[experimental]*
  - : A format that uses the [Dictionary-Compressed Brotli](https://datatracker.ietf.org/doc/html/draft-ietf-httpbis-compression-dictionary#name-dictionary-compressed-brotl) algorithm. See [Compression Dictionary Transport](Web-HTTP-Guides-Compression_dictionary_transport--58551ba380.md).
- `dcz` *[experimental]*
  - : A format that uses the [Dictionary-Compressed Zstandard](https://datatracker.ietf.org/doc/html/draft-ietf-httpbis-compression-dictionary#name-dictionary-compressed-zstan) algorithm. See [Compression Dictionary Transport](Web-HTTP-Guides-Compression_dictionary_transport--58551ba380.md).
- `identity`
  - : Indicates the identity function (that is, without modification or compression). This value is always considered as acceptable, even if omitted.
- `*` (wildcard)
  - : Matches any content encoding not already listed in the header. This is the default value if the header is not present. This directive does not suggest that any algorithm is supported but indicates that no preference is expressed.
- `;q=` (qvalues weighting)
  - : Any value is placed in an order of preference expressed using a relative [quality value](../glossary/Glossary-Quality_values--eab633d3e7.md) called _weight_.

## Examples

### Default Accept-Encoding values

Browser navigation typically has the following `Accept-Encoding` request header value:

```http
GET /en-US/ HTTP/2
Host: developer.mozilla.org
Accept-Encoding: gzip, deflate, br, zstd
```

### Weighted Accept-Encoding values

The following header shows `Accept-Encoding` preferences using a quality value between `0` (lowest priority) and `1` (highest-priority).
Brotli compression is weighted at `1.0`, making `br` the client's first choice, followed by `gzip` at `0.8` priority, and then any other content encoding at `0.1`:

```http
Accept-Encoding: br;q=1.0, gzip;q=0.8, *;q=0.1
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Accept-Encoding)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Accept-Encoding)

## See also

- [415 Unsupported Media Type](Web-HTTP-Reference-Status-415--32ffd9dc16.md)
- HTTP [content negotiation](Web-HTTP-Guides-Content_negotiation--115f3a92cb.md)
- A header with the result of the content negotiation: [Content-Encoding](Web-HTTP-Reference-Headers-Content-Encoding--943fa9c90b.md)
- Other similar headers: [TE](Web-HTTP-Reference-Headers-TE--84610e6a74.md), [Accept](Web-HTTP-Reference-Headers-Accept--9b35a58863.md), [Accept-Language](Web-HTTP-Reference-Headers-Accept-Language--12b7491af4.md)
- [Brotli compression](https://developer.mozilla.org/en-US/docs/Glossary/Brotli%20compression)
- [GZip compression](https://developer.mozilla.org/en-US/docs/Glossary/GZip%20compression)
- [Zstandard compression](https://developer.mozilla.org/en-US/docs/Glossary/Zstandard%20compression)
- [Compression Dictionary Transport guide](Web-HTTP-Guides-Compression_dictionary_transport--58551ba380.md)
