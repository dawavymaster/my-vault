---
title: MDN — Retry-After header
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Retry-After
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: df9f9d9a117cd380ace345297e79910a7a3da3924502d376c8a5ec3cd5921325
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 207
---

# MDN — Retry-After header

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Date header](Web-HTTP-Reference-Headers-Date--0ffc24cc9e.md) · [301 Moved Permanently](Web-HTTP-Reference-Status-301--b2f5527e40.md) · [429 Too Many Requests](Web-HTTP-Reference-Status-429--20815696e0.md) · [503 Service Unavailable](Web-HTTP-Reference-Status-503--b4b2880c2c.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Retry-After) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/reference/headers/retry-after/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/reference/headers/retry-after/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `http-header`
- browser-compat: `http.headers.Retry-After`

## Reference text

The HTTP **`Retry-After`** [response header](https://developer.mozilla.org/en-US/docs/Glossary/response%20header) indicates how long the user agent should wait before making a follow-up request.
There are three main cases this header is used:

- In a [503 Service Unavailable](Web-HTTP-Reference-Status-503--b4b2880c2c.md) response, this indicates how long the service is expected to be unavailable.
- In a [429 Too Many Requests](Web-HTTP-Reference-Status-429--20815696e0.md) response, this indicates how long to wait before making a new request.
- In a redirect response, such as [301 Moved Permanently](Web-HTTP-Reference-Status-301--b2f5527e40.md), this indicates the minimum time that the user agent is asked to wait before issuing the redirected request.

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
Retry-After: <http-date>
Retry-After: <delay-seconds>
```

## Directives

- `<http-date>`
  - : A date after which to retry. See the [Date](Web-HTTP-Reference-Headers-Date--0ffc24cc9e.md) header for more details
    on the HTTP date format.
- `<delay-seconds>`
  - : A non-negative decimal integer indicating the seconds to delay after the response is
    received.

## Examples

### Dealing with scheduled downtime

Support for the `Retry-After` header on both clients and servers is still
inconsistent. However, some crawlers and spiders, like the Googlebot, honor the
`Retry-After` header. It is useful to send it along with a `503` response, so that search engines will keep
indexing your site when the downtime is over.

```http
Retry-After: Wed, 21 Oct 2015 07:28:00 GMT
Retry-After: 120
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Retry-After)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Retry-After)

## See also

- [503 Service Unavailable](Web-HTTP-Reference-Status-503--b4b2880c2c.md)
- [301 Moved Permanently](Web-HTTP-Reference-Status-301--b2f5527e40.md)
- [How to deal with planned site downtime](https://developers.google.com/search/blog/2011/01/how-to-deal-with-planned-site-downtime) on developers.google.com (2011)
