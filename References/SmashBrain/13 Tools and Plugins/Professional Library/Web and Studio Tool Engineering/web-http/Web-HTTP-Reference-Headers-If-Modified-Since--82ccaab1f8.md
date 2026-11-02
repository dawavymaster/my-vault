---
title: MDN — If-Modified-Since header
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/If-Modified-Since
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 699078c2f8e5802b852c9903739b50bc1e51edda7f719db61feffbb97fb71734
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 249
---

# MDN — If-Modified-Since header

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [HTTP conditional requests](Web-HTTP-Guides-Conditional_requests--c7a11c1f9d.md) · [ETag header](Web-HTTP-Reference-Headers-ETag--fa929a4aeb.md) · [If-Match header](Web-HTTP-Reference-Headers-If-Match--73ff191317.md) · [If-None-Match header](Web-HTTP-Reference-Headers-If-None-Match--0a7b7a9297.md) · [If-Unmodified-Since header](Web-HTTP-Reference-Headers-If-Unmodified-Since--ec9733c636.md) · [Last-Modified header](Web-HTTP-Reference-Headers-Last-Modified--3ce5372a86.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/If-Modified-Since) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/reference/headers/if-modified-since/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/reference/headers/if-modified-since/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `http-header`
- browser-compat: `http.headers.If-Modified-Since`

## Reference text

The HTTP **`If-Modified-Since`** [request header](https://developer.mozilla.org/en-US/docs/Glossary/request%20header) makes a request [conditional](Web-HTTP-Guides-Conditional_requests--c7a11c1f9d.md).
The server sends back the requested resource, with a [200](Web-HTTP-Reference-Status-200--6a89325454.md) status, only if it has been modified after the date in the `If-Modified-Since` header.
If the resource has not been modified since, the response is a [304](Web-HTTP-Reference-Status-304--20b448d92b.md) without any body, and the [Last-Modified](Web-HTTP-Reference-Headers-Last-Modified--3ce5372a86.md) response header of the previous request contains the date of the last modification.

Unlike [If-Unmodified-Since](Web-HTTP-Reference-Headers-If-Unmodified-Since--ec9733c636.md), `If-Modified-Since` can only be used with a [GET](Web-HTTP-Reference-Methods-GET--ad23c6f3bd.md) or [HEAD](Web-HTTP-Reference-Methods-HEAD--3f1e6df4e6.md).
When used in combination with [If-None-Match](Web-HTTP-Reference-Headers-If-None-Match--0a7b7a9297.md), it is ignored, unless the server doesn't support `If-None-Match`.

The most common use case is to update a cached entity that has no associated [ETag](Web-HTTP-Reference-Headers-ETag--fa929a4aeb.md).

<table class="properties">
  <tbody>
    <tr>
      <th scope="row">Header type</th>
      <td>[Request header](https://developer.mozilla.org/en-US/docs/Glossary/Request%20header)</td>
    </tr>
    <tr>
      <th scope="row">[Forbidden request header](https://developer.mozilla.org/en-US/docs/Glossary/Forbidden%20request%20header)</th>
      <td>No</td>
    </tr>
  </tbody>
</table>

## Syntax

```http
If-Modified-Since: <day-name>, <day> <month> <year> <hour>:<minute>:<second> GMT
```

## Directives

- `<day-name>`
  - : One of `Mon`, `Tue`, `Wed`, `Thu`, `Fri`, `Sat`, or `Sun` (case-sensitive).
- `<day>`
  - : 2 digit day number, e.g., "04" or "23".
- `<month>`
  - : One of `Jan`, `Feb`, `Mar`, `Apr`, `May`, `Jun`, `Jul`, `Aug`, `Sep`, `Oct`, `Nov`, `Dec` (case sensitive).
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
If-Modified-Since: Wed, 21 Oct 2015 07:28:00 GMT
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/If-Modified-Since)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/If-Modified-Since)

## See also

- [ETag](Web-HTTP-Reference-Headers-ETag--fa929a4aeb.md)
- [If-Match](Web-HTTP-Reference-Headers-If-Match--73ff191317.md), [If-None-Match](Web-HTTP-Reference-Headers-If-None-Match--0a7b7a9297.md), [If-Unmodified-Since](Web-HTTP-Reference-Headers-If-Unmodified-Since--ec9733c636.md) conditional request headers
- [304 Not Modified](Web-HTTP-Reference-Status-304--20b448d92b.md), [412 Precondition Failed](Web-HTTP-Reference-Status-412--28782c6902.md) response status codes
