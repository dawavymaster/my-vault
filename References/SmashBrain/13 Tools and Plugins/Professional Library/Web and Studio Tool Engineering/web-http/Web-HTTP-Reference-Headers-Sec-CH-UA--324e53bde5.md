---
title: MDN — Sec-CH-UA header
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Sec-CH-UA
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: eb1c42bb12d1cbdb2999d8517d04cf83a986e85ff4e63948c1801838507a0914
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 504
upstream_status:
- experimental
---

# MDN — Sec-CH-UA header

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [User-Agent Client Hints API](../web-api/Web-API-User-Agent_Client_Hints_API--06922b6d12.md) · [HTTP caching](Web-HTTP-Guides-Caching--c7a858d8c2.md) · [HTTP Client hints](Web-HTTP-Guides-Client_hints--ad1b5b9ce2.md) · [Sec-CH-UA-Full-Version-List header](Web-HTTP-Reference-Headers-Sec-CH-UA-Full-Version-List--59a454b53e.md) · [Vary header](Web-HTTP-Reference-Headers-Vary--c428ade074.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Sec-CH-UA) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/reference/headers/sec-ch-ua/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/reference/headers/sec-ch-ua/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `http-header`
- browser-compat: `http.headers.Sec-CH-UA`

## Reference text

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Sec-CH-UA)*[secure context required]*

The HTTP **`Sec-CH-UA`** [request header](https://developer.mozilla.org/en-US/docs/Glossary/request%20header) is a [user agent client hint](Web-HTTP-Guides-Client_hints--ad1b5b9ce2.md) which provides the user-agent's branding and significant version information.

The `Sec-CH-UA` header provides the brand and significant version for each brand associated with the browser in a comma-separated list.
The header therefore allows the server to customize its response based on both shared brands and on particular customizations in their respective versions.

`Sec-CH-UA` is a [low entropy hint](Web-HTTP-Guides-Client_hints--ad1b5b9ce2.md).
Unless blocked by a user agent permission policy, it is sent by default, without the server opting in by sending [Accept-CH](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Accept-CH).

The header may include "fake" brands in any position and with any name.
This is a feature designed to prevent servers from rejecting unknown user agents outright, forcing user agents to lie about their brand identity.

> [!NOTE]
> The [Sec-CH-UA-Full-Version-List](Web-HTTP-Reference-Headers-Sec-CH-UA-Full-Version-List--59a454b53e.md) header is the same as `Sec-CH-UA`, but includes the full version number rather than the significant version number for each brand.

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
Sec-CH-UA: "<brand>";v="<significant version>", …
```

The value is a comma separated list of brands in the user agent brand list, and their associated significant version number.

### Directives

- `<brand>`
  - : A brand associated with the user agent, like "Chromium", "Google Chrome", or an intentionally incorrect brand like `"Not A;Brand"`.
- `<significant version>`
  - : The "marketing" version number associated with distinguishable web-exposed features.

## Description

A brand is a commercial name for the user agent like: Chromium, Opera, Google Chrome, Microsoft Edge, Firefox, and Safari.
A user agent might have several associated brands.
For example, Opera, Chrome, and Edge are all based on Chromium, and will provide both brands in the `Sec-CH-UA` header.

The _significant version_ is the "marketing" version identifier that is used to distinguish between major releases of the brand.
For example a Chromium build with _full version number_ "96.0.4664.45" has a significant version number of "96".

## Examples

### Different Sec-CH-UA brands

`Sec-CH-UA` is a [low entropy hint](Web-HTTP-Guides-Client_hints--ad1b5b9ce2.md).
Unless explicitly blocked by a user agent policy, it will be sent in all requests (without the server having to opt in by sending [Accept-CH](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Accept-CH)).

Strings from Chromium, Chrome, Edge, and Opera desktop browsers are shown below.
Note that they all share the "Chromium" brand, but have an additional brand indicating their origin.
They also have an intentionally incorrect brand string, which may appear in any position and have different text.

```http
Sec-CH-UA: "(Not(A:Brand";v="8", "Chromium";v="98"
```

```http
Sec-CH-UA: " Not A;Brand";v="99", "Chromium";v="96", "Google Chrome";v="96"
```

```http
Sec-CH-UA: " Not A;Brand";v="99", "Chromium";v="96", "Microsoft Edge";v="96"
```

```http
Sec-CH-UA: "Opera";v="81", " Not;A Brand";v="99", "Chromium";v="95"
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Sec-CH-UA)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Sec-CH-UA)

## See also

- [Client hints](Web-HTTP-Guides-Client_hints--ad1b5b9ce2.md)
- [User-Agent Client Hints API](../web-api/Web-API-User-Agent_Client_Hints_API--06922b6d12.md)
- [Accept-CH](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Accept-CH)
- [HTTP Caching: Vary](Web-HTTP-Guides-Caching--c7a858d8c2.md) and [Vary](Web-HTTP-Reference-Headers-Vary--c428ade074.md)
- [Improving user privacy and developer experience with User-Agent Client Hints](https://developer.chrome.com/docs/privacy-security/user-agent-client-hints) (developer.chrome.com)
