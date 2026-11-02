---
title: MDN — Accept-Ranges header
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Accept-Ranges
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: d3f0d1c057bb1e1b233d1bfbf81bc5d31c369288fa501378d3f5aec0c5b60665
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 205
---

# MDN — Accept-Ranges header

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [HTTP conditional requests](Web-HTTP-Guides-Conditional_requests--c7a11c1f9d.md) · [HTTP range requests](Web-HTTP-Guides-Range_requests--e850143ec2.md) · [If-Range header](Web-HTTP-Reference-Headers-If-Range--c1f13491b9.md) · [Range header](Web-HTTP-Reference-Headers-Range--12573fa401.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Accept-Ranges) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/reference/headers/accept-ranges/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/reference/headers/accept-ranges/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `http-header`
- browser-compat: `http.headers.Accept-Ranges`

## Reference text

The HTTP **`Accept-Ranges`** [response header](https://developer.mozilla.org/en-US/docs/Glossary/response%20header) is used by the server to advertise its support for [range requests](Web-HTTP-Guides-Range_requests--e850143ec2.md), allowing clients to request part or several parts of a resource.
The value of this header indicates the unit that can be used to define a range.

For example, a response with an `Accept-Ranges` header indicates that the server is capable of _resuming_ an interrupted download instead of a client restarting the transfer in full.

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
Accept-Ranges: <range-unit>
Accept-Ranges: none
```

## Directives

- `<range-unit>`
  - : The range unit that the server supports, although `bytes` is the only range unit formally defined by [RFC 7233](https://www.rfc-editor.org/rfc/rfc7233.html).
    Range units are registered in the [HTTP Range Unit Registry](https://www.iana.org/assignments/http-parameters#range-units).
- `none`
  - : No range unit is supported.
    This is equivalent to omitting the header and is, therefore, rarely used.
    This value was used in legacy browsers to disable or remove the pause buttons in the download manager if servers had no support for range requests.

## Examples

```http
Accept-Ranges: bytes
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Accept-Ranges)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Accept-Ranges)

## See also

- [HTTP range requests](Web-HTTP-Guides-Range_requests--e850143ec2.md) guide
- [HTTP conditional requests](Web-HTTP-Guides-Conditional_requests--c7a11c1f9d.md) guide
- [Range](Web-HTTP-Reference-Headers-Range--12573fa401.md), [If-Range](Web-HTTP-Reference-Headers-If-Range--c1f13491b9.md) request headers
- [IANA HTTP Range Unit Registry](https://www.iana.org/assignments/http-parameters#range-units)
