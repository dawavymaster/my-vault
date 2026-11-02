---
title: MDN — Sec-CH-Device-Memory header
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Sec-CH-Device-Memory
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: d51eb6dd63b2dd9156221d27f4538a066bc0c565263980a6bf623e37b3491d2c
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 315
upstream_status:
- experimental
---

# MDN — Sec-CH-Device-Memory header

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Fingerprinting](../glossary/Glossary-Fingerprinting--9231530397.md) · [HTTP caching](Web-HTTP-Guides-Caching--c7a858d8c2.md) · [HTTP Client hints](Web-HTTP-Guides-Client_hints--ad1b5b9ce2.md) · [Sec-CH-DPR header](Web-HTTP-Reference-Headers-Sec-CH-DPR--f6b31a380f.md) · [Sec-CH-Viewport-Height header](Web-HTTP-Reference-Headers-Sec-CH-Viewport-Height--f6816cec57.md) · [Sec-CH-Viewport-Width header](Web-HTTP-Reference-Headers-Sec-CH-Viewport-Width--850918502f.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Sec-CH-Device-Memory) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/reference/headers/sec-ch-device-memory/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/reference/headers/sec-ch-device-memory/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `http-header`
- browser-compat: `http.headers.Sec-CH-Device-Memory`

## Reference text

*[secure context required]*[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Sec-CH-Device-Memory)

The HTTP **`Sec-CH-Device-Memory`** [request header](https://developer.mozilla.org/en-US/docs/Glossary/request%20header) is used in [device client hints](Web-HTTP-Guides-Client_hints--ad1b5b9ce2.md) to indicate the approximate amount of available RAM on the client device, in gigabytes.
The header is part of the [Device Memory API](https://developer.mozilla.org/en-US/docs/Web/API/Device%20Memory%20API).

Client hints are accessible only on secure origins.
A server has to opt in to receive the `Sec-CH-Device-Memory` header from the client, by first sending the [Accept-CH](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Accept-CH) response header.
Servers that opt in to the `Sec-CH-Device-Memory` client hint will typically also specify it in the [Vary](Web-HTTP-Reference-Headers-Vary--c428ade074.md) header to inform caches that the server may send different responses based on the header value in a request.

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
Sec-CH-Device-Memory: <number>
```

## Directives

- `<number>`
  - : The approximate amount of device RAM.

    The amount of device RAM can be used as a [fingerprinting](../glossary/Glossary-Fingerprinting--9231530397.md) variable, so values for the header are intentionally coarse to reduce the potential for its misuse.
    Values are only reported in powers of two, and are clamped to an implementation-defined minimum lower value and a maximum upper value.
    These bounds may change over time (see [browser compatibility table](#browser_compatibility)).

    For example, if a browser does not report below `2` or above `32` then the value is one of: `2`, `4`, `8`, `16`, `32`.

## Examples

The server first needs to opt in to receive `Sec-CH-Device-Memory` header by sending the [Accept-CH](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Accept-CH) response header containing `Sec-CH-Device-Memory`:

```http
Accept-CH: Sec-CH-Device-Memory
```

Then on subsequent requests the client might send `Sec-CH-Device-Memory` header back:

```http
Sec-CH-Device-Memory: 1
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Sec-CH-Device-Memory)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Sec-CH-Device-Memory)

## See also

- [Improving user privacy and developer experience with User-Agent Client Hints](https://developer.chrome.com/docs/privacy-security/user-agent-client-hints) (developer.chrome.com)
- [Device Memory API](https://developer.mozilla.org/en-US/docs/Web/API/Device%20Memory%20API)
- [Navigator.deviceMemory](https://developer.mozilla.org/en-US/docs/Web/API/Navigator/deviceMemory)
- [WorkerNavigator.deviceMemory](https://developer.mozilla.org/en-US/docs/Web/API/WorkerNavigator/deviceMemory)
- Device and responsive image client hints
  - [Sec-CH-DPR](Web-HTTP-Reference-Headers-Sec-CH-DPR--f6b31a380f.md)
  - [Sec-CH-Viewport-Height](Web-HTTP-Reference-Headers-Sec-CH-Viewport-Height--f6816cec57.md)
  - [Sec-CH-Viewport-Width](Web-HTTP-Reference-Headers-Sec-CH-Viewport-Width--850918502f.md)
  - [Device-Memory](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Device-Memory) *[deprecated]*
- [Accept-CH](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Accept-CH)
- [HTTP Caching: Vary](Web-HTTP-Guides-Caching--c7a858d8c2.md) and [Vary](Web-HTTP-Reference-Headers-Vary--c428ade074.md)
