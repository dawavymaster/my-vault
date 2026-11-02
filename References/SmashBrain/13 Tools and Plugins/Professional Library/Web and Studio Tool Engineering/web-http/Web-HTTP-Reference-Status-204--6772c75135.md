---
title: MDN — 204 No Content
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status/204
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: ad638c3a06682bd9d709d2f5160e25d458d2e11ae92497b74008a1e5792ad082
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 313
---

# MDN — 204 No Content

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Authorization header](Web-HTTP-Reference-Headers-Authorization--9c85a2a5e5.md) · [ETag header](Web-HTTP-Reference-Headers-ETag--fa929a4aeb.md) · [HTTP request methods](Web-HTTP-Reference-Methods--8deb07e25e.md) · [DELETE request method](Web-HTTP-Reference-Methods-DELETE--0dd4053345.md) · [PUT request method](Web-HTTP-Reference-Methods-PUT--e2f7affe00.md) · [HTTP response status codes](Web-HTTP-Reference-Status--c471266999.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status/204) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/reference/status/204/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/reference/status/204/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `http-status-code`
- spec-urls: `https://www.rfc-editor.org/info/rfc9110/#status.204`

## Reference text

The HTTP **`204 No Content`** [successful response](Web-HTTP-Reference-Status--c471266999.md) status code indicates that a request has succeeded, but the client doesn't need to navigate away from its current page.
A `204` response is cacheable by default, and an [ETag](Web-HTTP-Reference-Headers-ETag--fa929a4aeb.md) header is included in such cases.

A `204 No Content` in response to these request methods has the following meaning and results:

- [DELETE](Web-HTTP-Reference-Methods-DELETE--0dd4053345.md): The action was successful, and no further information needs to be supplied.
- [PUT](Web-HTTP-Reference-Methods-PUT--e2f7affe00.md): The action was successful, and the [ETag](Web-HTTP-Reference-Headers-ETag--fa929a4aeb.md) value contains the entity tag for the new representation of that target resource.

A `204` response can be used when implementing "save and continue editing" functionality for applications like wiki sites.
In this case, a [PUT](Web-HTTP-Reference-Methods-PUT--e2f7affe00.md) request could be used to save the page contents, and a `204 No Content` response indicates to the browser that the editor should not be replaced by other content.

Note that the response must not include any content or the [Content-Length](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Content-Length) header (browsers may reject responses that include content).

## Status

```http
204 No Content
```

## Examples

### Receiving a response after deleting an image

In this example, the client sends a request to delete an image using the `DELETE` method.
The request includes an [Authorization](Web-HTTP-Reference-Headers-Authorization--9c85a2a5e5.md) header with a token to authenticate the request:

```http
DELETE /image/123 HTTP/1.1
Host: example.com
Authorization: Bearer 1234abcd
```

After successfully deleting the image, the server responds with a `204` response with no body, indicating no further information needs to be sent to the client.

```http
HTTP/1.1 204 No Content
Date: Wed, 26 Jun 2024 12:00:00 GMT
Server: Apache/2.4.1 (Unix)
```

### Receiving a response after updating with PUT

In this example, the client sends a `PUT` request to update a user's profile information.
The request includes an [Authorization](Web-HTTP-Reference-Headers-Authorization--9c85a2a5e5.md) header with a token to authenticate the request:

```http
PUT /users/123 HTTP/1.1
Host: example.com
Content-Type: application/json
Authorization: Bearer 1234abcd

{
  "name": "Jane Doe",
  "email": "jane@example.com"
}
```

After successfully updating the user profile, the server responds with a `204` response.
The [ETag](Web-HTTP-Reference-Headers-ETag--fa929a4aeb.md) header contains the entity tag for the updated resource:

```http
HTTP/1.1 204 No Content
Date: Wed, 26 Jun 2024 12:00:00 GMT
ETag: "33a64df551425fcc55e4d42a148795d9f25f89d4"
Server: Apache/2.4.1 (Unix)
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status/204)

## See also

- [HTTP request methods](Web-HTTP-Reference-Methods--8deb07e25e.md)
- [HTTP response status codes](Web-HTTP-Reference-Status--c471266999.md)
