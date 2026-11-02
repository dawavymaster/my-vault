---
title: MDN — Accept header
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Accept
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: c5bc655d320a5036c7d0b2482408f465aa36e250a7a21d4f10f710b5d476454f
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 381
---

# MDN — Accept header

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CORS-safelisted request header](../glossary/Glossary-CORS-safelisted_request_header--7469dd381f.md) · [Content negotiation](Web-HTTP-Guides-Content_negotiation--115f3a92cb.md) · [List of default Accept values](Web-HTTP-Guides-Content_negotiation-List_of_default_Accept_values--b951ffc695.md) · [Media types (MIME types)](Web-HTTP-Guides-MIME_types--58888ec1a1.md) · [Accept-Encoding header](Web-HTTP-Reference-Headers-Accept-Encoding--1afaa705e2.md) · [Accept-Language header](Web-HTTP-Reference-Headers-Accept-Language--12b7491af4.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Accept) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/reference/headers/accept/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/reference/headers/accept/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `http-header`
- browser-compat: `http.headers.Accept`

## Reference text

The HTTP **`Accept`** [request](https://developer.mozilla.org/en-US/docs/Glossary/request%20header) and [response header](https://developer.mozilla.org/en-US/docs/Glossary/response%20header) indicates which content types, expressed as [MIME types](Web-HTTP-Guides-MIME_types--58888ec1a1.md), the sender is able to understand.
In requests, the server uses [content negotiation](Web-HTTP-Guides-Content_negotiation--115f3a92cb.md) to select one of the proposals and informs the client of the choice with the [Content-Type](Web-HTTP-Reference-Headers-Content-Type--a54bfbf41d.md) response header.
In responses, it provides information about which content types the server can understand in messages to the requested resource, so that the content type can be used in subsequent requests to the resource.

Browsers set required values for this header based on the context of the request.
For example, a browser uses different values in a request when fetching a CSS stylesheet, image, video, or a script.

<table class="properties">
  <tbody>
    <tr>
      <th scope="row">Header type</th>
      <td>[Request header](https://developer.mozilla.org/en-US/docs/Glossary/Request%20header),
      [Response header](https://developer.mozilla.org/en-US/docs/Glossary/Response%20header)</td>
    </tr>
    <tr>
      <th scope="row">[Forbidden request header](https://developer.mozilla.org/en-US/docs/Glossary/Forbidden%20request%20header)</th>
      <td>No</td>
    </tr>
    <tr>
      <th scope="row">
        [CORS-safelisted request header](https://developer.mozilla.org/en-US/docs/Glossary/CORS-safelisted%20request%20header)
      </th>
      <td>
        Yes*
      </td>
    </tr>
  </tbody>
</table>

\* Values can't contain [CORS-unsafe request header bytes](https://fetch.spec.whatwg.org/#cors-unsafe-request-header-byte), including `"():<>?@[\]{},`, Delete `0x7F`, and control characters `0x00` to `0x19`, except for Tab `0x09`.

## Syntax

```http
Accept: <media-type>/<MIME_subtype>
Accept: <media-type>/*
Accept: */*

// Multiple types, weighted with the quality value syntax
Accept: text/html, application/xhtml+xml, application/xml;q=0.9, image/webp, */*;q=0.8
```

## Directives

- `<media-type>/<subtype>`
  - : A single, precise [media type](Web-HTTP-Guides-MIME_types--58888ec1a1.md), like `text/html`.
- `<media-type>/*`
  - : A media type without a subtype.
    For example, `image/*` corresponds to `image/png`, `image/svg`, `image/gif`, and other image types.
- `*/*`
  - : Any media type.
- `;q=` (q-factor weighting)
  - : A value in order of preference expressed using a relative [quality value](https://developer.mozilla.org/en-US/docs/Glossary/quality%20values) called the _weight_.

## Examples

### Using default Accept request headers

HTTP requests made using command-line tools such as [curl](https://curl.se/) and [wget](https://www.gnu.org/software/wget/) use `*/*` as the default `Accept` value:

```http
GET / HTTP/1.1
Host: example.com
User-Agent: curl/8.7.1
Accept: */*
```

Browser navigation typically has the following `Accept` request header value:

```http
GET /en-US/ HTTP/2
Host: developer.mozilla.org
Accept: text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8
…
```

After receiving the document, the default `Accept` values in requests for images on the `developer.mozilla.org` example look like this:

```http
Accept: image/avif,image/webp,image/png,image/svg+xml,image/*;q=0.8,*/*;q=0.5
```

### Configuring Accept request headers for JSON responses

Systems that involve API interaction commonly request `application/json` responses.
Here's an example of a [GET](Web-HTTP-Reference-Methods-GET--ad23c6f3bd.md) request where the client specifically requests a JSON response:

```http
GET /users/123 HTTP/1.1
Host: example.com
Authorization: Bearer abcd123
Accept: application/json
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Accept)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Accept)

## See also

- HTTP [content negotiation](Web-HTTP-Guides-Content_negotiation--115f3a92cb.md)
- [List of default Accept values](Web-HTTP-Guides-Content_negotiation-List_of_default_Accept_values--b951ffc695.md)
- [CORS safelist request header restrictions](../glossary/Glossary-CORS-safelisted_request_header--7469dd381f.md)
- A header with the result of the content negotiation: [Content-Type](Web-HTTP-Reference-Headers-Content-Type--a54bfbf41d.md)
- Other similar headers: [TE](Web-HTTP-Reference-Headers-TE--84610e6a74.md), [Accept-Encoding](Web-HTTP-Reference-Headers-Accept-Encoding--1afaa705e2.md), [Accept-Language](Web-HTTP-Reference-Headers-Accept-Language--12b7491af4.md)
