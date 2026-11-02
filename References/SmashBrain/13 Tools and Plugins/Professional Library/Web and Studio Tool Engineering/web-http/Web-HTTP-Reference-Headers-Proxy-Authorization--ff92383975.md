---
title: MDN — Proxy-Authorization header
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Proxy-Authorization
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 63a7b7647208093aa5f2d19c21d6588562ddb08d11662ebbec92e520e1d2eecf
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 221
---

# MDN — Proxy-Authorization header

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Base64](../glossary/Glossary-Base64--04edb03913.md) · [HTTP authentication](Web-HTTP-Guides-Authentication--bdf8c0d663.md) · [Authorization header](Web-HTTP-Reference-Headers-Authorization--9c85a2a5e5.md) · [Proxy-Authenticate header](Web-HTTP-Reference-Headers-Proxy-Authenticate--663907fccf.md) · [WWW-Authenticate header](Web-HTTP-Reference-Headers-WWW-Authenticate--9c427f4089.md) · [401 Unauthorized](Web-HTTP-Reference-Status-401--1d4721811e.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Proxy-Authorization) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/reference/headers/proxy-authorization/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/reference/headers/proxy-authorization/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `http-header`
- spec-urls: `https://httpwg.org/specs/rfc9110.html#field.proxy-authorization`

## Reference text

The HTTP **`Proxy-Authorization`** [request header](https://developer.mozilla.org/en-US/docs/Glossary/request%20header) contains the credentials to authenticate a client with a proxy server, typically after the server has responded with a [407 Proxy Authentication Required](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status/407) status with the [Proxy-Authenticate](Web-HTTP-Reference-Headers-Proxy-Authenticate--663907fccf.md) header.

<table class="properties">
  <tbody>
    <tr>
      <th scope="row">Header type</th>
      <td>[Request header](https://developer.mozilla.org/en-US/docs/Glossary/Request%20header)</td>
    </tr>
    <tr>
      <th scope="row">[Forbidden request header](https://developer.mozilla.org/en-US/docs/Glossary/Forbidden%20request%20header)</th>
      <td>Yes</td>
    </tr>
  </tbody>
</table>

## Syntax

```http
Proxy-Authorization: <auth-scheme> <credentials>
```

## Directives

- `<auth-scheme>`
  - : A case-insensitive token indicating the [Authentication scheme](Web-HTTP-Guides-Authentication--bdf8c0d663.md) used.
    Some of the more common types are [`Basic`](Web-HTTP-Guides-Authentication--bdf8c0d663.md), `Digest`, `Negotiate` and `AWS4-HMAC-SHA256`.
    IANA maintains a [list of authentication schemes](https://www.iana.org/assignments/http-authschemes), but there are other schemes offered by host services.
- `<credentials>`
  - : Credentials use for the authentication scheme.
    Generally, you will need to check the relevant specifications for the format.

> [!NOTE]
> See [Authorization](Web-HTTP-Reference-Headers-Authorization--9c85a2a5e5.md) for more details.

## Examples

### Basic authentication

In `Basic` auth, credentials are sent in the format `<username>:<password>` (for example, `aladdin:opensesame`).
The resulting string is then [base64](../glossary/Glossary-Base64--04edb03913.md) encoded (`YWxhZGRpbjpvcGVuc2VzYW1l`).

```http
Proxy-Authorization: Basic YWxhZGRpbjpvcGVuc2VzYW1l
```

> [!WARNING]
> Base64 encoding is reversible, and therefore offers no cryptographic security.
> This method can be considered equivalent to sending the credentials in clear text.
> [HTTPS](https://developer.mozilla.org/en-US/docs/Glossary/HTTPS) is always recommended when using authentication, but is even more so when using `Basic` authentication.

### Bearer authentication (auth token)

```http
Proxy-Authorization: Bearer kNTktNTA1My00YzLT1234
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Proxy-Authorization)

## See also

- [HTTP authentication](Web-HTTP-Guides-Authentication--bdf8c0d663.md)
- [Proxy-Authenticate](Web-HTTP-Reference-Headers-Proxy-Authenticate--663907fccf.md)
- [WWW-Authenticate](Web-HTTP-Reference-Headers-WWW-Authenticate--9c427f4089.md)
- [Authorization](Web-HTTP-Reference-Headers-Authorization--9c85a2a5e5.md)
- [401](Web-HTTP-Reference-Status-401--1d4721811e.md), [403](Web-HTTP-Reference-Status-403--dd923126a6.md), [407](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status/407)
