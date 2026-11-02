---
title: MDN — Sec-CH-UA-Arch header
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Sec-CH-UA-Arch
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: d7bb17c70ee970719e4bd8fc11563876bed2826899be1f32a789bed96611cc3d
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 272
upstream_status:
- experimental
---

# MDN — Sec-CH-UA-Arch header

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [User-Agent Client Hints API](../web-api/Web-API-User-Agent_Client_Hints_API--06922b6d12.md) · [HTTP caching](Web-HTTP-Guides-Caching--c7a858d8c2.md) · [HTTP Client hints](Web-HTTP-Guides-Client_hints--ad1b5b9ce2.md) · [Vary header](Web-HTTP-Reference-Headers-Vary--c428ade074.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Sec-CH-UA-Arch) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/reference/headers/sec-ch-ua-arch/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/reference/headers/sec-ch-ua-arch/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `http-header`
- browser-compat: `http.headers.Sec-CH-UA-Arch`

## Reference text

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Sec-CH-UA-Arch)*[secure context required]*

The HTTP **`Sec-CH-UA-Arch`** [request header](https://developer.mozilla.org/en-US/docs/Glossary/request%20header) is a [user agent client hint](Web-HTTP-Guides-Client_hints--ad1b5b9ce2.md) which contains the user-agent's underlying CPU architecture, such as ARM or x86.

This might be used by a server, for example, to select and offer the correct binary format of an executable for a user to download.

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
      <td>Yes (<code>Sec-</code> prefix)</td>
    </tr>
  </tbody>
</table>

## Syntax

```http
Sec-CH-UA-Arch: <arch>
```

### Directives

- `<arch>`
  - : A string indicating the underlying platform architecture, such as: `"x86"`, `"ARM"`, `"[arm64-v8a, armeabi-v7a, armeabi]"`.

## Examples

### Using Sec-CH-UA-Arch

A server requests the `Sec-CH-UA-Arch` header by including the [Accept-CH](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Accept-CH) in a response to some request from the client, using the name of the desired header as a token:

```http
HTTP/1.1 200 OK
Accept-CH: Sec-CH-UA-Arch
```

The client may choose to provide the hint, and add the `Sec-CH-UA-Arch` header to subsequent requests.
For example, on a Windows X86 based computer, the client might add the header as shown:

```http
GET /my/page HTTP/1.1
Host: example.site

Sec-CH-UA: " Not A;Brand";v="99", "Chromium";v="96", "Google Chrome";v="96"
Sec-CH-UA-Mobile: ?0
Sec-CH-UA-Platform: "Windows"
Sec-CH-UA-Arch: "x86"
```

Note above that the [low entropy headers](Web-HTTP-Guides-Client_hints--ad1b5b9ce2.md) are added to the request even though not specified in the server response.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Sec-CH-UA-Arch)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Sec-CH-UA-Arch)

## See also

- [Client hints](Web-HTTP-Guides-Client_hints--ad1b5b9ce2.md)
- [User-Agent Client Hints API](../web-api/Web-API-User-Agent_Client_Hints_API--06922b6d12.md)
- [Accept-CH](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Accept-CH)
- [HTTP Caching: Vary](Web-HTTP-Guides-Caching--c7a858d8c2.md) and [Vary](Web-HTTP-Reference-Headers-Vary--c428ade074.md) header
- [Improving user privacy and developer experience with User-Agent Client Hints](https://developer.chrome.com/docs/privacy-security/user-agent-client-hints) (developer.chrome.com)
