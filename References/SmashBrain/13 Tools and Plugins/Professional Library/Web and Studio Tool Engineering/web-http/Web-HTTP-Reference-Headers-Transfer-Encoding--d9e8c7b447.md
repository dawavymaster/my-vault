---
title: MDN — Transfer-Encoding header
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Transfer-Encoding
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: f28f662f40b343cd49a045c4125d1da373b96ce586a0c8e0eaf7bf6346e577f6
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 559
---

# MDN — Transfer-Encoding header

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [HTTP headers](Web-HTTP-Reference-Headers--37f11ec82c.md) · [Accept-Encoding header](Web-HTTP-Reference-Headers-Accept-Encoding--1afaa705e2.md) · [Content-Encoding header](Web-HTTP-Reference-Headers-Content-Encoding--943fa9c90b.md) · [GET request method](Web-HTTP-Reference-Methods-GET--ad23c6f3bd.md) · [HEAD request method](Web-HTTP-Reference-Methods-HEAD--3f1e6df4e6.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Transfer-Encoding) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/reference/headers/transfer-encoding/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/reference/headers/transfer-encoding/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `http-header`
- browser-compat: `http.headers.Transfer-Encoding`

## Reference text

The HTTP **`Transfer-Encoding`** [request](https://developer.mozilla.org/en-US/docs/Glossary/request%20header) and [response header](https://developer.mozilla.org/en-US/docs/Glossary/response%20header) specifies the form of encoding used to transfer messages between nodes on the network.

`Transfer-Encoding` is a [hop-by-hop header](Web-HTTP-Reference-Headers--37f11ec82c.md), that is applied to a message between two nodes, not to a resource itself.
Each segment of a multi-node connection can use different `Transfer-Encoding` values.
If you want to compress data over the whole connection, use the end-to-end [Content-Encoding](Web-HTTP-Reference-Headers-Content-Encoding--943fa9c90b.md) header instead.

In practice this header is rarely used, and in those cases it is almost always used with `chunked`.

That said, the specification indicates that when present in a message it indicates the compression used on the message in that hop, and/or whether the message has been chunked.
For example, `Transfer-Encoding: gzip, chunked` indicates that the content has been compressed using the gzip coding and then chunked using the chunked coding while forming the message body.

The header is optional in responses to a [HEAD](Web-HTTP-Reference-Methods-HEAD--3f1e6df4e6.md) request as these messages have no body and, therefore, no transfer encoding.
When present it indicates the value that would have applied to the corresponding response to a [GET](Web-HTTP-Reference-Methods-GET--ad23c6f3bd.md) message, if that `GET` request did not include a preferred `Transfer-Encoding`.

> [!WARNING]
> HTTP/2 disallows all uses of the `Transfer-Encoding` header.
> HTTP/2 and later provide more efficient mechanisms for data streaming than chunked transfer.
> Usage of the header in HTTP/2 may likely result in a specific `protocol error`.

<table class="properties">
  <tbody>
    <tr>
      <th scope="row">Header type</th>
      <td>
        [Request header](https://developer.mozilla.org/en-US/docs/Glossary/Request%20header), [Response header](https://developer.mozilla.org/en-US/docs/Glossary/Response%20header), [Content header](https://developer.mozilla.org/en-US/docs/Glossary/Content%20header)
      </td>
    </tr>
    <tr>
      <th scope="row">[Forbidden request header](https://developer.mozilla.org/en-US/docs/Glossary/Forbidden%20request%20header)</th>
      <td>Yes</td>
    </tr>
  </tbody>
</table>

## Syntax

```http
Transfer-Encoding: chunked
Transfer-Encoding: compress
Transfer-Encoding: deflate
Transfer-Encoding: gzip

// Several values can be listed, separated by a comma
Transfer-Encoding: gzip, chunked
```

## Directives

- `chunked`
  - : Data is sent in a series of chunks.
    Content can be sent in streams of unknown size to be transferred as a sequence of length-delimited buffers, so the sender can keep a connection open, and let the recipient know when it has received the entire message.
    The [Content-Length](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Content-Length) header must be omitted, and at the beginning of each chunk, a string of hex digits indicate the size of the chunk-data in octets, followed by `\r\n` and then the chunk itself, followed by another `\r\n`.
    The terminating chunk is a zero-length chunk.
- `compress`
  - : A format using the [Lempel-Ziv-Welch](https://en.wikipedia.org/wiki/LZW) (LZW) algorithm.
    The value name was taken from the UNIX _compress_ program, which implemented this algorithm.
    Like the compress program, which has disappeared from most UNIX distributions, this content-encoding is used by almost no browsers today, partly because of a patent issue (which expired in 2003).
- `deflate`
  - : Using the [zlib](https://en.wikipedia.org/wiki/Zlib) structure (defined in [RFC 1950](https://datatracker.ietf.org/doc/html/rfc1950)), with the [_deflate_](https://en.wikipedia.org/wiki/DEFLATE) compression algorithm (defined in [RFC 1951](https://datatracker.ietf.org/doc/html/rfc1952)).
- `gzip`
  - : A format using the [Lempel-Ziv coding](https://en.wikipedia.org/wiki/LZ77_and_LZ78#LZ77) (LZ77), with a 32-bit CRC.
    This is originally the format of the UNIX _gzip_ program.
    The HTTP/1.1 standard also recommends that the servers supporting this content-encoding should recognize `x-gzip` as an alias, for compatibility purposes.

## Examples

### Response with chunked encoding

Chunked encoding is useful when larger amounts of data are sent to the client and the total size of the response may not be known until the request has been fully processed.
For example, when generating a large HTML table resulting from a database query or when transmitting large images.
A chunked response looks like this:

```http
HTTP/1.1 200 OK
Content-Type: text/plain
Transfer-Encoding: chunked

7\r\n
Welcome\r\n
1c\r\n
to Mozilla Developer Network\r\n
0\r\n
\r\n
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Transfer-Encoding)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Transfer-Encoding)

## See also

- [Accept-Encoding](Web-HTTP-Reference-Headers-Accept-Encoding--1afaa705e2.md)
- [Content-Encoding](Web-HTTP-Reference-Headers-Content-Encoding--943fa9c90b.md)
- [Content-Length](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Content-Length)
- [Chunked transfer encoding](https://en.wikipedia.org/wiki/Chunked_transfer_encoding)
