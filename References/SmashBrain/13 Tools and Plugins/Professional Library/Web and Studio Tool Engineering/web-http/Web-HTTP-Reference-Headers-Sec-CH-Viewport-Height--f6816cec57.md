---
title: MDN — Sec-CH-Viewport-Height header
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Sec-CH-Viewport-Height
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 53337e426201fcd8c2d0425c1c7e4b96ba92df1ae30a039b076d0a37d0fc22f1
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 280
upstream_status:
- experimental
---

# MDN — Sec-CH-Viewport-Height header

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [HTTP caching](Web-HTTP-Guides-Caching--c7a858d8c2.md) · [HTTP Client hints](Web-HTTP-Guides-Client_hints--ad1b5b9ce2.md) · [Sec-CH-DPR header](Web-HTTP-Reference-Headers-Sec-CH-DPR--f6b31a380f.md) · [Sec-CH-Device-Memory header](Web-HTTP-Reference-Headers-Sec-CH-Device-Memory--f96286e020.md) · [Sec-CH-Viewport-Width header](Web-HTTP-Reference-Headers-Sec-CH-Viewport-Width--850918502f.md) · [Vary header](Web-HTTP-Reference-Headers-Vary--c428ade074.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Sec-CH-Viewport-Height) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/reference/headers/sec-ch-viewport-height/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/reference/headers/sec-ch-viewport-height/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `http-header`
- browser-compat: `http.headers.Sec-CH-Viewport-Height`

## Reference text

*[secure context required]*[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Sec-CH-Viewport-Height)

The HTTP **`Sec-CH-Viewport-Height`** [request header](https://developer.mozilla.org/en-US/docs/Glossary/request%20header) is a [device client hint](Web-HTTP-Guides-Client_hints--ad1b5b9ce2.md) which provides the client's layout viewport height in [CSS pixels](https://developer.mozilla.org/en-US/docs/Glossary/CSS%20pixel).
The value is rounded up to the smallest following integer (i.e., ceiling value).

The hint can be used with other screen-specific hints to deliver images optimized for a specific screen size, or to omit resources that are not needed for a particular screen height.
If the `Sec-CH-Viewport-Height` header appears more than once in a message the last occurrence is used.

A server has to opt-in to receive the `Sec-CH-Viewport-Height` header from the client, by sending the [Accept-CH](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Accept-CH) response header.
Servers that opt-in will typically also specify it in the [Vary](Web-HTTP-Reference-Headers-Vary--c428ade074.md) header which informs caches that the server may send different responses based on the header value in a request.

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
Sec-CH-Viewport-Height: <number>
```

## Directives

- `<number>`
  - : The height of the user's viewport in [CSS pixels](https://developer.mozilla.org/en-US/docs/Glossary/CSS%20pixel), rounded up to the nearest integer.

## Examples

### Using Sec-CH-Viewport-Height

A server must first opt-in to receive the `Sec-CH-Viewport-Height` header by sending the response header [Accept-CH](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Accept-CH) containing the directive `Sec-CH-Viewport-Height`.

```http
Accept-CH: Sec-CH-Viewport-Height
```

In subsequent requests, the client might send `Sec-CH-Viewport-Height` header:

```http
Sec-CH-Viewport-Height: 480
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Sec-CH-Viewport-Height)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Sec-CH-Viewport-Height)

## See also

- [Improving user privacy and developer experience with User-Agent Client Hints](https://developer.chrome.com/docs/privacy-security/user-agent-client-hints) (developer.chrome.com)
- Device and responsive image client hints
  - [Sec-CH-Device-Memory](Web-HTTP-Reference-Headers-Sec-CH-Device-Memory--f96286e020.md)
  - [Sec-CH-DPR](Web-HTTP-Reference-Headers-Sec-CH-DPR--f6b31a380f.md)
  - [Sec-CH-Viewport-Width](Web-HTTP-Reference-Headers-Sec-CH-Viewport-Width--850918502f.md)
- [Accept-CH](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Accept-CH)
- [HTTP Caching: Vary](Web-HTTP-Guides-Caching--c7a858d8c2.md) and [Vary](Web-HTTP-Reference-Headers-Vary--c428ade074.md) header
