---
title: MDN — Sec-CH-Width header
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Sec-CH-Width
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 54a198adc66b33e90383ae1096f2acbdc9b8322a85250a8a70308fd9e41e1857
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 277
upstream_status:
- experimental
---

# MDN — Sec-CH-Width header

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [HTTP caching](Web-HTTP-Guides-Caching--c7a858d8c2.md) · [HTTP Client hints](Web-HTTP-Guides-Client_hints--ad1b5b9ce2.md) · [Sec-CH-DPR header](Web-HTTP-Reference-Headers-Sec-CH-DPR--f6b31a380f.md) · [Sec-CH-Device-Memory header](Web-HTTP-Reference-Headers-Sec-CH-Device-Memory--f96286e020.md) · [Sec-CH-Viewport-Height header](Web-HTTP-Reference-Headers-Sec-CH-Viewport-Height--f6816cec57.md) · [Sec-CH-Viewport-Width header](Web-HTTP-Reference-Headers-Sec-CH-Viewport-Width--850918502f.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Sec-CH-Width) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/reference/headers/sec-ch-width/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/reference/headers/sec-ch-width/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `http-header`
- browser-compat: `http.headers.Sec-CH-Width`

## Reference text

*[secure context required]*[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Sec-CH-Width)

The HTTP **`Sec-CH-Width`** [request header](https://developer.mozilla.org/en-US/docs/Glossary/request%20header) is a [device client hint](Web-HTTP-Guides-Client_hints--ad1b5b9ce2.md) which indicates the desired resource width in physical pixels — the intrinsic size of an image. The provided pixel value is a number rounded to the smallest following integer (i.e., ceiling value).

The hint is only sent on image requests.

The hint allows the client to request a resource that is optimal for both the screen and the layout: taking into account both the density-corrected width of the screen and the image's extrinsic size within the layout.

If the desired resource width is not known at the time of the request or the resource does not have a display width, the `Sec-CH-Width` header field can be omitted.
If the `Sec-CH-Width` header appears more than once in a message the last occurrence is used.

<table class="properties">
  <tbody>
    <tr>
      <th scope="row">Header type</th>
      <td>
        [Request header](https://developer.mozilla.org/en-US/docs/Glossary/Request%20header),
        <a href="Web-HTTP-Guides-Client_hints--ad1b5b9ce2.md">Client hint</a>
      </td>
    </tr>
    <tr>
      <th scope="row">[Forbidden request header](https://developer.mozilla.org/en-US/docs/Glossary/Forbidden%20request%20header)</th>
      <td>No</td>
    </tr>
  </tbody>
</table>

## Syntax

```http
Width: <number>
```

## Directives

- `<number>`
  - : The width of the resource in physical pixels, rounded up to the nearest integer.

## Examples

The server first needs to opt in to receive the `Sec-CH-Width` header by sending the response headers [Accept-CH](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Accept-CH) containing `Sec-CH-Width`.

```http
Accept-CH: Sec-CH-Width
```

Then on subsequent image requests the client might send `Sec-CH-Width` header back:

```http
Width: 1920
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Sec-CH-Width)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Sec-CH-Width)

## See also

- Device and responsive image client hints
  - [Width](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Width) *[deprecated]*
  - [Sec-CH-Viewport-Width](Web-HTTP-Reference-Headers-Sec-CH-Viewport-Width--850918502f.md)
  - [Sec-CH-Viewport-Height](Web-HTTP-Reference-Headers-Sec-CH-Viewport-Height--f6816cec57.md)
  - [Sec-CH-Device-Memory](Web-HTTP-Reference-Headers-Sec-CH-Device-Memory--f96286e020.md)
  - [Sec-CH-DPR](Web-HTTP-Reference-Headers-Sec-CH-DPR--f6b31a380f.md)
- [Accept-CH](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Accept-CH)
- [HTTP Caching: Vary](Web-HTTP-Guides-Caching--c7a858d8c2.md) and [Vary](Web-HTTP-Reference-Headers-Vary--c428ade074.md) header
- [Improving user privacy and developer experience with User-Agent Client Hints](https://developer.chrome.com/docs/privacy-security/user-agent-client-hints) (developer.chrome.com)
