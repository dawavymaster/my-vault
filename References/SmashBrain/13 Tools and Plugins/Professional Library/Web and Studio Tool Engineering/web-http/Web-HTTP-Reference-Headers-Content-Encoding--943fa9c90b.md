---
title: MDN — Content-Encoding header
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Content-Encoding
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 9cb2501aa73538466d9d31375d37e2ff240b224054e311b52bcfa8c1689c5c34
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 459
---

# MDN — Content-Encoding header

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Compression Dictionary Transport](Web-HTTP-Guides-Compression_dictionary_transport--58551ba380.md) · [HTTP headers](Web-HTTP-Reference-Headers--37f11ec82c.md) · [Accept-Encoding header](Web-HTTP-Reference-Headers-Accept-Encoding--1afaa705e2.md) · [Content-Type header](Web-HTTP-Reference-Headers-Content-Type--a54bfbf41d.md) · [Transfer-Encoding header](Web-HTTP-Reference-Headers-Transfer-Encoding--d9e8c7b447.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Content-Encoding) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/reference/headers/content-encoding/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/reference/headers/content-encoding/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `http-header`
- browser-compat: `http.headers.Content-Encoding`

## Reference text

The HTTP **`Content-Encoding`** [representation header](https://developer.mozilla.org/en-US/docs/Glossary/representation%20header) lists the encodings and the order in which they have been applied to a resource.
This lets the recipient know how to decode the data in order to obtain the original content format described in the [Content-Type](Web-HTTP-Reference-Headers-Content-Type--a54bfbf41d.md) header.
Content encoding is mainly used to compress content without losing information about the original media type.

Servers should compress data as much as possible, and should use content encoding where appropriate.
Compressing already compressed media types, such as .zip or .jpeg, is usually not appropriate because it can increase the file size.
If the original media is already encoded (e.g., as a .zip file), this information is not included in the `Content-Encoding` header.

When the `Content-Encoding` header is present, other metadata (e.g., [Content-Length](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Content-Length)) refer to the encoded form of the data, not the original resource, unless explicitly stated.
Content encoding differs to [Transfer-Encoding](Web-HTTP-Reference-Headers-Transfer-Encoding--d9e8c7b447.md) in that `Transfer-Encoding` handles how HTTP messages themselves are delivered across the network on a [hop-by-hop basis](Web-HTTP-Reference-Headers--37f11ec82c.md).

<table class="properties">
  <tbody>
    <tr>
      <th scope="row">Header type</th>
      <td>[Representation header](https://developer.mozilla.org/en-US/docs/Glossary/Representation%20header)</td>
    </tr>
    <tr>
      <th scope="row">[Forbidden request header](https://developer.mozilla.org/en-US/docs/Glossary/Forbidden%20request%20header)</th>
      <td>No</td>
    </tr>
  </tbody>
</table>

## Syntax

```http
Content-Encoding: gzip
Content-Encoding: compress
Content-Encoding: deflate
Content-Encoding: br
Content-Encoding: zstd
Content-Encoding: dcb
Content-Encoding: dcz

// Multiple, in the order in which they were applied
Content-Encoding: deflate, gzip
```

## Directives

- `gzip`
  - : A format using the [Lempel-Ziv coding](https://en.wikipedia.org/wiki/LZ77_and_LZ78#LZ77) (LZ77), with a 32-bit CRC.
    This is the original format of the UNIX _gzip_ program.
    The HTTP/1.1 standard also recommends that the servers supporting this content-encoding should recognize `x-gzip` as an alias, for compatibility purposes.
- `compress`
  - : A format using the [Lempel-Ziv-Welch](https://en.wikipedia.org/wiki/LZW) (LZW) algorithm.
    The value name was taken from the UNIX _compress_ program, which implemented this algorithm.
    Like the compress program, which has disappeared from most UNIX distributions, this content-encoding is not used by many browsers today, partly because of a patent issue (it expired in 2003).
- `deflate`
  - : Using the [zlib](https://en.wikipedia.org/wiki/Zlib) structure (defined in [RFC 1950](https://www.rfc-editor.org/rfc/rfc1950.html)) with the [deflate](https://en.wikipedia.org/wiki/Deflate) compression algorithm (defined in [RFC 1951](https://www.rfc-editor.org/rfc/rfc1951.html)).
- `br`
  - : A format using the [Brotli](https://developer.mozilla.org/en-US/docs/Glossary/Brotli%20compression) algorithm structure (defined in [RFC 7932](https://www.rfc-editor.org/rfc/rfc7932.html)).
- `zstd`
  - : A format using the [Zstandard](https://developer.mozilla.org/en-US/docs/Glossary/Zstandard%20compression) algorithm structure (defined in [RFC 8878](https://www.rfc-editor.org/rfc/rfc8878.html)).
- `dcb` *[experimental]*
  - : A format that uses the [Dictionary-Compressed Brotli algorithm](https://datatracker.ietf.org/doc/html/draft-ietf-httpbis-compression-dictionary#name-dictionary-compressed-brotl). See [Compression Dictionary Transport](Web-HTTP-Guides-Compression_dictionary_transport--58551ba380.md).

- `dcz` *[experimental]*
  - : A format that uses the [Dictionary-Compressed Zstandard algorithm](https://datatracker.ietf.org/doc/html/draft-ietf-httpbis-compression-dictionary#name-dictionary-compressed-zstan). See [Compression Dictionary Transport](Web-HTTP-Guides-Compression_dictionary_transport--58551ba380.md).

## Examples

### Compressing with gzip

On the client side, you can advertise a list of compression schemes that will be sent along in an HTTP request. The [Accept-Encoding](Web-HTTP-Reference-Headers-Accept-Encoding--1afaa705e2.md) header is used for negotiating content encoding.

```http
Accept-Encoding: gzip, deflate
```

The server responds with the scheme used, indicated by the `Content-Encoding` response header.

```http
Content-Encoding: gzip
```

Whether a server uses compression methods requested by the client depends on server configuration and capabilities.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Content-Encoding)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Content-Encoding)

## See also

- [Accept-Encoding](Web-HTTP-Reference-Headers-Accept-Encoding--1afaa705e2.md)
- [Transfer-Encoding](Web-HTTP-Reference-Headers-Transfer-Encoding--d9e8c7b447.md)
- [Brotli compression](https://developer.mozilla.org/en-US/docs/Glossary/Brotli%20compression)
- [GZip compression](https://developer.mozilla.org/en-US/docs/Glossary/GZip%20compression)
- [Zstandard compression](https://developer.mozilla.org/en-US/docs/Glossary/Zstandard%20compression)
- [Compression Dictionary Transport guide](Web-HTTP-Guides-Compression_dictionary_transport--58551ba380.md)
