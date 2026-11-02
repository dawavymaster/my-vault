---
title: MDN — Origin header
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Origin
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 1ef5e37631d25bd8480ac4ff0eb95c5af23019be846a74a1014ad338ba8661f6
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 498
---

# MDN — Origin header

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CORS](../glossary/Glossary-CORS--da176def7b.md) · [Origin](../glossary/Glossary-Origin--63ebd9f4a6.md) · [DOMImplementation: createDocument() method](../web-api/Web-API-DOMImplementation-createDocument--711e88138d.md) · [Request: mode property](../web-api/Web-API-Request-mode--ccf8750b05.md) · [`<audio>` HTML embed audio element](../web-html/Web-HTML-Reference-Elements-audio--6720109902.md) · [`<iframe>` HTML inline frame element](../web-html/Web-HTML-Reference-Elements-iframe--10294105bd.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Origin) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/reference/headers/origin/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/reference/headers/origin/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `http-header`
- browser-compat: `http.headers.Origin`

## Reference text

The HTTP **`Origin`** [request header](https://developer.mozilla.org/en-US/docs/Glossary/request%20header) indicates the [origin](../glossary/Glossary-Origin--63ebd9f4a6.md) ([scheme](../web-uri/Web-URI-Reference-Schemes--0465d15070.md), hostname, and port) that _caused_ the request.
For example, if a user agent needs to request resources included in a page, or fetched by scripts that it executes, then the origin of the page may be included in the request.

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
Origin: null
Origin: <scheme>://<hostname>
Origin: <scheme>://<hostname>:<port>
```

## Directives

- `null`
  - : The origin is "privacy sensitive", or is an [opaque origin](../glossary/Glossary-Origin--63ebd9f4a6.md) (specific cases are listed in the [description](#description) section).
- `<scheme>`
  - : The protocol that is used.
    Usually, it is the HTTP protocol or its secured version, HTTPS.
- `<hostname>`
  - : The domain name or the IP address of the origin server.
- `<port>` *[optional]*
  - : Port number on which the server is listening.
    If no port is given, the default port for the requested service is implied from the scheme (e.g., `80` for an HTTP URL).

## Description

The `Origin` header is similar to the [Referer](Web-HTTP-Reference-Headers-Referer--03accde115.md) header, but does not disclose the path, and may be `null`.
It is used to provide the security context for the origin request, except in cases where the origin information would be sensitive or unnecessary.

Broadly speaking, user agents add the `Origin` request header to:

- [cross origin](../glossary/Glossary-CORS--da176def7b.md) requests.
- [same-origin](../web-security/Web-Security-Defenses-Same-origin_policy--4710be36ce.md) requests except for [GET](Web-HTTP-Reference-Methods-GET--ad23c6f3bd.md) or [HEAD](Web-HTTP-Reference-Methods-HEAD--3f1e6df4e6.md) requests (i.e., they are added to same-origin [POST](Web-HTTP-Reference-Methods-POST--c4c52dff3d.md), [OPTIONS](Web-HTTP-Reference-Methods-OPTIONS--48ada60a56.md), [PUT](Web-HTTP-Reference-Methods-PUT--e2f7affe00.md), [PATCH](Web-HTTP-Reference-Methods-PATCH--09b6a8201b.md), and [DELETE](Web-HTTP-Reference-Methods-DELETE--0dd4053345.md) requests).

There are some exceptions to the above rules; for example, if a cross-origin [GET](Web-HTTP-Reference-Methods-GET--ad23c6f3bd.md) or [HEAD](Web-HTTP-Reference-Methods-HEAD--3f1e6df4e6.md) request is made in [no-cors mode](../web-api/Web-API-Request-mode--ccf8750b05.md), the `Origin` header will not be added.

The `Origin` header value may be `null` in a number of cases, including (non-exhaustively):

- Origins whose [scheme](../web-uri/Web-URI-Reference-Schemes--0465d15070.md) is not one of `http`, `https`, `ftp`, `ws`, `wss`, or `gopher` (including `blob`, `file` and `data`).
- Cross-origin images and media data, including that in [img](../web-html/Web-HTML-Reference-Elements-img--54b84efd38.md), [video](../web-html/Web-HTML-Reference-Elements-video--d2898f71cf.md) and [audio](../web-html/Web-HTML-Reference-Elements-audio--6720109902.md) elements.
- Documents created programmatically using [createDocument()](../web-api/Web-API-DOMImplementation-createDocument--711e88138d.md), generated from a `data:` URL, or that do not have a creator browsing context.
- Redirects across origins.
- Documents served with the [Content-Security-Policy](Web-HTTP-Reference-Headers-Content-Security-Policy--a4b614c317.md) `sandbox` directive whose value doesn't include `allow-same-origin`.
- [iframes](../web-html/Web-HTML-Reference-Elements-iframe--10294105bd.md) with a sandbox attribute whose value doesn't include `allow-same-origin`.
- Responses that are network errors.
- Certain [Referrer-Policy](Web-HTTP-Reference-Headers-Referrer-Policy--6128b453ab.md) values, for requests that use neither `GET` nor `HEAD` and aren't made in `cors` mode (e.g., basic form posts).
  See [Effect on the `Origin` header](Web-HTTP-Reference-Headers-Referrer-Policy--6128b453ab.md) for the policy values that trigger this.

> [!NOTE]
> There is a more detailed listing of cases that may return `null` on Stack Overflow: [When do browsers send the Origin header? When do browsers set the origin to null?](https://stackoverflow.com/questions/42239643/when-do-browsers-send-the-origin-header-when-do-browsers-set-the-origin-to-null/42242802)

## Examples

```http
Origin: https://developer.mozilla.org
```

```http
Origin: https://developer.mozilla.org:80
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Origin)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Origin)

## See also

- [Host](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Host)
- [Referer](Web-HTTP-Reference-Headers-Referer--03accde115.md)
- [Same-origin policy](../web-security/Web-Security-Defenses-Same-origin_policy--4710be36ce.md)
- [When do browsers send the Origin header? When do browsers set the origin to null?](https://stackoverflow.com/questions/42239643/when-do-browsers-send-the-origin-header-when-do-browsers-set-the-origin-to-null/42242802) (Stack Overflow)
