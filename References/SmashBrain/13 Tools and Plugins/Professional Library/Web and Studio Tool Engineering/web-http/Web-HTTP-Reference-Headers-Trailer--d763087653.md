---
title: MDN — Trailer header
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Trailer
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 9904bedffcfe79c7c4e70a6ae614f8146eaab0c6527b87a49ef491d8d3eda9f1
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 216
---

# MDN — Trailer header

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Authorization header](Web-HTTP-Reference-Headers-Authorization--9c85a2a5e5.md) · [Cache-Control header](Web-HTTP-Reference-Headers-Cache-Control--66cb2caf32.md) · [Content-Encoding header](Web-HTTP-Reference-Headers-Content-Encoding--943fa9c90b.md) · [Content-Range header](Web-HTTP-Reference-Headers-Content-Range--76e47a31af.md) · [Content-Type header](Web-HTTP-Reference-Headers-Content-Type--a54bfbf41d.md) · [Max-Forwards header](Web-HTTP-Reference-Headers-Max-Forwards--b02fdd2758.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Trailer) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/reference/headers/trailer/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/reference/headers/trailer/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `http-header`
- browser-compat: `http.headers.Trailer`

## Reference text

The HTTP **Trailer** [request](https://developer.mozilla.org/en-US/docs/Glossary/request%20header) and [response header](https://developer.mozilla.org/en-US/docs/Glossary/response%20header) allows the sender to include additional fields at the end of chunked messages in order to supply metadata that might be dynamically generated while the message body is sent.

> [!NOTE]
> The [TE](Web-HTTP-Reference-Headers-TE--84610e6a74.md) request header needs to be set to `trailers` to allow trailer fields.

> [!WARNING]
> Developers cannot access HTTP trailers via the Fetch API or XHR.
> Additionally, browsers ignore HTTP trailers, with the exception of [Server-Timing](Web-HTTP-Reference-Headers-Server-Timing--accc6006bc.md).
> See [Browser compatibility](#browser_compatibility) for more information.

<table class="properties">
  <tbody>
    <tr>
      <th scope="row">Header type</th>
      <td>
        [Request header](https://developer.mozilla.org/en-US/docs/Glossary/Request%20header),
        [Response header](https://developer.mozilla.org/en-US/docs/Glossary/Response%20header),
        [Content header](https://developer.mozilla.org/en-US/docs/Glossary/Content%20header)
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
Trailer: header-names
```

## Directives

- `header-names`
  - : HTTP header fields which will be present in the trailer part of chunked messages.
    The following header names are **disallowed**:
    - [Content-Encoding](Web-HTTP-Reference-Headers-Content-Encoding--943fa9c90b.md), [Content-Type](Web-HTTP-Reference-Headers-Content-Type--a54bfbf41d.md), [Content-Range](Web-HTTP-Reference-Headers-Content-Range--76e47a31af.md), and `Trailer`
    - Authentication headers (e.g., [Authorization](Web-HTTP-Reference-Headers-Authorization--9c85a2a5e5.md) or [Set-Cookie](Web-HTTP-Reference-Headers-Set-Cookie--f9fb63b10d.md))
    - Message framing headers (e.g., [Transfer-Encoding](Web-HTTP-Reference-Headers-Transfer-Encoding--d9e8c7b447.md) and [Content-Length](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Content-Length))
    - Routing headers (e.g., [Host](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Host))
    - Request modifiers (e.g., controls and conditionals, like [Cache-Control](Web-HTTP-Reference-Headers-Cache-Control--66cb2caf32.md), [Max-Forwards](Web-HTTP-Reference-Headers-Max-Forwards--b02fdd2758.md), or [TE](Web-HTTP-Reference-Headers-TE--84610e6a74.md))

## Examples

### Server-Timing as HTTP trailer

Some browsers support showing server timing data in developer tools when the [Server-Timing](Web-HTTP-Reference-Headers-Server-Timing--accc6006bc.md) header is sent as a trailer.
In the following response, the `Trailer` header is used to indicate that a `Server-Timing` header will follow the response body.
A metric `custom-metric` with a duration of `123.4` milliseconds is sent:

```http
HTTP/1.1 200 OK
Transfer-Encoding: chunked
Trailer: Server-Timing

--- response body ---
Server-Timing: custom-metric;dur=123.4
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Trailer)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Trailer)

## See also

- [Server-Timing](Web-HTTP-Reference-Headers-Server-Timing--accc6006bc.md)
- [Transfer-Encoding](Web-HTTP-Reference-Headers-Transfer-Encoding--d9e8c7b447.md)
- [TE](Web-HTTP-Reference-Headers-TE--84610e6a74.md)
- [Chunked transfer encoding](https://en.wikipedia.org/wiki/Chunked_transfer_encoding)
