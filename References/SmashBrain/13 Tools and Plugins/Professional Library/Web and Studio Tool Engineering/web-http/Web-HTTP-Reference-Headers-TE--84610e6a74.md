---
title: MDN — TE header
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/TE
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 8bda7d021af0d1585fb13604a8448ec09e4fccf5d105e2fed936f33d7bd012af
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 264
---

# MDN — TE header

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Content-Encoding header](Web-HTTP-Reference-Headers-Content-Encoding--943fa9c90b.md) · [Trailer header](Web-HTTP-Reference-Headers-Trailer--d763087653.md) · [Transfer-Encoding header](Web-HTTP-Reference-Headers-Transfer-Encoding--d9e8c7b447.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/TE) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/reference/headers/te/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/reference/headers/te/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `http-header`
- browser-compat: `http.headers.TE`

## Reference text

The HTTP **`TE`** [request header](https://developer.mozilla.org/en-US/docs/Glossary/request%20header) specifies the transfer encodings the user agent is willing to accept.
The transfer encodings are for message compression and chunking of data during transmission.

Transfer encodings are applied at the protocol layer, so an application consuming responses receives the body as if no encoding was applied.

> [!NOTE]
> In [HTTP/2](https://httpwg.org/specs/rfc9113.html#ConnectionSpecific) and [HTTP/3](https://httpwg.org/specs/rfc9114.html#header-formatting), the `TE` header field is only accepted if the `trailers` value is set.

<table class="properties">
  <tbody>
    <tr>
      <th scope="row">Header type</th>
      <td>[Request header](https://developer.mozilla.org/en-US/docs/Glossary/Request%20header)</td>
    </tr>
    <tr>
      <th scope="row">[Forbidden request header](https://developer.mozilla.org/en-US/docs/Glossary/Forbidden%20request%20header)</th>
      <td>Yes</td>
    </tr>
  </tbody>
</table>

## Syntax

```http
TE: compress
TE: deflate
TE: gzip
TE: trailers
```

Multiple directives in a comma-separated list with [quality values](https://developer.mozilla.org/en-US/docs/Glossary/quality%20values) as weights:

```http
TE: trailers, deflate;q=0.5
```

## Directives

- `compress`
  - : A format using the [Lempel-Ziv-Welch](https://en.wikipedia.org/wiki/LZW) (LZW) algorithm is accepted as a transfer coding name.
- `deflate`
  - : Using the [zlib](https://en.wikipedia.org/wiki/Zlib) structure is accepted as a transfer coding name.
- `gzip`
  - : A format using the [Lempel-Ziv coding](https://en.wikipedia.org/wiki/LZ77_and_LZ78#LZ77) (LZ77), with a 32-bit CRC is accepted as a transfer coding name.
- `trailers`
  - : Indicates that the client will not discard trailer fields in a [chunked transfer coding](Web-HTTP-Reference-Headers-Transfer-Encoding--d9e8c7b447.md).
- `q`
  - : When multiple transfer codings are acceptable, the `q` parameter ([quality values](https://developer.mozilla.org/en-US/docs/Glossary/quality%20values)) syntax orders codings by preference.

Note that `chunked` is always supported by HTTP/1.1 recipients, so you don't need to specify it using the `TE` header.
See the [Transfer-Encoding](Web-HTTP-Reference-Headers-Transfer-Encoding--d9e8c7b447.md) header for more details.

## Examples

### Using the TE header with quality values

In the following request, the client indicates a preference for `gzip`-encoded responses with `deflate` as a second preference using a `q` value:

```http
GET /resource HTTP/1.1
Host: example.com
TE: gzip; q=1.0, deflate; q=0.8
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/TE)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/TE)

## See also

- [Transfer-Encoding](Web-HTTP-Reference-Headers-Transfer-Encoding--d9e8c7b447.md)
- [Content-Encoding](Web-HTTP-Reference-Headers-Content-Encoding--943fa9c90b.md)
- [Trailer](Web-HTTP-Reference-Headers-Trailer--d763087653.md)
- [Chunked transfer encoding](https://en.wikipedia.org/wiki/Chunked_transfer_encoding)
