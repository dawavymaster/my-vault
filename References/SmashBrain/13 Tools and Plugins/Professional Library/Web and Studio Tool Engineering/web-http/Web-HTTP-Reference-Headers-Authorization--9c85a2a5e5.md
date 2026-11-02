---
title: MDN — Authorization header
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Authorization
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 4265dd3afec6a66b0c0b2f127be97d6e20d1caf7fd019f4616e14bab31e1ee1f
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 753
---

# MDN — Authorization header

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Base64](../glossary/Glossary-Base64--04edb03913.md) · [HTTP authentication](Web-HTTP-Guides-Authentication--bdf8c0d663.md) · [Proxy-Authenticate header](Web-HTTP-Reference-Headers-Proxy-Authenticate--663907fccf.md) · [Proxy-Authorization header](Web-HTTP-Reference-Headers-Proxy-Authorization--ff92383975.md) · [WWW-Authenticate header](Web-HTTP-Reference-Headers-WWW-Authenticate--9c427f4089.md) · [401 Unauthorized](Web-HTTP-Reference-Status-401--1d4721811e.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Authorization) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/reference/headers/authorization/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/reference/headers/authorization/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `http-header`
- browser-compat: `http.headers.Authorization`

## Reference text

The HTTP **`Authorization`** [request header](https://developer.mozilla.org/en-US/docs/Glossary/request%20header) can be used to provide credentials that authenticate a user agent with a server, allowing access to protected resources.

The `Authorization` header is usually, but not always, sent after the user agent first attempts to request a protected resource without credentials.
The server responds with a [401 Unauthorized](Web-HTTP-Reference-Status-401--1d4721811e.md) message that includes at least one [WWW-Authenticate](Web-HTTP-Reference-Headers-WWW-Authenticate--9c427f4089.md) header.
This header indicates the authentication schemes that can be used to access the resource and any additional information needed by the client to use them.
The user-agent should select the most secure authentication scheme that it supports from those offered, prompt the user for their credentials, and then re-request the resource with the encoded credentials in the `Authorization` header.

This header is stripped from cross-origin redirects.

> [!NOTE]
> This header is part of the [General HTTP authentication framework](Web-HTTP-Guides-Authentication--bdf8c0d663.md).
> It can be used with a number of [authentication schemes](Web-HTTP-Guides-Authentication--bdf8c0d663.md).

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
Authorization: <auth-scheme> <authorization-parameters>

// Basic authentication
Authorization: Basic <credentials>

// Digest authentication
Authorization: Digest username=<username>,
    realm="<realm>",
    uri="<url>",
    algorithm=<algorithm>,
    nonce="<nonce>",
    nc=<nc>,
    cnonce="<cnonce>",
    qop=<qop>,
    response="<response>",
    opaque="<opaque>"
```

## Directives

- `<auth-scheme>`
  - : The [Authentication scheme](Web-HTTP-Guides-Authentication--bdf8c0d663.md) that defines how the credentials are encoded.
    Some of the more common types are (case-insensitive): [`Basic`](Web-HTTP-Guides-Authentication--bdf8c0d663.md), `Digest`, `Negotiate` and `AWS4-HMAC-SHA256`.

    > [!NOTE]
    > For more information/options see [HTTP Authentication > Authentication schemes](Web-HTTP-Guides-Authentication--bdf8c0d663.md)

Other than `<auth-scheme>`, the remaining directives are specific to each [authentication scheme](Web-HTTP-Guides-Authentication--bdf8c0d663.md).
Generally, you will need to check the relevant specifications for these (keys for a small subset of schemes are listed below).

### Basic authentication

- `<credentials>`
  - : The credentials, encoded according to the specified scheme.

    > [!NOTE]
    > For information about the encoding algorithm, see the examples: below, in [WWW-Authenticate](Web-HTTP-Reference-Headers-WWW-Authenticate--9c427f4089.md), in [HTTP Authentication](Web-HTTP-Guides-Authentication--bdf8c0d663.md), and in the relevant specifications.

### Digest authentication

- `<response>`
  - : A string of the hex digits that proves that the user knows a password.
    The algorithm encodes the username and password, realm, cnonce, qop, nc, and so on.
    It is described in detail in the specification.
- `username`
  - : A quoted string containing user's name for the specified `realm` in either plain text or the hash code in hexadecimal notation.
    If the name contains characters that aren't allowed in the field, then `username*` can be used instead (not "as well").
- `username*`
  - : The user's name formatted using an extended notation defined in RFC5987.
    This should be used only if the name can't be encoded in `username` and if `userhash` is set `"false"`.
- `uri`
  - : The _Effective Request URI_. See the specification for more information.
- `realm`
  - : Realm of the requested username/password (again, should match the value in the corresponding [WWW-Authenticate](Web-HTTP-Reference-Headers-WWW-Authenticate--9c427f4089.md) response for the resource being requested).
- `opaque`
  - : The value in the corresponding [WWW-Authenticate](Web-HTTP-Reference-Headers-WWW-Authenticate--9c427f4089.md) response for the resource being requested.
- `algorithm`
  - : The algorithm used to calculate the digest. Must be a supported algorithm from the [WWW-Authenticate](Web-HTTP-Reference-Headers-WWW-Authenticate--9c427f4089.md) response for the resource being requested.
- `qop`
  - : A token indicating the _quality of protection_ applied to the message.
    Must match the one value in the set specified in the [WWW-Authenticate](Web-HTTP-Reference-Headers-WWW-Authenticate--9c427f4089.md) response for the resource being requested.
    - `"auth"`: Authentication
    - `"auth-int"`: Authentication with integrity protection
- `cnonce`
  - : A quoted [ASCII](https://developer.mozilla.org/en-US/docs/Glossary/ASCII)-only string value provided by the client.
    This is used by both the client and server to provide mutual authentication, provide some message integrity protection, and avoid "chosen plaintext
    attacks".
    See the specification for additional information.
- `nc`
  - : Nonce count. The hexadecimal count of requests in which the client has sent the current `cnonce` value (including the current request).
    The server can use duplicate `nc` values to recognize replay requests.
- `userhash` *[optional]*
  - : `"true"` if the username has been hashed. `"false"` by default.

## Examples

### Basic authentication

For `Basic` authentication, the credentials are constructed by first combining the username and the password with a colon (e.g., `aladdin:opensesame`), and then by encoding the resulting string in [`base64`](../glossary/Glossary-Base64--04edb03913.md) (e.g., `YWxhZGRpbjpvcGVuc2VzYW1l`).

```http
Authorization: Basic YWxhZGRpbjpvcGVuc2VzYW1l
```

> [!WARNING]
> [Base64](../glossary/Glossary-Base64--04edb03913.md)-encoding can easily be reversed to obtain the original name and password, so `Basic` authentication offers no cryptographic security.
> [HTTPS](https://developer.mozilla.org/en-US/docs/Glossary/HTTPS) is always recommended when using authentication, but is even more so when using `Basic` authentication.

See also [HTTP authentication](Web-HTTP-Guides-Authentication--bdf8c0d663.md) for examples on how to configure Apache or Nginx servers to password protect your site with HTTP basic authentication.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Authorization)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Authorization)

## See also

- [HTTP authentication](Web-HTTP-Guides-Authentication--bdf8c0d663.md)
- [WWW-Authenticate](Web-HTTP-Reference-Headers-WWW-Authenticate--9c427f4089.md)
- [Proxy-Authorization](Web-HTTP-Reference-Headers-Proxy-Authorization--ff92383975.md)
- [Proxy-Authenticate](Web-HTTP-Reference-Headers-Proxy-Authenticate--663907fccf.md)
- [401](Web-HTTP-Reference-Status-401--1d4721811e.md), [403](Web-HTTP-Reference-Status-403--dd923126a6.md), [407](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status/407)
