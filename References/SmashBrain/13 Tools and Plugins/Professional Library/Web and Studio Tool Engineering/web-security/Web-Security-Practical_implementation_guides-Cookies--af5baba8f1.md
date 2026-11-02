---
title: MDN — Secure cookie configuration
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/Security/Practical_implementation_guides/Cookies
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 19ed5e5e00dc7a683129fa26b099edb5bfde11ada2e1cc915c40ac0ae4049695
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 629
---

# MDN — Secure cookie configuration

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Site](../glossary/Glossary-Site--1851054942.md) · [Document: cookie property](../web-api/Web-API-Document-cookie--d7837dab31.md) · [Using HTTP cookies](../web-http/Web-HTTP-Guides-Cookies--2b8b00f01b.md) · [Set-Cookie header](../web-http/Web-HTTP-Reference-Headers-Set-Cookie--f9fb63b10d.md) · [Privacy on the web](../web-privacy/Web-Privacy--0ba38ab3ea.md) · [Third-party cookies](../web-privacy/Web-Privacy-Guides-Third-party_cookies--7440c9be01.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/Security/Practical_implementation_guides/Cookies) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/security/practical_implementation_guides/cookies/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/security/practical_implementation_guides/cookies/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `guide`

## Reference text

Limit access to cookies as much as possible.

## Problem

Cookies often contain session identifiers or other sensitive information. Unauthorized access to cookies, therefore, can cause a host of problems, including [privacy](../web-privacy/Web-Privacy--0ba38ab3ea.md) issues, [clickjacking](Web-Security-Attacks-Clickjacking--bee057a65d.md) attacks, [cross-site request forgery (CSRF)](Web-Security-Attacks-CSRF--1e41b0dd19.md) attacks, and more.

## Solution

To minimize the scope for cookie vulnerabilities on your site, limit access to cookies as much as possible, by including the following cookie attributes when sending the [`Set-Cookie`](../web-http/Web-HTTP-Reference-Headers-Set-Cookie--f9fb63b10d.md) response header:

- `Name`
  - : Prepend cookie names with either `__Secure-` or `__Host-` to prevent cookies from being overwritten by insecure sources.
    - Use `__Host-` for all cookies needed only on a specific domain (no subdomains) where `Path` is set to `/`.
    - Use `__Secure-` for all other cookies.
- `Secure`
  - : Always set the `Secure` attribute, indicating that the cookie should only be sent over HTTPS.
- `HttpOnly`
  - : Set the `HttpOnly` attribute on all cookies that don't require access from JavaScript (for example, via [Document.cookie](../web-api/Web-API-Document-cookie--d7837dab31.md)).

    In particular, cookies that contain session identifiers should not have JavaScript access, to help prevent a [cross-site scripting (XSS)](Web-Security-Attacks-XSS--a8a80c2560.md) attack from stealing session identifiers.

- `Expires` and `Max-Age`
  - : Cookies should expire as soon as they are no longer needed. Session identifiers in particular should expire as quickly as possible.
    - `Expires`: Sets an absolute expiration date for a given cookie.
    - `Max-Age`: Sets a relative expiration date for a given cookie.

      > [!NOTE]
      > `Expires` has been available for longer than `Max-Age`; however, `Max-Age` is less error-prone, and takes precedence when both are set. The rationale behind this is that when you set an `Expires` date and time, they're relative to the client on which the cookie is being set. If the server is set to a different time, this could cause errors.

      If neither `Expires` nor `Max-Age` are set, then the cookie is kept until the user closes their browser, and is then discarded.

- `Domain`
  - : Set the `Domain` attribute only if the cookie needs to be accessible on other domains, and in this case set it to the most restrictive domain possible.
- `Path`
  - : Set the most restrictive `Path` possible.
- `SameSite`
  - : Set the [`SameSite`](../web-http/Web-HTTP-Reference-Headers-Set-Cookie--f9fb63b10d.md) attribute to `Strict` or `Lax`, to restrict the transmission of cookies in requests that originate from a different [site](../glossary/Glossary-Site--1851054942.md).

    This is a partial defense against [CSRF](Web-Security-Attacks-CSRF--1e41b0dd19.md), [clickjacking](Web-Security-Attacks-Clickjacking--bee057a65d.md), and some [cross-site leak](Web-Security-Attacks-XS-Leaks--a56566c2ba.md) attacks.

## Examples

Set a session identifier cookie that is only accessible on the current host and expires when the user closes their browser:

```http
Set-Cookie: MOZSESSIONID=980e5da39d4b472b9f504cac9; Path=/; Secure; HttpOnly
```

Use the `__Secure-` prefix to set a session identifier for all `example.org` sites, set to expire after 30 days. This cookie is not included in most cross-site requests, but is included in navigations to your site from another site, such as by clicking a link:

```http
Set-Cookie: __Secure-MOZSESSIONID=7307d70a86bd4ab5a00499762; Max-Age=2592000; Domain=example.org; Path=/; Secure; HttpOnly; SameSite=Lax
```

Set a long-lived cookie for the current host, accessible by JavaScript, when the user accepts the terms of service. This cookie is not included in most cross-site requests, but is included in navigations to your site from another site, such as by clicking a link:

```http
Set-Cookie: __Host-ACCEPTEDTOS=true; Expires=Fri, 31 Dec 9999 23:59:59 GMT; Path=/; Secure; SameSite=Lax
```

Set a cookie containing a session identifier. It isn't sent from any cross-site requests, including navigations to your site from another site:

```http
Set-Cookie: __Host-BMOSESSIONID=YnVnemlsbGE=; Max-Age=2592000; Path=/; Secure; HttpOnly; SameSite=Strict
```

## See also

- [Using HTTP cookies](../web-http/Web-HTTP-Guides-Cookies--2b8b00f01b.md)
- [Third-party cookies](../web-privacy/Web-Privacy-Guides-Third-party_cookies--7440c9be01.md)
- [`Document.cookie`: Security](../web-api/Web-API-Document-cookie--d7837dab31.md)
- [RFC 6265 (HTTP Cookies)](https://datatracker.ietf.org/doc/html/rfc6265) (2011)
