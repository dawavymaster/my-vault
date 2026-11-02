---
title: MDN — Accept-Post header
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Accept-Post
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: b65541c30262beab46fd0603e079ac3e1d49bc110acbadbd6eab729786d4e1cf
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 251
---

# MDN — Accept-Post header

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Media types (MIME types)](Web-HTTP-Guides-MIME_types--58888ec1a1.md) · [Accept header](Web-HTTP-Reference-Headers-Accept--9b35a58863.md) · [Accept-Patch header](Web-HTTP-Reference-Headers-Accept-Patch--ac9a185faf.md) · [OPTIONS request method](Web-HTTP-Reference-Methods-OPTIONS--48ada60a56.md) · [POST request method](Web-HTTP-Reference-Methods-POST--c4c52dff3d.md) · [415 Unsupported Media Type](Web-HTTP-Reference-Status-415--32ffd9dc16.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Accept-Post) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/reference/headers/accept-post/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/reference/headers/accept-post/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `http-header`
- spec-urls: `https://www.w3.org/TR/ldp/#header-accept-post`

## Reference text

The HTTP **`Accept-Post`** [response header](https://developer.mozilla.org/en-US/docs/Glossary/response%20header) advertises which [media types](Web-HTTP-Guides-MIME_types--58888ec1a1.md) are accepted by the server in a [POST](Web-HTTP-Reference-Methods-POST--c4c52dff3d.md) request.
For example, a server receiving a `POST` request with an unsupported media type could reply with [415 Unsupported Media Type](Web-HTTP-Reference-Status-415--32ffd9dc16.md) and an `Accept-Post` header referencing one or more supported media types.

The header should appear in [OPTIONS](Web-HTTP-Reference-Methods-OPTIONS--48ada60a56.md) requests to a resource that supports the `POST` method.
An `Accept-Post` header in a response to any request method implicitly means that a `POST` is allowed on the target resource in the request.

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
Accept-Post: <media-type>/<subtype>
Accept-Post: <media-type>/*
Accept-Post: */*

// Comma-separated list of media types
Accept-Post: <media-type>/<subtype>, <media-type>/<subtype>
```

> [!NOTE]
> The `Accept-Post` header specifies a media range in the same way as [Accept](Web-HTTP-Reference-Headers-Accept--9b35a58863.md), except that it has no notion of preference via `q` ([quality values](https://developer.mozilla.org/en-US/docs/Glossary/quality%20values)) arguments.
> This is because `Accept-Post` is a response header while `Accept` is a request header.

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
Accept-Post: application/json, text/plain
Accept-Post: image/webp
Accept-Post: */*
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Accept-Post)

## Browser compatibility

Browser compatibility is not relevant for this header.
The header is sent by the server and the specification does not define client behavior.

## See also

- [Accept-Patch](Web-HTTP-Reference-Headers-Accept-Patch--ac9a185faf.md)
- [POST](Web-HTTP-Reference-Methods-POST--c4c52dff3d.md) request method
