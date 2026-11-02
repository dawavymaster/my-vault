---
title: MDN — Set-Cookie header
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Set-Cookie
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: eb6d8f2ec0be81745c75f4d0fa0a768ffb989b9d30aecf14c0c007c5a0b1f58a
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 2004
---

# MDN — Set-Cookie header

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Cross-site request forgery (CSRF)](../glossary/Glossary-CSRF--b408b798ab.md) · [Percent-encoding](../glossary/Glossary-Percent-encoding--d7022a533d.md) · [Safe (HTTP Methods)](../glossary/Glossary-Safe-HTTP--2a462c8c22.md) · [Site](../glossary/Glossary-Site--1851054942.md) · [Cookie Store API](../web-api/Web-API-Cookie_Store_API--9f8cdf11b8.md) · [Document: cookie property](../web-api/Web-API-Document-cookie--d7837dab31.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Set-Cookie) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/reference/headers/set-cookie/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/reference/headers/set-cookie/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `http-header`
- browser-compat: `http.headers.Set-Cookie`

## Reference text

The HTTP **`Set-Cookie`** [response header](https://developer.mozilla.org/en-US/docs/Glossary/response%20header) is used to send a cookie from the server to the user agent, so that the user agent can send it back to the server later.
To send multiple cookies, multiple `Set-Cookie` headers should be sent in the same response.

> [!WARNING]
> Browsers block frontend JavaScript code from accessing the `Set-Cookie` header, as required by the Fetch spec, which defines `Set-Cookie` as a [forbidden response header name](https://fetch.spec.whatwg.org/#forbidden-response-header-name) that [must be filtered out](https://fetch.spec.whatwg.org/#ref-for-forbidden-response-header-name%E2%91%A0) from any response exposed to frontend code.
>
> When a [Fetch API](../web-api/Web-API-Fetch_API-Using_Fetch--4d07fe6327.md) or [XMLHttpRequest API](../web-api/Web-API-XMLHttpRequest_API--9fcd726342.md) request [uses CORS](Web-HTTP-Guides-CORS--171fb169f5.md), browsers will ignore `Set-Cookie` headers present in the server's response unless the request includes credentials. Visit [Using the Fetch API - Including credentials](../web-api/Web-API-Fetch_API-Using_Fetch--4d07fe6327.md) and the [XMLHttpRequest article](../web-api/Web-API-XMLHttpRequest_API--9fcd726342.md) to learn how to include credentials.

For more information, see the guide on [Using HTTP cookies](Web-HTTP-Guides-Cookies--2b8b00f01b.md).

<table class="properties">
  <tbody>
    <tr>
      <th scope="row">Header type</th>
      <td>[Response header](https://developer.mozilla.org/en-US/docs/Glossary/Response%20header)</td>
    </tr>
    <tr>
      <th scope="row">[Forbidden request header](https://developer.mozilla.org/en-US/docs/Glossary/Forbidden%20request%20header)</th>
      <td>No</td>
    </tr>
    <tr>
      <th scope="row">[Forbidden response header](https://developer.mozilla.org/en-US/docs/Glossary/Forbidden%20response%20header%20name)</th>
      <td>Yes</td>
    </tr>
  </tbody>
</table>

## Syntax

```http
Set-Cookie: <cookie-name>=<cookie-value>
Set-Cookie: <cookie-name>=<cookie-value>; Domain=<domain-value>
Set-Cookie: <cookie-name>=<cookie-value>; Expires=<date>
Set-Cookie: <cookie-name>=<cookie-value>; HttpOnly
Set-Cookie: <cookie-name>=<cookie-value>; Max-Age=<number>
Set-Cookie: <cookie-name>=<cookie-value>; Partitioned
Set-Cookie: <cookie-name>=<cookie-value>; Path=<path-value>
Set-Cookie: <cookie-name>=<cookie-value>; Secure

Set-Cookie: <cookie-name>=<cookie-value>; SameSite=Strict
Set-Cookie: <cookie-name>=<cookie-value>; SameSite=Lax
Set-Cookie: <cookie-name>=<cookie-value>; SameSite=None; Secure

// Multiple attributes are also possible, for example:
Set-Cookie: <cookie-name>=<cookie-value>; Domain=<domain-value>; Secure; HttpOnly
```

## Attributes

- `<cookie-name>=<cookie-value>`
  - : Defines the cookie name and its value.
    A cookie definition begins with a name-value pair.

    A `<cookie-name>` can contain any US-ASCII characters except for control characters ([ASCII](https://developer.mozilla.org/en-US/docs/Glossary/ASCII) characters 0 up to 31 and ASCII character 127) or separator characters (space, tab and the characters: `( ) < > @ , ; : \ " / [ ] ? = { }`)

    A `<cookie-value>` can optionally be wrapped in double quotes and include any US-ASCII character excluding control characters (ASCII characters 0 up to 31 and ASCII character 127), [Whitespace](https://developer.mozilla.org/en-US/docs/Glossary/Whitespace), double quotes, commas, semicolons, and backslashes.

    **Encoding**: Many implementations perform [percent-encoding](../glossary/Glossary-Percent-encoding--d7022a533d.md) on cookie values. However, this is not required by the RFC specification. The percent-encoding does help to satisfy the requirements of the characters allowed for `<cookie-value>`.

    > [!NOTE]
    > Some cookie names contain prefixes that impose specific restrictions on the cookie's attributes in supporting user-agents. See [Cookie prefixes](#cookie_prefixes) for more information.

- `Domain=<domain-value>` *[optional]*
  - : Defines which hosts the cookie will be sent to.

    Setting the domain makes the cookie available to that domain and all its subdomains.
    If omitted, the cookie is returned only to the host that sent it (i.e., it becomes a "host-only cookie").
    This is more restrictive than setting the host name, as the cookie is not made available to subdomains of the host.

    The value must be the domain of the server that sends the `Set-Cookie` response header, or a parent domain of that server's domain.
    It cannot be a [public suffix](https://publicsuffix.org/) such as `com`, `co.uk`, or `github.io`.
    For example, a response from `api.example.com` can set `Domain=api.example.com` or `Domain=example.com`, but not `Domain=beta.api.example.com`, `Domain=other.example.com`, or `Domain=com`.
    Similarly, a response from `shop.example.co.uk` can set `Domain=shop.example.co.uk` or `Domain=example.co.uk`, but not `Domain=co.uk`, because `co.uk` is a public suffix.
    Cookies that break these rules are ignored.

    Contrary to earlier specifications, leading dots in domain names (`.example.com`) are ignored.

    Multiple host/domain values are _not_ allowed, but if a domain _is_ specified, then subdomains are always included.

- `Expires=<date>` *[optional]*
  - : Indicates the maximum lifetime of the cookie as an HTTP-date timestamp.
    See [Date](Web-HTTP-Reference-Headers-Date--0ffc24cc9e.md) for the required formatting.

    If unspecified, the cookie becomes a **session cookie**.
    A session finishes when the client shuts down, after which
    the session cookie is removed.

    > [!WARNING]
    > Many web browsers have a _session restore_ feature that will save all tabs and restore them the next time the browser is used. Session cookies will also be restored, as if the browser was never closed.

    The `Expires` attribute is set by the server with a value relative to its own internal clock, which may differ from that of the client browser.
    Firefox and Chromium-based browsers internally use an expiry (max-age) value that is adjusted to compensate for clock difference, storing and expiring cookies based on the time intended by the server.
    The adjustment for clock skew is calculated from the value of the [DATE](Web-HTTP-Reference-Headers-Date--0ffc24cc9e.md) header.
    Note that the specification explains how the attribute should be parsed, but does not indicate if/how the value should be corrected by the recipient.

- `HttpOnly` *[optional]*
  - : Forbids JavaScript from accessing the cookie, for example, through the [Document.cookie](../web-api/Web-API-Document-cookie--d7837dab31.md) property.
    Note that a cookie that has been created with `HttpOnly` will still be sent with JavaScript-initiated requests, for example, when calling [XMLHttpRequest.send()](../web-api/Web-API-XMLHttpRequest-send--52f4080449.md) or [fetch()](../web-api/Web-API-Window-fetch--920006feb5.md).
    This mitigates attacks against cross-site scripting ([XSS](https://developer.mozilla.org/en-US/docs/Glossary/Cross-site_scripting)).

- `Max-Age=<number>` *[optional]*
  - : Indicates the number of seconds until the cookie expires. A zero or negative number will expire the cookie immediately. If both `Expires` and `Max-Age` are set, `Max-Age` has precedence.

- `Partitioned` *[optional]*
  - : Indicates that the cookie should be stored using partitioned storage.
    Note that if this is set, the [`Secure` directive](#secure) must also be set.
    See [Cookies Having Independent Partitioned State (CHIPS)](../web-privacy/Web-Privacy-Guides-Third-party_cookies-Partitioned_cookies--e54de5d7ca.md) for more details.

- `Path=<path-value>` *[optional]*
  - : Indicates the path that _must_ exist in the requested URL for the browser to send the `Cookie` header.

    If omitted, this attribute defaults to the path component of the request URL. For example, if a cookie is set by a request to `https://example.com/docs/Web/HTTP/index.html`, the default path would be `/docs/Web/HTTP/`.

    The forward slash (`/`) character is interpreted as a directory separator, and subdirectories are matched as well. For example, for `Path=/docs`,
    - the request paths `/docs`, `/docs/`, `/docs/Web/`, and `/docs/Web/HTTP` will all match.
    - the request paths `/`, `/docsets`, `/fr/docs` will not match.

    > [!NOTE]
    > The `path` attribute lets you control what cookies the browser sends based on the different parts of a site.
    > It is not intended as a security measure, and [does not protect](../web-api/Web-API-Document-cookie--d7837dab31.md) against unauthorized reading of the cookie from a different path.

- `SameSite=<samesite-value>` *[optional]*
  - : Controls whether or not a cookie is sent with cross-site requests: that is, requests originating from a different [site](../glossary/Glossary-Site--1851054942.md), including the scheme, from the site that set the cookie. This provides some protection against certain cross-site attacks, including [cross-site request forgery (CSRF)](../glossary/Glossary-CSRF--b408b798ab.md) attacks.

    The possible attribute values are:
    - `Strict`
      - : Send the cookie only for requests originating from the same [site](../glossary/Glossary-Site--1851054942.md) that set the cookie.

    - `Lax`
      - : Send the cookie only for requests originating from the same [site](../glossary/Glossary-Site--1851054942.md) that set the cookie, and for cross-site requests that meet both of the following criteria:
        - The request is a top-level navigation: this essentially means that the request causes the URL shown in the browser's address bar to change.
          - This would exclude, for example, requests made using the [fetch()](../web-api/Web-API-Window-fetch--920006feb5.md) API, or requests for subresources from [img](../web-html/Web-HTML-Reference-Elements-img--54b84efd38.md) or [script](../web-html/Web-HTML-Reference-Elements-script--95b9671d49.md) elements, or navigations inside [iframe](../web-html/Web-HTML-Reference-Elements-iframe--10294105bd.md) elements.

          - It would include requests made when the user clicks a link in the top-level browsing context from one site to another, or an assignment to [document.location](https://developer.mozilla.org/en-US/docs/Web/API/Document/location), or a [form](../web-html/Web-HTML-Reference-Elements-form--e617bd7006.md) submission.

        - The request uses a [safe](../glossary/Glossary-Safe-HTTP--2a462c8c22.md) method: in particular, this excludes [POST](Web-HTTP-Reference-Methods-POST--c4c52dff3d.md), [PUT](Web-HTTP-Reference-Methods-PUT--e2f7affe00.md), and [DELETE](Web-HTTP-Reference-Methods-DELETE--0dd4053345.md).

        Some browsers use `Lax` as the default value if `SameSite` is not specified: see [Browser compatibility](#browser_compatibility) for details.

        > [!NOTE]
        > When `Lax` is applied as a default, a more permissive version is used. In this more permissive version, cookies are also included in [POST](Web-HTTP-Reference-Methods-POST--c4c52dff3d.md) requests, as long as they were set no more than two minutes before the request was made.

    - `None`
      - : Send the cookie with both cross-site and same-site requests.
        The `Secure` attribute must also be set when using this value.

- `Secure` *[optional]*
  - : Indicates that the cookie is sent to the server only when a request is made with the `https:` scheme (except on localhost), and therefore, is more resistant to [manipulator in the middle (MITM)](../web-security/Web-Security-Attacks-MITM--27dd614a85.md) attacks.

    > [!NOTE]
    > Do not assume that `Secure` prevents all access to sensitive information in cookies (session keys, login details, etc.).
    > Cookies with this attribute can still be read/modified either with access to the client's hard disk or from JavaScript if the `HttpOnly` cookie attribute is not set.
    >
    > Insecure sites (`http:`) cannot set cookies with the `Secure` attribute. The `https:` requirements are ignored when the `Secure` attribute is set by localhost.

## Cookie prefixes

Some cookie names contain prefixes that impose specific restrictions on the cookie's attributes in supporting user-agents. All cookie prefixes start with a double-underscore (`__`) and end in a dash (`-`). The following prefixes are defined:

- **`__Secure-`**: Cookies with names starting with `__Secure-` must be set with the `Secure` attribute by a secure page (HTTPS).
- **`__Host-`**: Cookies with names starting with `__Host-` must be set with the `Secure` attribute by a secure page (HTTPS). In addition, they must not have a `Domain` attribute specified, and the `Path` attribute must be set to `/`. This guarantees that such cookies are only sent to the host that set them, and not to any other host on the domain. It also guarantees that they are set host-wide and cannot be overridden on any path on that host. This combination yields a cookie that is as close as can be to treating the origin as a security boundary.
- **`__Http-`**: Cookies with names starting with `__Http-` must be set with the `Secure` flag by a secure page (HTTPS) and in addition must have the `HttpOnly` attribute set to prove that they were set via the `Set-Cookie` header (they can't be set or modified via JavaScript features such as `Document.cookie` or the [Cookie Store API](../web-api/Web-API-Cookie_Store_API--9f8cdf11b8.md)).
- **`__Host-Http-`**: Cookies with names starting with `__Host-Http-` must be set with the `Secure` flag by a secure page (HTTPS) and must have the `HttpOnly` attribute set to prove that they were set via the `Set-Cookie` header. In addition, they also have the same restrictions as `__Host-`-prefixed cookies. This combination yields a cookie that is as close as can be to treating the origin as a security boundary while at the same time ensuring developers and server operators know that its scope is limited to HTTP requests.

> [!WARNING]
> You cannot count on these additional assurances on browsers that don't support cookie prefixes; in such cases, prefixed cookies will always be accepted.

## Examples

### Session cookie

Session cookies are removed when the client shuts down. Cookies are session cookies if they do not specify the `Expires` or `Max-Age` attribute.

```http
Set-Cookie: sessionId=38afes7a8
```

### Permanent cookie

Permanent cookies are removed at a specific date (`Expires`) or after a specific length of time (`Max-Age`) and not when the client is closed.

```http
Set-Cookie: id=a3fWa; Expires=Wed, 21 Oct 2015 07:28:00 GMT
```

```http
Set-Cookie: id=a3fWa; Max-Age=2592000
```

### Invalid domains

A cookie for a domain that does not include the server that set it [should be rejected by the user agent](https://datatracker.ietf.org/doc/html/rfc6265#section-4.1.2.3).

The following cookie will be rejected if set by a server hosted on `original-company.com`:

```http
Set-Cookie: qwerty=219ffwef9w0f; Domain=some-company.co.uk
```

A cookie for a subdomain of the serving domain will be rejected.

The following cookie will be rejected if set by a server hosted on `example.com`:

```http
Set-Cookie: sessionId=e8bb43229de9; Domain=foo.example.com
```

### Cookie prefixes

Cookie names prefixed with `__Secure-` or `__Host-` can be used only if they are set with the `Secure` attribute from a secure (HTTPS) origin.

Cookie names prefixed with `__Http-` or `__Host-Http-` can be used only if they are set with the `Secure` attribute from a secure (HTTPS) origin and in addition must have the `HttpOnly` attribute set to prove that they were set via the `Set-Cookie` header and not on the client-side via JavaScript.

In addition, cookies with the `__Host-` or `__Host-Http-` prefix must have a path of `/` (meaning any path at the host) and must not have a `Domain` attribute.

```http
// Both accepted when from a secure origin (HTTPS)
Set-Cookie: __Secure-ID=123; Secure; Domain=example.com
Set-Cookie: __Host-ID=123; Secure; Path=/

// Rejected due to missing Secure attribute
Set-Cookie: __Secure-id=1

// Rejected due to the missing Path=/ attribute
Set-Cookie: __Host-id=1; Secure

// Rejected due to setting a Domain
Set-Cookie: __Host-id=1; Secure; Path=/; Domain=example.com

// Only settable via Set-Cookie
Set-Cookie: __Http-ID=123; Secure; Domain=example.com
Set-Cookie: __Host-Http-ID=123; Secure; Path=/
```

### Partitioned cookie

```http
Set-Cookie: __Host-example=34d8g; SameSite=None; Secure; Path=/; Partitioned;
```

> [!NOTE]
> Partitioned cookies must be set with `Secure`. In addition, it is recommended to use a `__Host` or `__Host-Http-` prefix when setting partitioned cookies to make them bound to the hostname and not the registrable domain.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Set-Cookie)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Set-Cookie)

## See also

- [HTTP cookies](Web-HTTP-Guides-Cookies--2b8b00f01b.md)
- [Cookie](Web-HTTP-Reference-Headers-Cookie--9a086dc7d9.md)
- [Document.cookie](../web-api/Web-API-Document-cookie--d7837dab31.md)
- [Samesite cookies explained](https://web.dev/articles/samesite-cookies-explained) (web.dev blog)
