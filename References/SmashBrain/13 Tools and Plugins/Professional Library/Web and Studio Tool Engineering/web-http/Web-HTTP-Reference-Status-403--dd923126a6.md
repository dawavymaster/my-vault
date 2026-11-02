---
title: MDN — 403 Forbidden
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status/403
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: ddd4139d9c18f183bd2fed24c301915dc262afe72105f0d8f77f9321baf492c3
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 194
---

# MDN — 403 Forbidden

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [HTTP authentication](Web-HTTP-Guides-Authentication--bdf8c0d663.md) · [Authorization header](Web-HTTP-Reference-Headers-Authorization--9c85a2a5e5.md) · [HTTP response status codes](Web-HTTP-Reference-Status--c471266999.md) · [401 Unauthorized](Web-HTTP-Reference-Status-401--1d4721811e.md) · [404 Not Found](Web-HTTP-Reference-Status-404--dad6c1ad7e.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status/403) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/reference/status/403/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/reference/status/403/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `http-status-code`
- spec-urls: `https://www.rfc-editor.org/info/rfc9110/#status.403`

## Reference text

The HTTP **`403 Forbidden`** [client error response](Web-HTTP-Reference-Status--c471266999.md) status code indicates that the server understood the request but refused to process it.
This status is similar to [401](Web-HTTP-Reference-Status-401--1d4721811e.md), except that for **`403 Forbidden`** responses, authenticating or re-authenticating makes no difference.
The request failure is tied to application logic, such as insufficient permissions to a resource or action.

Clients that receive a `403` response should expect that repeating the request without modification will fail with the same error.
Server owners may decide to send a [404](Web-HTTP-Reference-Status-404--dad6c1ad7e.md) response instead of a 403 if acknowledging the existence of a resource to clients with insufficient privileges is not desired.

## Status

```http
403 Forbidden
```

## Examples

### Request failed due to insufficient permissions

The following example request is made to an API for user management.
The request contains an [Authorization](Web-HTTP-Reference-Headers-Authorization--9c85a2a5e5.md) header using `Bearer` [authentication scheme](Web-HTTP-Guides-Authentication--bdf8c0d663.md) containing an access token:

```http
DELETE /users/123 HTTP/1.1
Host: example.com
Authorization: Bearer abcd123
```

The server has authenticated the request, but the action fails due to insufficient rights and the response body contains a reason for the failure:

```http
HTTP/1.1 403 Forbidden
Date: Tue, 02 Jul 2024 12:56:49 GMT
Content-Type: application/json
Content-Length: 88

{
  "error": "InsufficientPermissions",
  "message": "Deleting users requires the 'admin' role."
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status/403)

## See also

- [HTTP response status codes](Web-HTTP-Reference-Status--c471266999.md)
- [401](Web-HTTP-Reference-Status-401--1d4721811e.md)
- [HTTP Status Code Definitions](https://httpwg.org/specs/rfc9110.html#status.403)
