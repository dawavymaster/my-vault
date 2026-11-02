---
title: MDN — 401 Unauthorized
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status/401
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 7804a7c817cca29d4661fde812fe536ca2357ab0a8765bb57a1e3c094b40abe1
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 190
---

# MDN — 401 Unauthorized

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [HTTP authentication](Web-HTTP-Guides-Authentication--bdf8c0d663.md) · [Authorization header](Web-HTTP-Reference-Headers-Authorization--9c85a2a5e5.md) · [Proxy-Authenticate header](Web-HTTP-Reference-Headers-Proxy-Authenticate--663907fccf.md) · [Proxy-Authorization header](Web-HTTP-Reference-Headers-Proxy-Authorization--ff92383975.md) · [WWW-Authenticate header](Web-HTTP-Reference-Headers-WWW-Authenticate--9c427f4089.md) · [HTTP response status codes](Web-HTTP-Reference-Status--c471266999.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status/401) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/reference/status/401/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/reference/status/401/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `http-status-code`
- spec-urls: `https://www.rfc-editor.org/info/rfc9110/#status.401`

## Reference text

The HTTP **`401 Unauthorized`** [client error response](Web-HTTP-Reference-Status--c471266999.md) status code indicates that a request was not successful because it lacks valid authentication credentials for the requested resource.
This status code is sent with an HTTP [WWW-Authenticate](Web-HTTP-Reference-Headers-WWW-Authenticate--9c427f4089.md) response header that contains information on the [authentication scheme](Web-HTTP-Guides-Authentication--bdf8c0d663.md) the server expects the client to include to make the request successfully.

A `401 Unauthorized` is similar to the [403 Forbidden](Web-HTTP-Reference-Status-403--dd923126a6.md) response, except that a 403 is returned when a request contains valid credentials, but the client does not have permissions to perform a certain action.

## Status

```http
401 Unauthorized
```

## Examples

### Unauthorized request to a protected API

The following GET request is made to a URL `www.example.com/admin` that expects credentials in an [Authorization](Web-HTTP-Reference-Headers-Authorization--9c85a2a5e5.md) header:

```http
GET /admin HTTP/1.1
Host: example.com
```

The server responds with a 401 message and a [WWW-Authenticate](Web-HTTP-Reference-Headers-WWW-Authenticate--9c427f4089.md) header indicating that the request must be authenticated and that `Bearer` auth (an access token) is the permitted [authentication scheme](Web-HTTP-Guides-Authentication--bdf8c0d663.md):

```http
HTTP/1.1 401 Unauthorized
Date: Tue, 02 Jul 2024 12:18:47 GMT
WWW-Authenticate: Bearer
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status/401)

## See also

- [HTTP response status codes](Web-HTTP-Reference-Status--c471266999.md)
- [HTTP authentication](Web-HTTP-Guides-Authentication--bdf8c0d663.md)
- [Challenge](https://developer.mozilla.org/en-US/docs/Glossary/Challenge)
- [WWW-Authenticate](Web-HTTP-Reference-Headers-WWW-Authenticate--9c427f4089.md)
- [Authorization](Web-HTTP-Reference-Headers-Authorization--9c85a2a5e5.md)
- [Proxy-Authorization](Web-HTTP-Reference-Headers-Proxy-Authorization--ff92383975.md)
- [Proxy-Authenticate](Web-HTTP-Reference-Headers-Proxy-Authenticate--663907fccf.md)
- [403](Web-HTTP-Reference-Status-403--dd923126a6.md), [407](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status/407)
