---
title: MDN — 200 OK
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status/200
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 80eb9341497fd5b7a2c8fdcecfb56b3bf4f5dfaab6d08d8f825be543f4d509d7
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 252
---

# MDN — 200 OK

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Idempotent](../glossary/Glossary-Idempotent--1653046f47.md) · [HTTP request methods](Web-HTTP-Reference-Methods--8deb07e25e.md) · [DELETE request method](Web-HTTP-Reference-Methods-DELETE--0dd4053345.md) · [GET request method](Web-HTTP-Reference-Methods-GET--ad23c6f3bd.md) · [HEAD request method](Web-HTTP-Reference-Methods-HEAD--3f1e6df4e6.md) · [POST request method](Web-HTTP-Reference-Methods-POST--c4c52dff3d.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status/200) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/reference/status/200/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/reference/status/200/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `http-status-code`
- spec-urls: `https://www.rfc-editor.org/info/rfc9110/#status.200`

## Reference text

The HTTP **`200 OK`** [successful response](Web-HTTP-Reference-Status--c471266999.md) status code indicates that a request has succeeded.
A `200 OK` response is cacheable by default.

A `200 OK` response has a different meaning and format depending on the HTTP request method.
Here's how they vary for different methods:

- [GET](Web-HTTP-Reference-Methods-GET--ad23c6f3bd.md): A resource was retrieved by the server and included in the response body.
- [POST](Web-HTTP-Reference-Methods-POST--c4c52dff3d.md): An action succeeded; the response has a message body describing the result.
- [HEAD](Web-HTTP-Reference-Methods-HEAD--3f1e6df4e6.md): Identical to `GET`, except there is no message body.
- [TRACE](Web-HTTP-Reference-Methods-TRACE--b02d1d34f0.md): The response has a message body containing the request as received by the server.

Although possible, successful [PUT](Web-HTTP-Reference-Methods-PUT--e2f7affe00.md) or [DELETE](Web-HTTP-Reference-Methods-DELETE--0dd4053345.md) requests often do not result in a `200 OK` response.
It is more common to see [201 Created](Web-HTTP-Reference-Status-201--15f471f688.md) if the resource is uploaded or created for the first time, or [204 No Content](Web-HTTP-Reference-Status-204--6772c75135.md) upon successful deletion of a resource.

## Status

```http
200 OK
```

## Examples

### Receiving a `200 OK` for a `GET` request

In this example, a successful `GET` request to `https://example.com` returns a `200 OK` response.
The response includes representation headers and a message body with the HTML content:

```http
HTTP/1.1 200 OK
Accept-Ranges: bytes
Age: 294510
Cache-Control: max-age=604800
Content-Type: text/html; charset=UTF-8
Date: Fri, 21 Jun 2024 14:18:33 GMT
Etag: "3147526947"
Expires: Fri, 28 Jun 2024 14:18:33 GMT
Last-Modified: Thu, 17 Oct 2019 07:18:26 GMT
Server: ECAcc (nyd/D10E)
X-Cache: HIT
Content-Length: 1256

<!doctype html>
<!-- HTML content follows here -->
```

### Receiving a `200 OK` for a `POST` request in form submission

Assuming a form exists to send data to an endpoint for managing subscriptions at `http://example.com/subscribe`.
A `POST` request to subscribe a user may look like the following:

```http
POST /subscribe HTTP/1.1
Host: example.com
Content-Type: application/x-www-form-urlencoded
Content-Length: 50

name=Brian%20Smith&email=brian.smith%40example.com
```

In this example, a response with a `200 OK` status could look like this:

```http
HTTP/1.1 200 OK
Content-Type: application/json

{
  "message": "User subscription pending. A confirmation email has been sent.",
  "subscription": {
    "name": "Brian Smith",
    "email": "brian.smith@example.com",
    "id": 123,
    "feed": "default"
  }
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status/200)

## See also

- [HTTP request methods](Web-HTTP-Reference-Methods--8deb07e25e.md)
- [HTTP response status codes](Web-HTTP-Reference-Status--c471266999.md)
- Glossary: [Idempotent](../glossary/Glossary-Idempotent--1653046f47.md)
