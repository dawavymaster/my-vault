---
title: MDN — HTTP authentication
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/Authentication
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 907a874bb5f44b0ce3f9160400d5105f7554f95bd46908de32e016191c85519a
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 1208
---

# MDN — HTTP authentication

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Cross-site request forgery (CSRF)](../glossary/Glossary-CSRF--b408b798ab.md) · [Authorization header](Web-HTTP-Reference-Headers-Authorization--9c85a2a5e5.md) · [Proxy-Authenticate header](Web-HTTP-Reference-Headers-Proxy-Authenticate--663907fccf.md) · [Proxy-Authorization header](Web-HTTP-Reference-Headers-Proxy-Authorization--ff92383975.md) · [WWW-Authenticate header](Web-HTTP-Reference-Headers-WWW-Authenticate--9c427f4089.md) · [401 Unauthorized](Web-HTTP-Reference-Status-401--1d4721811e.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/Authentication) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/guides/authentication/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/guides/authentication/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `guide`

## Reference text

HTTP provides a general framework for access control and authentication.
This page is an introduction to the HTTP framework for authentication, and shows how to restrict access to your server using the HTTP "Basic" scheme.

## The general HTTP authentication framework

[RFC 7235](https://www.rfc-editor.org/rfc/rfc7235.html) defines the HTTP authentication framework, which can be used by a server to [challenge](https://developer.mozilla.org/en-US/docs/Glossary/challenge) a client request, and by a client to provide authentication information.

The challenge and response flow works like this:

1. The server responds to a client with a [401](Web-HTTP-Reference-Status-401--1d4721811e.md) (Unauthorized) response status and provides information on how to authorize with a [WWW-Authenticate](Web-HTTP-Reference-Headers-WWW-Authenticate--9c427f4089.md) response header containing at least one challenge.
2. A client that wants to authenticate itself with the server can then do so by including an [Authorization](Web-HTTP-Reference-Headers-Authorization--9c85a2a5e5.md) request header with the credentials.
3. Usually a client will present a password prompt to the user and will then issue the request including the correct `Authorization` header.

[Source image: A sequence diagram illustrating HTTP messages between a client and a server lifeline.](https://mdn.github.io/shared-assets/images/diagrams/http/authentication/basic-auth.svg)

The general message flow above is the same for most (if not all) [authentication schemes](#authentication_schemes).
The actual information in the headers and the way it is encoded does change!

> [!WARNING]
> The "Basic" authentication scheme used in the diagram above sends the credentials encoded but not encrypted.
> This would be completely insecure unless the exchange was over a secure connection (HTTPS/TLS).

### Proxy authentication

The same challenge and response mechanism can be used for _proxy authentication_.
As both resource authentication and proxy authentication can coexist, a different set of headers and status codes is needed. In the case of proxies, the challenging status code is [407](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status/407) (Proxy Authentication Required), the [Proxy-Authenticate](Web-HTTP-Reference-Headers-Proxy-Authenticate--663907fccf.md) response header contains at least one challenge applicable to the proxy, and the [Proxy-Authorization](Web-HTTP-Reference-Headers-Proxy-Authorization--ff92383975.md) request header is used for providing the credentials to the proxy server.

### Access forbidden

If a (proxy) server receives _invalid_ credentials, it should respond with a [401](Web-HTTP-Reference-Status-401--1d4721811e.md) `Unauthorized` or with a [407](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status/407) `Proxy Authentication Required`, and the user may send a new request or replace the [Authorization](Web-HTTP-Reference-Headers-Authorization--9c85a2a5e5.md) header field.

If a (proxy) server receives valid credentials that are _inadequate_ to access a given resource, the server should respond with the [403](Web-HTTP-Reference-Status-403--dd923126a6.md) `Forbidden` status code. Unlike [401](Web-HTTP-Reference-Status-401--1d4721811e.md) `Unauthorized` or [407](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status/407) `Proxy Authentication Required`, authentication is impossible for this user and browsers will not propose a new attempt.

In all cases, the server may prefer returning a [404](Web-HTTP-Reference-Status-404--dad6c1ad7e.md) `Not Found` status code, to hide the existence of the page to a user without adequate privileges or not correctly authenticated.

### Authentication of cross-origin images

A potential security hole (that has since been fixed in browsers) was authentication of cross-site images.
From [Firefox 59](https://developer.mozilla.org/en-US/docs/Mozilla/Firefox/Releases/59) onwards, image resources loaded from different origins to the current document are no longer able to trigger HTTP authentication dialogs ([Firefox bug 1423146](https://bugzil.la/1423146)), preventing user credentials being stolen if attackers were able to embed an arbitrary image into a third-party page.

### Character encoding of HTTP authentication

Browsers use `utf-8` encoding for usernames and passwords.

Firefox once used `ISO-8859-1`, but changed to `utf-8` for parity with other browsers and to avoid potential problems as described in [Firefox bug 1419658](https://bugzil.la/1419658).

### WWW-Authenticate and Proxy-Authenticate headers

The [WWW-Authenticate](Web-HTTP-Reference-Headers-WWW-Authenticate--9c427f4089.md) and [Proxy-Authenticate](Web-HTTP-Reference-Headers-Proxy-Authenticate--663907fccf.md) response headers define the authentication method that should be used to gain access to a resource. They must specify which authentication scheme is used, so that the client that wishes to authorize knows how to provide the credentials.

The syntax for these headers is the following:

```http
WWW-Authenticate: <type> realm=<realm>
Proxy-Authenticate: <type> realm=<realm>
```

Here, `<type>` is the authentication scheme ("Basic" is the most common scheme and [introduced below](#basic_authentication_scheme)). The _realm_ is used to describe the protected area or to indicate the scope of protection. This could be a message like "Access to the staging site" or similar, so that the user knows to which space they are trying to get access to.

### Authorization and Proxy-Authorization headers

The [Authorization](Web-HTTP-Reference-Headers-Authorization--9c85a2a5e5.md) and [Proxy-Authorization](Web-HTTP-Reference-Headers-Proxy-Authorization--ff92383975.md) request headers contain the credentials to authenticate a user agent with a (proxy) server. Here, the `<type>` is needed again followed by the credentials, which can be encoded or encrypted depending on which authentication scheme is used.

```http
Authorization: <type> <credentials>
Proxy-Authorization: <type> <credentials>
```

## Authentication schemes

The general HTTP authentication framework is the base for a number of authentication schemes.

IANA maintains a [list of authentication schemes](https://www.iana.org/assignments/http-authschemes), but there are other schemes offered by host services, such as Amazon AWS.

Some common authentication schemes include:

- **Basic**
  - : See [RFC 7617](https://www.rfc-editor.org/rfc/rfc7617.html), base64-encoded credentials. More information below.
- **Bearer**
  - : See [RFC 6750](https://www.rfc-editor.org/rfc/rfc6750.html), bearer tokens to access OAuth 2.0-protected resources
- **Digest**
  - : See [RFC 7616](https://www.rfc-editor.org/rfc/rfc7616.html). Firefox 93 and later support the SHA-256 algorithm. Previous versions only support MD5 hashing (not recommended).
- **HOBA**
  - : See [RFC 7486](https://www.rfc-editor.org/rfc/rfc7486.html), Section 3, **H**TTP **O**rigin-**B**ound **A**uthentication, digital-signature-based
- **Mutual**
  - : See [RFC 8120](https://www.rfc-editor.org/rfc/rfc8120.html)
- **Negotiate** / **NTLM**
  - : See [RFC4599](https://datatracker.ietf.org/doc/html/rfc4559)
- **VAPID**
  - : See [RFC 8292](https://www.rfc-editor.org/rfc/rfc8292.html)
- **SCRAM**
  - : See [RFC 7804](https://www.rfc-editor.org/rfc/rfc7804.html)
- **AWS4-HMAC-SHA256**
  - : See [AWS docs](https://docs.aws.amazon.com/AmazonS3/latest/developerguide/sigv4-auth-using-authorization-header.html). This scheme is used for AWS3 server authentication.

Schemes can differ in security strength and in their availability in client or server software.

The "Basic" authentication scheme offers very poor security, but is widely supported and easy to set up.
It is introduced in more detail below.

## Basic authentication scheme

The "Basic" HTTP authentication scheme is defined in [RFC 7617](https://www.rfc-editor.org/rfc/rfc7617.html), which transmits credentials as user ID/password pairs, encoded using base64.

### Security of basic authentication

As the user ID and password are passed over the network as clear text (it is base64 encoded, but base64 is a reversible encoding), the basic authentication scheme is not secure.
HTTPS/TLS should be used with basic authentication to prevent credential interception.

In addition, sites that use HTTP Basic Auth are particularly vulnerable to [Cross-Site Request Forgery (CSRF)](../glossary/Glossary-CSRF--b408b798ab.md) attacks because the user credentials are sent in all requests regardless of origin (this differs cookie-based credential mechanisms, because cookies are commonly blocked in cross-site requests).
Sites should always use the POST requests when changing data, and include [CSRF tokens](../web-security/Web-Security-Attacks-CSRF--1e41b0dd19.md).

Without these security enhancements, basic authentication should not be used to protect sensitive or valuable information.

### Restricting access with Apache and basic authentication

To password-protect a directory on an Apache server, you will need a `.htaccess` and a `.htpasswd` file.

The `.htaccess` file typically looks like this:

```apacheconf
AuthType Basic
AuthName "Access to the staging site"
AuthUserFile /path/to/.htpasswd
Require valid-user
```

The `.htaccess` file references a `.htpasswd` file in which each line consists of a username and a password separated by a colon (`:`). You cannot see the actual passwords as they are [hashed](https://httpd.apache.org/docs/2.4/misc/password_encryptions.html) (using MD5-based hashing, in this case). Note that you can name your `.htpasswd` file differently if you like, but keep in mind this file shouldn't be accessible to anyone. (Apache is usually configured to prevent access to `.ht*` files).

```apacheconf
aladdin:$apr1$ZjTqBB3f$IF9gdYAGlMrs2fuINjHsz.
user2:$apr1$O04r.y2H$/vEkesPhVInBByJUkXitA/
```

### Restricting access with Nginx and basic authentication

For Nginx, you will need to specify a location that you are going to protect and the `auth_basic` directive that provides the name to the password-protected area.
The `auth_basic_user_file` directive then points to a `.htpasswd` file containing the encrypted user credentials, just like in the Apache example above.

```apacheconf
location /status {
    auth_basic           "Access to the staging site";
    auth_basic_user_file /etc/apache2/.htpasswd;
}
```

### Access using credentials in the URL

Historically some sites would allow you to log in using an encoded URL containing the username and the password as shown:

```plain example-bad
https://username:password@www.example.com/
```

This syntax is no longer allowed in modern browsers; the username and password are stripped from the request before it is sent.

## See also

- [WWW-Authenticate](Web-HTTP-Reference-Headers-WWW-Authenticate--9c427f4089.md)
- [Authorization](Web-HTTP-Reference-Headers-Authorization--9c85a2a5e5.md)
- [Proxy-Authorization](Web-HTTP-Reference-Headers-Proxy-Authorization--ff92383975.md)
- [Proxy-Authenticate](Web-HTTP-Reference-Headers-Proxy-Authenticate--663907fccf.md)
- [401](Web-HTTP-Reference-Status-401--1d4721811e.md), [403](Web-HTTP-Reference-Status-403--dd923126a6.md), [407](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status/407)
- [HTTP Security Best Practices](../web-security/Web-Security--9f10cefc0d.md)
