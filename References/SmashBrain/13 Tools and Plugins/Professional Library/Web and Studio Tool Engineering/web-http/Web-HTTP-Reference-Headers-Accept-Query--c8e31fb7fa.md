---
title: MDN — Accept-Query header
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Accept-Query
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 24d348bf0e3295eb0945ac30597b98fc8decf73940e2be166e064aa847710ae6
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 523
---

# MDN — Accept-Query header

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Media types (MIME types)](Web-HTTP-Guides-MIME_types--58888ec1a1.md) · [Accept header](Web-HTTP-Reference-Headers-Accept--9b35a58863.md) · [Content-Location header](Web-HTTP-Reference-Headers-Content-Location--1ee68d7f6e.md) · [Content-Type header](Web-HTTP-Reference-Headers-Content-Type--a54bfbf41d.md) · [Location header](Web-HTTP-Reference-Headers-Location--03f47bd32f.md) · [Vary header](Web-HTTP-Reference-Headers-Vary--c428ade074.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Accept-Query) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/reference/headers/accept-query/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/reference/headers/accept-query/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `http-header`
- spec-urls: `https://www.rfc-editor.org/rfc/rfc10008.html#name-the-accept-query-header-fie`

## Reference text

The HTTP **`Accept-Query`** [response header](https://developer.mozilla.org/en-US/docs/Glossary/response%20header) indicates that a resource supports the [QUERY](Web-HTTP-Reference-Methods-QUERY--c877aa62cf.md) method and identifies the query format [media types](Web-HTTP-Guides-MIME_types--58888ec1a1.md) that it accepts.
Despite its name, `Accept-Query` is sent by the server in a response, not by the client in a request: it tells clients what they may send as the content of a subsequent `QUERY` request.

`Accept-Query` is a structured field whose value is a list of media ranges (a media type that might include wildcards), each represented as a structured field string or token and optionally including structured field parameters.
The order of media types in the list is not significant.
Its value applies to every URI on the server with the same path, regardless of the URI's query component.
If requests to the same resource return differing `Accept-Query` values, the most recently received value that is still fresh applies.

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
// Token or equivalent quoted string
Accept-Query: <media-type>/<subtype>
Accept-Query: "<media-type>/<subtype>"

// Tokens including wildcards
Accept-Query: <media-type>/*
Accept-Query: */*

// Comma-separated list of media ranges in any order, mixing tokens and strings
Accept-Query: <media-type>/<subtype>, "<media-type-2>/<subtype-2>", <media-type-3>/*

// Media type parameters expressed as structured field parameters
Accept-Query: <media-type>/<subtype>;<parameter>=<value>
Accept-Query: <media-type>/<subtype>;<parameter>="<value>"
```

> [!NOTE]
> Although its value looks similar to [Accept](Web-HTTP-Reference-Headers-Accept--9b35a58863.md), `Accept-Query` is a structured field ([RFC 9651](https://www.rfc-editor.org/rfc/rfc9651.html)) and must be parsed as one.
> In particular, it has no notion of preference via `q` ([quality values](https://developer.mozilla.org/en-US/docs/Glossary/quality%20values)) arguments: every media range in the list is equally acceptable, and the order of the list is not significant.
> This is because `Accept-Query` is a response header while `Accept` is a request header.

## Directives

- `<media-type>/<subtype>`
  - : A [media type](Web-HTTP-Guides-MIME_types--58888ec1a1.md) with a subtype that the resource accepts as `QUERY` request content, such as `application/json`.
    Expressed as a structured field token.
- `"<media-type>/<subtype>"`
  - : The same value expressed as a structured field string.
    The choice between a token and a string carries no meaning, so recipients must not treat the two forms differently.
    A string is required where the media range is not a valid token, such as when the type begins with a digit.
- `<media-type>/*`
  - : A media type that accepts any subtype.
    For example, `image/*` corresponds to `image/png`, `image/svg`, `image/gif`, and other image types.
- `*/*`
  - : Any media type.
- `;<parameter>=<value>`
  - : A media type parameter, such as `;charset="UTF-8"`, mapped to a structured field parameter on the preceding media range.
    Parameter values are themselves tokens or strings.
    The media range itself is always written without its parameters.

## Examples

### Advertising supported query formats

The following response indicates that the resource supports `QUERY` requests with `application/x-www-form-urlencoded` or `application/sql` content:

```http
HTTP/1.1 200 OK
Content-Type: application/json
Accept-Query: application/x-www-form-urlencoded, application/sql
```

### Using strings and media type parameters

Media ranges may equally be written as quoted strings, and the two forms can be mixed in one list.
Here the resource accepts JSONPath queries, and SQL queries that are encoded as UTF-8:

```http
HTTP/1.1 200 OK
Content-Type: application/json
Accept-Query: "application/jsonpath", application/sql;charset="UTF-8"
```

Because the response depends on the content of the `QUERY` request, a server may also send a [Vary](Web-HTTP-Reference-Headers-Vary--c428ade074.md) header naming the fields involved:

```http
HTTP/1.1 200 OK
Content-Type: text/csv
Accept-Query: "application/sql", "application/xslt+xml"
Vary: Accept-Query, Content-Encoding, Content-Type
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Accept-Query)

## Browser compatibility

Browser compatibility is not relevant for this header.
Browsers have no built-in handling of `Accept-Query`; it's up to the client sending `QUERY` requests to read the header and use it to select a supported media type for the request content.

## See also

- [QUERY](Web-HTTP-Reference-Methods-QUERY--c877aa62cf.md) request method
- [Accept](Web-HTTP-Reference-Headers-Accept--9b35a58863.md)
- [Content-Type](Web-HTTP-Reference-Headers-Content-Type--a54bfbf41d.md)
- [Content-Location](Web-HTTP-Reference-Headers-Content-Location--1ee68d7f6e.md)
- [Location](Web-HTTP-Reference-Headers-Location--03f47bd32f.md)
- [Vary](Web-HTTP-Reference-Headers-Vary--c428ade074.md)
- [415 Unsupported Media Type](Web-HTTP-Reference-Status-415--32ffd9dc16.md)
