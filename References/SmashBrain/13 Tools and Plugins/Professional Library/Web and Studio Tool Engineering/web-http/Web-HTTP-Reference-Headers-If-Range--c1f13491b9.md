---
title: MDN — If-Range header
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/If-Range
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: f06e15347ac529fe310daec7133e9ccb70e632e1539ba6ab47354e833516ed4c
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 296
---

# MDN — If-Range header

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [HTTP conditional requests](Web-HTTP-Guides-Conditional_requests--c7a11c1f9d.md) · [HTTP range requests](Web-HTTP-Guides-Range_requests--e850143ec2.md) · [ETag header](Web-HTTP-Reference-Headers-ETag--fa929a4aeb.md) · [If-Match header](Web-HTTP-Reference-Headers-If-Match--73ff191317.md) · [If-Modified-Since header](Web-HTTP-Reference-Headers-If-Modified-Since--82ccaab1f8.md) · [If-None-Match header](Web-HTTP-Reference-Headers-If-None-Match--0a7b7a9297.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/If-Range) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/reference/headers/if-range/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/reference/headers/if-range/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `http-header`
- browser-compat: `http.headers.If-Range`

## Reference text

The HTTP **`If-Range`** [request header](https://developer.mozilla.org/en-US/docs/Glossary/request%20header) makes a range request [conditional](Web-HTTP-Guides-Conditional_requests--c7a11c1f9d.md).
If the condition is fulfilled, a [range request](Web-HTTP-Guides-Range_requests--e850143ec2.md) is issued, and the server sends back a [206 Partial Content](Web-HTTP-Reference-Status-206--32d1cc2235.md) response with part (or parts) of the resource in the body.
If the condition is not fulfilled, the full resource is sent back with a [200 OK](Web-HTTP-Reference-Status-200--6a89325454.md) status.

This header can be used either with the [Last-Modified](Web-HTTP-Reference-Headers-Last-Modified--3ce5372a86.md) validator or with [ETag](Web-HTTP-Reference-Headers-ETag--fa929a4aeb.md), but not with both.

The most common use case is to resume a download with guarantees that the resource on the server has not been modified since the last part has been received by the client.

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
If-Range: <day-name>, <day> <month> <year> <hour>:<minute>:<second> GMT
If-Range: <etag>
```

## Directives

- `<etag>`
  - : An entity tag uniquely representing the requested resource. It is a string of ASCII
    characters placed between double quotes (Like `"675af34563dc-tr34"`). A weak entity tag (one prefixed by `W/`) must not be used in this header.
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
If-Range: Wed, 21 Oct 2015 07:28:00 GMT

If-Range: "67ab43"
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/If-Range)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/If-Range)

## See also

- [HTTP Conditional Requests](Web-HTTP-Guides-Conditional_requests--c7a11c1f9d.md) guide
- [ETag](Web-HTTP-Reference-Headers-ETag--fa929a4aeb.md)
- [Last-Modified](Web-HTTP-Reference-Headers-Last-Modified--3ce5372a86.md)
- [If-Match](Web-HTTP-Reference-Headers-If-Match--73ff191317.md), [If-Modified-Since](Web-HTTP-Reference-Headers-If-Modified-Since--82ccaab1f8.md), [If-Unmodified-Since](Web-HTTP-Reference-Headers-If-Unmodified-Since--ec9733c636.md), [If-None-Match](Web-HTTP-Reference-Headers-If-None-Match--0a7b7a9297.md) conditional request headers
- [206 Partial Content](Web-HTTP-Reference-Status-206--32d1cc2235.md), [412 Precondition Failed](Web-HTTP-Reference-Status-412--28782c6902.md), [416 Range Not Satisfiable](Web-HTTP-Reference-Status-416--4ec0ecb24b.md) response status codes
