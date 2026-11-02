---
title: MDN — Accept-Patch header
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Accept-Patch
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 8925b902efb258f995001876c7b7938b36dba4679e0f35600bf440ffeecd536b
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 210
---

# MDN — Accept-Patch header

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Media types (MIME types)](Web-HTTP-Guides-MIME_types--58888ec1a1.md) · [Accept-Post header](Web-HTTP-Reference-Headers-Accept-Post--366436b826.md) · [OPTIONS request method](Web-HTTP-Reference-Methods-OPTIONS--48ada60a56.md) · [PATCH request method](Web-HTTP-Reference-Methods-PATCH--09b6a8201b.md) · [415 Unsupported Media Type](Web-HTTP-Reference-Status-415--32ffd9dc16.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Accept-Patch) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/reference/headers/accept-patch/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/reference/headers/accept-patch/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `http-header`
- spec-urls: `https://www.rfc-editor.org/info/rfc5789/#section-3.1`

## Reference text

The HTTP **`Accept-Patch`** [response header](https://developer.mozilla.org/en-US/docs/Glossary/response%20header) advertises which [media types](Web-HTTP-Guides-MIME_types--58888ec1a1.md) the server is able to understand in a [PATCH](Web-HTTP-Reference-Methods-PATCH--09b6a8201b.md) request.
For example, a server receiving a `PATCH` request with an unsupported media type could reply with [415 Unsupported Media Type](Web-HTTP-Reference-Status-415--32ffd9dc16.md) and an `Accept-Patch` header referencing one or more supported media types.

The header should appear in [OPTIONS](Web-HTTP-Reference-Methods-OPTIONS--48ada60a56.md) requests to a resource that supports the `PATCH` method.
An `Accept-Patch` header in a response to any request method implicitly means that a `PATCH` is allowed on the target resource in the request.

> [!NOTE]
> IANA maintains [a list of official content encodings](https://www.iana.org/assignments/http-parameters#content-coding).
> The `bzip` and `bzip2` encodings are non-standard but may be used in some cases, particularly for legacy support.

<table class="properties">
  <tbody>
    <tr>
      <th scope="row">Header type</th>
      <td>[Response header](https://developer.mozilla.org/en-US/docs/Glossary/Response%20header)</td>
    </tr>
  </tbody>
</table>

## Syntax

```http
Accept-Patch: <media-type>/<subtype>
Accept-Patch: <media-type>/*
Accept-Patch: */*

// Comma-separated list of media types
Accept-Patch: <media-type>/<subtype>, <media-type>/<subtype>
```

## Directives

- `<media-type>/<subtype>`
  - : A single, precise [media type](Web-HTTP-Guides-MIME_types--58888ec1a1.md), like `text/html`.
- `<media-type>/*`
  - : A media type without a subtype.
    For example, `image/*` corresponds to `image/png`, `image/svg`, `image/gif`, and other image types.
- `*/*`
  - : Any media type.

## Examples

```http
Accept-Patch: application/json
Accept-Patch: application/json, text/plain
Accept-Patch: text/plain;charset=utf-8
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Accept-Patch)

## Browser compatibility

Browser compatibility is not relevant for this header.
The server sends the header, and the specification doesn't define client behavior.

## See also

- [Accept-Post](Web-HTTP-Reference-Headers-Accept-Post--366436b826.md)
- [415 Unsupported Media Type](Web-HTTP-Reference-Status-415--32ffd9dc16.md)
- [PATCH](Web-HTTP-Reference-Methods-PATCH--09b6a8201b.md) request method
