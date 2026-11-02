---
title: MDN — Last-Modified header
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Last-Modified
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: b82c2542ac016aa1f04b98df89812beede33d11ebc4ffd866c401fa1b6e5d74b
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 273
---

# MDN — Last-Modified header

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [HTTP caching](Web-HTTP-Guides-Caching--c7a858d8c2.md) · [HTTP conditional requests](Web-HTTP-Guides-Conditional_requests--c7a11c1f9d.md) · [ETag header](Web-HTTP-Reference-Headers-ETag--fa929a4aeb.md) · [If-Match header](Web-HTTP-Reference-Headers-If-Match--73ff191317.md) · [If-Modified-Since header](Web-HTTP-Reference-Headers-If-Modified-Since--82ccaab1f8.md) · [If-None-Match header](Web-HTTP-Reference-Headers-If-None-Match--0a7b7a9297.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Last-Modified) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/reference/headers/last-modified/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/reference/headers/last-modified/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `http-header`
- browser-compat: `http.headers.Last-Modified`

## Reference text

The HTTP **`Last-Modified`** [response header](https://developer.mozilla.org/en-US/docs/Glossary/response%20header) contains a date and time when the origin server believes the resource was last modified.
It is used as a validator in [conditional requests](Web-HTTP-Guides-Conditional_requests--c7a11c1f9d.md) ([If-Modified-Since](Web-HTTP-Reference-Headers-If-Modified-Since--82ccaab1f8.md) or [If-Unmodified-Since](Web-HTTP-Reference-Headers-If-Unmodified-Since--ec9733c636.md)) to determine if a requested resource is the same as one already stored by the client.
It is less accurate than an [ETag](Web-HTTP-Reference-Headers-ETag--fa929a4aeb.md) for determining file contents, but can be used as a fallback mechanism if ETags are unavailable.

`Last-Modified` is also used by [crawlers](https://developer.mozilla.org/en-US/docs/Glossary/Crawler) to adjust crawl frequency, by browsers in [heuristic caching](Web-HTTP-Guides-Caching--c7a858d8c2.md), and by content management systems (CMS) to display the time the content was last modified.

<table class="properties">
  <tbody>
    <tr>
      <th scope="row">Header type</th>
      <td>[Response header](https://developer.mozilla.org/en-US/docs/Glossary/Response%20header), [Representation header](https://developer.mozilla.org/en-US/docs/Glossary/Representation%20header)</td>
    </tr>
    <tr>
      <th scope="row">[Forbidden request header](https://developer.mozilla.org/en-US/docs/Glossary/Forbidden%20request%20header)</th>
      <td>No</td>
    </tr>
    <tr>
      <th scope="row">
        [CORS-safelisted response header](https://developer.mozilla.org/en-US/docs/Glossary/CORS-safelisted%20response%20header)
      </th>
      <td>Yes</td>
    </tr>
  </tbody>
</table>

## Syntax

```http
Last-Modified: <day-name>, <day> <month> <year> <hour>:<minute>:<second> GMT
```

## Directives

- `<day-name>`
  - : One of "Mon", "Tue", "Wed", "Thu", "Fri", "Sat", or "Sun" (case-sensitive).
- `<day>`
  - : 2 digit day number, e.g., "04" or "23".
- `<month>`
  - : One of "Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec" (case-sensitive).
- `<year>`
  - : 4 digit year number, e.g., "1990" or "2016".
- `<hour>`
  - : 2 digit hour number, e.g., "09" or "23".
- `<minute>`
  - : 2 digit minute number, e.g., "04" or "59".
- `<second>`
  - : 2 digit second number, e.g., "04" or "59".
- GMT
  - : Greenwich Mean Time. HTTP dates are always expressed in GMT, never in local time.

## Examples

```http
Last-Modified: Wed, 21 Oct 2015 07:28:00 GMT
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Last-Modified)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Last-Modified)

## See also

- [Etag](Web-HTTP-Reference-Headers-ETag--fa929a4aeb.md)
- [HTTP Conditional Requests](Web-HTTP-Guides-Conditional_requests--c7a11c1f9d.md) guide
- [If-Match](Web-HTTP-Reference-Headers-If-Match--73ff191317.md), [If-Modified-Since](Web-HTTP-Reference-Headers-If-Modified-Since--82ccaab1f8.md), [If-Unmodified-Since](Web-HTTP-Reference-Headers-If-Unmodified-Since--ec9733c636.md), [If-None-Match](Web-HTTP-Reference-Headers-If-None-Match--0a7b7a9297.md) conditional request headers
- [304 Not Modified](Web-HTTP-Reference-Status-304--20b448d92b.md), [412 Precondition Failed](Web-HTTP-Reference-Status-412--28782c6902.md) response status codes
