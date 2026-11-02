---
title: MDN — Max-Forwards header
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Max-Forwards
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 9ace1d9b3857ac0c34a96f8ecc12d49122e84b4a206c6469892bc41c332303a1
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 182
---

# MDN — Max-Forwards header

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [OPTIONS request method](Web-HTTP-Reference-Methods-OPTIONS--48ada60a56.md) · [TRACE request method](Web-HTTP-Reference-Methods-TRACE--b02d1d34f0.md) · [200 OK](Web-HTTP-Reference-Status-200--6a89325454.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Max-Forwards) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/reference/headers/max-forwards/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/reference/headers/max-forwards/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `http-header`
- spec-urls: `https://httpwg.org/specs/rfc9110.html#field.max-forwards`

## Reference text

The HTTP **`Max-Forwards`** [request header](https://developer.mozilla.org/en-US/docs/Glossary/request%20header) is used with the [TRACE](Web-HTTP-Reference-Methods-TRACE--b02d1d34f0.md) and [OPTIONS](Web-HTTP-Reference-Methods-OPTIONS--48ada60a56.md) method to limit the number of nodes (usually [proxies](https://developer.mozilla.org/en-US/docs/Glossary/Proxy_server)) that the request goes through.

Its value is an integer indicating the _maximum amount_ of nodes it must visit.
At each node, the value is decremented and the request is forwarded to the next node until the destination is reached or the received value of `Max-Forwards` is zero.
The request is then sent back (excluding sensitive headers where appropriate) as the body of a [200](Web-HTTP-Reference-Status-200--6a89325454.md) response.
This allows the client to see what is being received at the other end of the request chain (the [Via](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Via) header is of particular interest) for testing or diagnostic purposes.

If the `Max-Forwards` header is not present in a `TRACE` or `OPTIONS` request, a node will assume that there is no maximum number of forwards.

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
Max-Forwards: <integer>
```

## Examples

```http
Max-Forwards: 0
Max-Forwards: 10
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Max-Forwards)

## Browser compatibility

This feature is neither targeted at, nor implemented in, browsers.

## See also

- [TRACE](Web-HTTP-Reference-Methods-TRACE--b02d1d34f0.md) method
- [OPTIONS](Web-HTTP-Reference-Methods-OPTIONS--48ada60a56.md) method
- [405 Method Not Allowed](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status/405)
