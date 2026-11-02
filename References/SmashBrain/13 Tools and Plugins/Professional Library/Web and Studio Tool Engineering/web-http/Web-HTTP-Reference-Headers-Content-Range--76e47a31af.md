---
title: MDN — Content-Range header
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Content-Range
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 55fd01db0debc54c7a0c53428fd0853a775fc81f38eb370d15f77e80907363df
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 227
---

# MDN — Content-Range header

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [HTTP range requests](Web-HTTP-Guides-Range_requests--e850143ec2.md) · [Content-Type header](Web-HTTP-Reference-Headers-Content-Type--a54bfbf41d.md) · [If-Range header](Web-HTTP-Reference-Headers-If-Range--c1f13491b9.md) · [Range header](Web-HTTP-Reference-Headers-Range--12573fa401.md) · [206 Partial Content](Web-HTTP-Reference-Status-206--32d1cc2235.md) · [416 Range Not Satisfiable](Web-HTTP-Reference-Status-416--4ec0ecb24b.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Content-Range) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/reference/headers/content-range/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/reference/headers/content-range/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `http-header`
- browser-compat: `http.headers.Content-Range`

## Reference text

The HTTP **`Content-Range`** [response header](https://developer.mozilla.org/en-US/docs/Glossary/response%20header) is used in [range requests](Web-HTTP-Guides-Range_requests--e850143ec2.md) to indicate where the content of a response body belongs in relation to a complete resource.

It should only be included in [206 Partial Content](Web-HTTP-Reference-Status-206--32d1cc2235.md) or [416 Range Not Satisfiable](Web-HTTP-Reference-Status-416--4ec0ecb24b.md) responses.

<table class="properties">
  <tbody>
    <tr>
      <th scope="row">Header type</th>
      <td>
        [Response header](https://developer.mozilla.org/en-US/docs/Glossary/Response%20header),
        [Content header](https://developer.mozilla.org/en-US/docs/Glossary/Content%20header)
      </td>
    </tr>
    <tr>
      <th scope="row">[Forbidden request header](https://developer.mozilla.org/en-US/docs/Glossary/Forbidden%20request%20header)</th>
      <td>No</td>
    </tr>
    <tr>
      <th scope="row">
        [CORS-safelisted request header](https://developer.mozilla.org/en-US/docs/Glossary/CORS-safelisted%20request%20header)
      </th>
      <td>No</td>
    </tr>
  </tbody>
</table>

## Syntax

```http
Content-Range: <unit> <range>/<size>
Content-Range: <unit> <range>/*
Content-Range: <unit> */<size>
```

## Directives

- `<unit>`
  - : The unit for specifying ranges.
    Currently, only `bytes` is supported.
- `<range>`
  - : A range with the format `<range-start>-<range-end>`, where `<range-start>` and `<range-end>` are integers for the start and end position (zero-indexed & inclusive) of the range in the given `<unit>`, respectively.
    `*` is used in a [416 Range Not Satisfiable](Web-HTTP-Reference-Status-416--4ec0ecb24b.md) response to indicate that the value is not a range.
- `<size>`
  - : The total length of the document (or `*` if unknown).

## Examples

### Partial content response

This [206 Partial Content](Web-HTTP-Reference-Status-206--32d1cc2235.md) response shows a partial response, with the `Content-Range` indicating that it contains the first 1024 bytes of a 146515 byte file.

```http
HTTP/2 206
content-type: image/jpeg
content-length: 1024
content-range: bytes 0-1023/146515
…

(binary content)
```

### Range not satisfiable

If the server cannot satisfy the requested range request, it should respond with a [416 Range Not Satisfiable](Web-HTTP-Reference-Status-416--4ec0ecb24b.md) status, and the `Content-Range` should specify `*` for the range along with the total size of the resource.

```http
HTTP/2 416

Content-Range: bytes */67589
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Content-Range)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Content-Range)

## See also

- [HTTP range requests](Web-HTTP-Guides-Range_requests--e850143ec2.md) guide
- [If-Range](Web-HTTP-Reference-Headers-If-Range--c1f13491b9.md), [Range](Web-HTTP-Reference-Headers-Range--12573fa401.md) headers
- [Content-Type](Web-HTTP-Reference-Headers-Content-Type--a54bfbf41d.md)
- [206 Partial Content](Web-HTTP-Reference-Status-206--32d1cc2235.md), [416 Range Not Satisfiable](Web-HTTP-Reference-Status-416--4ec0ecb24b.md) status codes
