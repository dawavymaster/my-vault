---
title: MDN — 201 Created
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status/201
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 6e74c29bda1c71d852a3432264047eff4a12984b9ac0f6f6da69803f9acf093a
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 174
---

# MDN — 201 Created

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Location header](Web-HTTP-Reference-Headers-Location--03f47bd32f.md) · [HTTP request methods](Web-HTTP-Reference-Methods--8deb07e25e.md) · [POST request method](Web-HTTP-Reference-Methods-POST--c4c52dff3d.md) · [HTTP response status codes](Web-HTTP-Reference-Status--c471266999.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status/201) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/reference/status/201/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/reference/status/201/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `http-status-code`
- spec-urls: `https://www.rfc-editor.org/info/rfc9110/#status.201`

## Reference text

The HTTP **`201 Created`** [successful response](Web-HTTP-Reference-Status--c471266999.md) status code indicates that the HTTP request has led to the creation of a resource.
This status code is commonly sent as the result of a [POST](Web-HTTP-Reference-Methods-POST--c4c52dff3d.md) request.

The new resource, or a description and link to the new resource, is created before the response is returned.
The newly-created items can be returned in the body of the response message, but must be locatable by the **URL of the initiating request** or by the URL in the value of the [Location](Web-HTTP-Reference-Headers-Location--03f47bd32f.md) header provided with the response.

## Status

```http
201 Created
```

## Examples

### Receiving a response indicating user creation

Let's assume there's a REST API for managing users with an endpoint at `http://example.com/users`. In this example, we send a `POST` request with the following body to create a user:

```http
POST /users HTTP/1.1
Host: example.com
Content-Type: application/json

{
  "firstName": "Brian",
  "lastName": "Smith",
  "email": "brian.smith@example.com"
}
```

After successful user creation, the `201 Created` response will look like this:

```http
HTTP/1.1 201 Created
Content-Type: application/json
Location: http://example.com/users/123

{
  "message": "New user created",
  "user": {
    "id": 123,
    "firstName": "Brian",
    "lastName": "Smith",
    "email": "brian.smith@example.com"
  }
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status/201)

## See also

- [HTTP request methods](Web-HTTP-Reference-Methods--8deb07e25e.md)
- [HTTP response status codes](Web-HTTP-Reference-Status--c471266999.md)
