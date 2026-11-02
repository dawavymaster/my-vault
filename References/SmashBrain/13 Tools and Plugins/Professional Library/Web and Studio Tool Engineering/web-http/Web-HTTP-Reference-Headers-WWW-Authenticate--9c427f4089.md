---
title: MDN — WWW-Authenticate header
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/WWW-Authenticate
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 2b151eb7d024abf13883caa0ed6e540f094c9875934394b83c516daf7ef9e00b
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 1527
---

# MDN — WWW-Authenticate header

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Base64](../glossary/Glossary-Base64--04edb03913.md) · [HTTP authentication](Web-HTTP-Guides-Authentication--bdf8c0d663.md) · [Authorization header](Web-HTTP-Reference-Headers-Authorization--9c85a2a5e5.md) · [Proxy-Authenticate header](Web-HTTP-Reference-Headers-Proxy-Authenticate--663907fccf.md) · [Proxy-Authorization header](Web-HTTP-Reference-Headers-Proxy-Authorization--ff92383975.md) · [401 Unauthorized](Web-HTTP-Reference-Status-401--1d4721811e.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/WWW-Authenticate) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/reference/headers/www-authenticate/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/reference/headers/www-authenticate/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `http-header`
- browser-compat: `http.headers.WWW-Authenticate`

## Reference text

The HTTP **`WWW-Authenticate`** [response header](https://developer.mozilla.org/en-US/docs/Glossary/response%20header) advertises the [HTTP authentication](Web-HTTP-Guides-Authentication--bdf8c0d663.md) methods (or [challenges](https://developer.mozilla.org/en-US/docs/Glossary/challenge)) that might be used to gain access to a specific resource.

This header is part of the [General HTTP authentication framework](Web-HTTP-Guides-Authentication--bdf8c0d663.md), which can be used with a number of [authentication schemes](Web-HTTP-Guides-Authentication--bdf8c0d663.md).
Each challenge identifies a scheme supported by the server and additional parameters that are defined for that scheme type.

A server using [HTTP authentication](Web-HTTP-Guides-Authentication--bdf8c0d663.md) will respond with a [401 Unauthorized](Web-HTTP-Reference-Status-401--1d4721811e.md) response to a request for a protected resource.
This response must include at least one `WWW-Authenticate` header and at least one challenge to indicate what authentication schemes can be used to access the resource and any additional data that each particular scheme needs.

Multiple challenges are allowed in one `WWW-Authenticate` header, and multiple `WWW-Authenticate` headers are allowed in one response.
A server may also include the `WWW-Authenticate` header in other response messages to indicate that supplying credentials might affect the response.

After receiving the `WWW-Authenticate` header, a client will typically prompt the user for credentials, and then re-request the resource.
This new request uses the [Authorization](Web-HTTP-Reference-Headers-Authorization--9c85a2a5e5.md) header to supply the credentials to the server, encoded appropriately for the selected authentication method.
The client is expected to select the most secure of the challenges it understands (note that in some cases the "most secure" method is debatable).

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
WWW-Authenticate: <challenge>
```

Where a `<challenge>` is comprised of an `<auth-scheme>`, followed by an optional `<token68>` or a comma-separated list of `<auth-params>`:

```plain
challenge = <auth-scheme> <auth-param>, …, <auth-paramN>
challenge = <auth-scheme> <token68>
```

For example:

```http
WWW-Authenticate: <auth-scheme>
WWW-Authenticate: <auth-scheme> token68
WWW-Authenticate: <auth-scheme> auth-param1=param-token1
WWW-Authenticate: <auth-scheme> auth-param1=param-token1, …, auth-paramN=param-tokenN
```

The presence of a `token68` or authentication parameters depends on the selected `<auth-scheme>`.
For example, [Basic authentication](Web-HTTP-Guides-Authentication--bdf8c0d663.md) requires a `<realm>`, and allows for optional use of `charset` key, but does not support a `token68`:

```http
WWW-Authenticate: Basic realm="Dev", charset="UTF-8"
```

Multiple challenges can be sent in a comma-separated list

```http
WWW-Authenticate: <challenge>, …, <challengeN>
```

Multiple headers can also be sent in a single response:

```http
WWW-Authenticate: <challenge>
WWW-Authenticate: <challengeN>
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
    The token68 alternative to auth-param lists is supported for consistency with legacy authentication schemes.

Generally, you will need to check the relevant specifications for the authentication parameters needed for each `<auth-scheme>`.
The following sections describe token and auth parameters for some common auth schemes.

### Basic authentication directives

- `<realm>`
  - : A `<realm>` as [described above](#realm).
    Note that the realm is mandatory for `Basic` authentication.
- `charset="UTF-8"` *[optional]*
  - : Tells the client the server's preferred encoding scheme when submitting a username and password.
    The only allowed value is the case-insensitive string `UTF-8`.
    This does not relate to the encoding of the realm string.

### Digest authentication directives

- `<realm>` *[optional]*
  - : A `<realm>` as [described above](#realm) indicating which username/password to use.
    Minimally should include the host name, but might indicate the users or group that have access.
- `domain` *[optional]*
  - : A quoted, space-separated list of URI prefixes that define all the locations where the authentication information may be used.
    If this key is not specified then the authentication information may be used anywhere on the web root.
- `nonce`
  - : A server-specified quoted string that the server can use to control the lifetime in which particular credentials will be considered valid.
    This must be uniquely generated each time a 401 response is made, and may be regenerated more often (for example, allowing a digest to be used only once).
    The specification contains advice on possible algorithms for generating this value.
    The [nonce](https://developer.mozilla.org/en-US/docs/Glossary/Nonce) value is opaque to the client.
- `opaque`
  - : A server-specified quoted string that should be returned unchanged in the [Authorization](Web-HTTP-Reference-Headers-Authorization--9c85a2a5e5.md).
    This is opaque to the client. The server is recommended to include Base64 or hexadecimal data.
- `stale` *[optional]*
  - : A case-insensitive flag indicating that the previous request from the client was rejected because the `nonce` used is too old (stale).
    If this is `true` the request can be retried using the same username/password encrypted using the new `nonce`.
    If it is any other value then the username/password are invalid and must be re-requested from the user.
- `algorithm` *[optional]*
  - : A string indicating the algorithm used to produce a digest.
    Valid non-session values are: `MD5` (default if `algorithm` not specified), `SHA-256`, `SHA-512`.
    Valid session values are: `MD5-sess`, `SHA-256-sess`, `SHA-512-sess`.
- `qop`
  - : Quoted string indicating the quality of protection supported by the server. This must be supplied, and unrecognized options must be ignored.
    - `"auth"`: Authentication
    - `"auth-int"`: Authentication with integrity protection
- `charset="UTF-8"` *[optional]*
  - : Tells the client the server's preferred encoding scheme when submitting a username and password.
    The only allowed value is the case-insensitive string "UTF-8".
- `userhash` *[optional]*
  - : A server may specify `"true"` to indicate that it supports username hashing (default is `"false"`)

### HTTP Origin-Bound Authentication (HOBA)

- `<challenge>`
  - : A set of pairs in the format of `<len>:<value>` concatenated together to be given to a client.
    The challenge is made of up a nonce, algorithm, origin, realm, key identifier, and the challenge.
- `<max-age>`
  - : The number of seconds from the time the HTTP response is emitted for which responses to this challenge can be accepted.
- `<realm>` *[optional]*
  - : As above in the [directives](#directives) section.

## Examples

### Issuing multiple authentication challenges

Multiple challenges may be specified in a single response header:

```http
HTTP/1.1 401 Unauthorized
WWW-Authenticate: challenge1, …, challengeN
```

Multiple challenges can be sent in separate `WWW-Authenticate` headers in the same response:

```http
HTTP/1.1 401 Unauthorized
WWW-Authenticate: challenge1
WWW-Authenticate: challengeN
```

### Basic authentication

A server that only supports basic authentication might have a `WWW-Authenticate` response header which looks like this:

```http
HTTP/1.1 401 Unauthorized
WWW-Authenticate: Basic realm="Staging server", charset="UTF-8"
```

A user-agent receiving this header would first prompt the user for their username and password, and then re-request the resource with the encoded credentials in the `Authorization` header.
The `Authorization` header might look like this:

```http
Authorization: Basic YWxhZGRpbjpvcGVuc2VzYW1l
```

For `Basic` authentication, the credentials are constructed by first combining the username and the password with a colon (`aladdin:opensesame`), and then by encoding the resulting string in [`base64`](../glossary/Glossary-Base64--04edb03913.md) (`YWxhZGRpbjpvcGVuc2VzYW1l`).

> [!NOTE]
> See also [HTTP authentication](Web-HTTP-Guides-Authentication--bdf8c0d663.md) for examples on how to configure Apache or Nginx servers to password protect your site with HTTP basic authentication.

### Digest authentication with SHA-256 and MD5

> [!NOTE]
> This example is taken from [RFC 7616](https://www.rfc-editor.org/rfc/rfc7616.html) "HTTP Digest Access Authentication" (other examples in the specification show the use of `SHA-512`, `charset`, and `userhash`).

The client attempts to access a document at URI `http://www.example.org/dir/index.html` that is protected via digest authentication.
The username for this document is "Mufasa" and the password is "Circle of Life" (note the single space between each of the words).

The first time the client requests the document, no [Authorization](Web-HTTP-Reference-Headers-Authorization--9c85a2a5e5.md) header field is sent.
Here the server responds with an HTTP 401 message that includes a challenge for each digest algorithm it supports, in its order of preference (`SHA256` and then `MD5`)

```http
HTTP/1.1 401 Unauthorized
WWW-Authenticate: Digest
    realm="http-auth@example.org",
    qop="auth, auth-int",
    algorithm=SHA-256,
    nonce="7ypf/xlj9XXwfDPEoM4URrv/xwf94BcCAzFZH4GiTo0v",
    opaque="FQhe/qaU925kfnzjCev0ciny7QMkPqMAFRtzCUYo5tdS"
WWW-Authenticate: Digest
    realm="http-auth@example.org",
    qop="auth, auth-int",
    algorithm=MD5,
    nonce="7ypf/xlj9XXwfDPEoM4URrv/xwf94BcCAzFZH4GiTo0v",
    opaque="FQhe/qaU925kfnzjCev0ciny7QMkPqMAFRtzCUYo5tdS"
```

The client prompts the user for their username and password, and then responds with a new request that encodes the credentials in the [Authorization](Web-HTTP-Reference-Headers-Authorization--9c85a2a5e5.md) header field.
If the client chose the MD5 digest the [Authorization](Web-HTTP-Reference-Headers-Authorization--9c85a2a5e5.md) header field might look as shown below:

```http
Authorization: Digest username="Mufasa",
    realm="http-auth@example.org",
    uri="/dir/index.html",
    algorithm=MD5,
    nonce="7ypf/xlj9XXwfDPEoM4URrv/xwf94BcCAzFZH4GiTo0v",
    nc=00000001,
    cnonce="f2/wE4q74E6zIJEtWaHKaf5wv/H5QzzpXusqGemxURZJ",
    qop=auth,
    response="8ca523f5e9506fed4657c9700eebdbec",
    opaque="FQhe/qaU925kfnzjCev0ciny7QMkPqMAFRtzCUYo5tdS"
```

If the client chose the SHA-256 digest the [Authorization](Web-HTTP-Reference-Headers-Authorization--9c85a2a5e5.md) header field might look as shown below:

```http
Authorization: Digest username="Mufasa",
    realm="http-auth@example.org",
    uri="/dir/index.html",
    algorithm=SHA-256,
    nonce="7ypf/xlj9XXwfDPEoM4URrv/xwf94BcCAzFZH4GiTo0v",
    nc=00000001,
    cnonce="f2/wE4q74E6zIJEtWaHKaf5wv/H5QzzpXusqGemxURZJ",
    qop=auth,
    response="753927fa0e85d155564e2e272a28d1802ca10daf449
        6794697cf8db5856cb6c1",
    opaque="FQhe/qaU925kfnzjCev0ciny7QMkPqMAFRtzCUYo5tdS"
```

### HOBA Authentication

A server that supports HOBA authentication might have a `WWW-Authenticate` response header which looks like this:

```http
HTTP/1.1 401 Unauthorized
WWW-Authenticate: HOBA max-age="180", challenge="16:MTEyMzEyMzEyMw==1:028:https://www.example.com:8080:3:MTI48:NjgxNDdjOTctNDYxYi00MzEwLWJlOWItNGM3MDcyMzdhYjUz"
```

The to-be-signed blob challenge is made from these parts: `www.example.com` using port 8080, the nonce is `1123123123`, the algorithm for signing is RSA-SHA256, the key identifier is `123`, and finally the challenge is `68147c97-461b-4310-be9b-4c707237ab53`.

A client would receive this header, extract the challenge, sign it with their private key that corresponds to key identifier 123 in our example using RSA-SHA256, and then send the result in the `Authorization` header as a dot-separated key id, challenge, nonce, and signature.

```http
Authorization: 123.16:MTEyMzEyMzEyMw==1:028:https://www.example.com:8080:3:MTI48:NjgxNDdjOTctNDYxYi00MzEwLWJlOWItNGM3MDcyMzdhYjUz.1123123123.<signature-of-challenge>
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/WWW-Authenticate)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/WWW-Authenticate)

## See also

- [HTTP authentication](Web-HTTP-Guides-Authentication--bdf8c0d663.md)
- [Authorization](Web-HTTP-Reference-Headers-Authorization--9c85a2a5e5.md)
- [Proxy-Authorization](Web-HTTP-Reference-Headers-Proxy-Authorization--ff92383975.md)
- [Proxy-Authenticate](Web-HTTP-Reference-Headers-Proxy-Authenticate--663907fccf.md)
- [401](Web-HTTP-Reference-Status-401--1d4721811e.md), [403](Web-HTTP-Reference-Status-403--dd923126a6.md), [407](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status/407)
