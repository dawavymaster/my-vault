---
title: MDN — If-Unmodified-Since header
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/If-Unmodified-Since
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 9973466dba0a1a29202f58b5fb9063d6f8cceb6f9976d0ca78f03c75ca3741c3
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 299
---

# MDN — If-Unmodified-Since header

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Safe (HTTP Methods)](../glossary/Glossary-Safe-HTTP--2a462c8c22.md) · [HTTP conditional requests](Web-HTTP-Guides-Conditional_requests--c7a11c1f9d.md) · [If-Match header](Web-HTTP-Reference-Headers-If-Match--73ff191317.md) · [If-Modified-Since header](Web-HTTP-Reference-Headers-If-Modified-Since--82ccaab1f8.md) · [If-None-Match header](Web-HTTP-Reference-Headers-If-None-Match--0a7b7a9297.md) · [If-Range header](Web-HTTP-Reference-Headers-If-Range--c1f13491b9.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/If-Unmodified-Since) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/reference/headers/if-unmodified-since/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/reference/headers/if-unmodified-since/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `http-header`
- browser-compat: `http.headers.If-Unmodified-Since`

## Reference text

The HTTP **`If-Unmodified-Since`** [request header](https://developer.mozilla.org/en-US/docs/Glossary/request%20header) makes the request for the resource [conditional](Web-HTTP-Guides-Conditional_requests--c7a11c1f9d.md).
The server will send the requested resource (or accept it in the case of a [POST](Web-HTTP-Reference-Methods-POST--c4c52dff3d.md) or another non-[safe](../glossary/Glossary-Safe-HTTP--2a462c8c22.md) method) only if the resource on the server has not been modified after the date in the request header.
If the resource has been modified after the specified date, the response will be a [412 Precondition Failed](Web-HTTP-Reference-Status-412--28782c6902.md) error.

The `If-Unmodified-Since` header is commonly used in the following situations:

- In conjunction with non-[safe](../glossary/Glossary-Safe-HTTP--2a462c8c22.md) methods like [POST](Web-HTTP-Reference-Methods-POST--c4c52dff3d.md), this header can be used to implement an [optimistic concurrency control](https://en.wikipedia.org/wiki/Optimistic_concurrency_control), as is done by some wikis: revision are rejected if the stored document has been modified since the original was retrieved, avoiding conflicts.
- In conjunction with a range request using the [Range](Web-HTTP-Reference-Headers-Range--12573fa401.md) header, this header can be used to ensure that the new fragment requested comes from an unmodified document.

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
If-Unmodified-Since: <day-name>, <day> <month> <year> <hour>:<minute>:<second> GMT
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
If-Unmodified-Since: Wed, 21 Oct 2015 07:28:00 GMT
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/If-Unmodified-Since)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/If-Unmodified-Since)

## See also

- [HTTP Conditional Requests](Web-HTTP-Guides-Conditional_requests--c7a11c1f9d.md) guide
- [Last-Modified](Web-HTTP-Reference-Headers-Last-Modified--3ce5372a86.md)
- [If-Range](Web-HTTP-Reference-Headers-If-Range--c1f13491b9.md), [Range](Web-HTTP-Reference-Headers-Range--12573fa401.md) range request headers
- [If-Match](Web-HTTP-Reference-Headers-If-Match--73ff191317.md), [If-Modified-Since](Web-HTTP-Reference-Headers-If-Modified-Since--82ccaab1f8.md), [If-None-Match](Web-HTTP-Reference-Headers-If-None-Match--0a7b7a9297.md) conditional request headers
- [304 Not Modified](Web-HTTP-Reference-Status-304--20b448d92b.md), [412 Precondition Failed](Web-HTTP-Reference-Status-412--28782c6902.md) response status codes
