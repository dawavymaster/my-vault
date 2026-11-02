---
title: MDN — Proxy-Authenticate header
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Proxy-Authenticate
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 1291fd6722c26bc221e14e3cb97c9d9aa6a0e9810187f15140478dc3b5bd8ed9
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 425
---

# MDN — Proxy-Authenticate header

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Base64](../glossary/Glossary-Base64--04edb03913.md) · [HTTP authentication](Web-HTTP-Guides-Authentication--bdf8c0d663.md) · [Authorization header](Web-HTTP-Reference-Headers-Authorization--9c85a2a5e5.md) · [Proxy-Authorization header](Web-HTTP-Reference-Headers-Proxy-Authorization--ff92383975.md) · [WWW-Authenticate header](Web-HTTP-Reference-Headers-WWW-Authenticate--9c427f4089.md) · [401 Unauthorized](Web-HTTP-Reference-Status-401--1d4721811e.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Proxy-Authenticate) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/reference/headers/proxy-authenticate/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/reference/headers/proxy-authenticate/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `http-header`
- browser-compat: `http.headers.Proxy-Authenticate`

## Reference text

The HTTP **`Proxy-Authenticate`** [response header](https://developer.mozilla.org/en-US/docs/Glossary/response%20header) defines the [authentication](Web-HTTP-Guides-Authentication--bdf8c0d663.md) method (or [challenge](https://developer.mozilla.org/en-US/docs/Glossary/Challenge)) that should be used to gain access to a resource behind a [proxy server](https://developer.mozilla.org/en-US/docs/Glossary/proxy%20server).
It is sent in a [407 Proxy Authentication Required](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status/407) response so a client can identify itself to a proxy that requires authentication.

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
Proxy-Authenticate: <challenge>, …
```

The value is a comma-separated list of challenges, where a `<challenge>` is comprised of an `<auth-scheme>`, followed by an optional `<token68>` or a comma-separated list of `<auth-params>`:

```plain
challenge = <auth-scheme> <auth-param>, …, <auth-paramN>
challenge = <auth-scheme> <token68>
```

For example:

```http
Proxy-Authenticate: <auth-scheme>
Proxy-Authenticate: <auth-scheme> token68
Proxy-Authenticate: <auth-scheme> auth-param1=param-token1
Proxy-Authenticate: <auth-scheme> auth-param1=param-token1, …, auth-paramN=param-tokenN
```

The presence of a `token68` or authentication parameters depends on the selected `<auth-scheme>`.
For example, [Basic authentication](Web-HTTP-Guides-Authentication--bdf8c0d663.md) requires a `<realm>`, and allows for optional use of `charset` key, but does not support a `token68`:

```http
Proxy-Authenticate: Basic realm="Dev", charset="UTF-8"
```

## Directives

- `<auth-scheme>`
  - : A case-insensitive token indicating the [Authentication scheme](Web-HTTP-Guides-Authentication--bdf8c0d663.md) used.
    Some of the more common types are [`Basic`](Web-HTTP-Guides-Authentication--bdf8c0d663.md), `Digest`, `Negotiate` and `AWS4-HMAC-SHA256`.
    IANA maintains a [list of authentication schemes](https://www.iana.org/assignments/http-authschemes), but there are other schemes offered by host services.
- `<auth-param>` *[optional]*
  - : An authentication parameter whose format depends on the `<auth-scheme>`.
    `<realm>` is described below as it's a common authentication parameter among many auth schemes.
    - `<realm>` *[optional]*
      - : The string `realm` followed by `=` and a quoted string describing a protected area, for example `realm="staging environment"`.
        A realm allows a server to partition the areas it protects (if supported by a scheme that allows such partitioning).
        Some clients show this value to the user to inform them about which particular credentials are required — though most browsers stopped doing so to counter phishing.
        The only reliably supported character set for this value is `us-ascii`.
        If no realm is specified, clients often display a formatted hostname instead.
- `<token68>` *[optional]*
  - : A token that may be useful for some schemes.
    The token allows the 66 unreserved URI characters plus a few others.
    It can hold a [base64](../glossary/Glossary-Base64--04edb03913.md), base64url, base32, or base16 (hex) encoding, with or without padding, but excluding whitespace.
    The `token68` alternative to auth-param lists is supported for consistency with legacy authentication schemes.

Generally, you will need to check the relevant specifications for the authentication parameters needed for each `<auth-scheme>`.

> [!NOTE]
> See [WWW-Authenticate](Web-HTTP-Reference-Headers-WWW-Authenticate--9c427f4089.md) for more details on authentication parameters.

## Examples

### Proxy-Authenticate Basic auth

The following response indicates a Basic auth scheme is required with a realm:

```http
Proxy-Authenticate: Basic realm="Staging server"
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Proxy-Authenticate)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Proxy-Authenticate)

## See also

- [WWW-Authenticate](Web-HTTP-Reference-Headers-WWW-Authenticate--9c427f4089.md)
- [HTTP authentication](Web-HTTP-Guides-Authentication--bdf8c0d663.md)
- [Authorization](Web-HTTP-Reference-Headers-Authorization--9c85a2a5e5.md), [Proxy-Authorization](Web-HTTP-Reference-Headers-Proxy-Authorization--ff92383975.md)
- [401](Web-HTTP-Reference-Status-401--1d4721811e.md), [403](Web-HTTP-Reference-Status-403--dd923126a6.md), [407](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status/407)
