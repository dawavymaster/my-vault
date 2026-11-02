---
title: MDN — 400 Bad Request
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status/400
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: bec7de8622f0de92760f54e7a838f19b41ccc0a33525bea1b4a55c80f6f877a7
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 181
---

# MDN — 400 Bad Request

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [HTTP response status codes](Web-HTTP-Reference-Status--c471266999.md) · [201 Created](Web-HTTP-Reference-Status-201--15f471f688.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status/400) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/reference/status/400/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/reference/status/400/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `http-status-code`
- spec-urls: `https://httpwg.org/specs/rfc9110.html#status.400`

## Reference text

The HTTP **`400 Bad Request`** [client error response](Web-HTTP-Reference-Status--c471266999.md) status code indicates that the server would not process the request due to something the server considered to be a client error.
The reason for a `400` response is typically due to malformed request syntax, invalid request message framing, or deceptive request routing.

Clients that receive a `400` response should expect that repeating the request without modification will fail with the same error.

## Status

```http
400 Bad Request
```

## Examples

### Malformed request syntax

Assuming a [REST](https://developer.mozilla.org/en-US/docs/Glossary/REST) API exists with an endpoint to manage users at `http://example.com/users` and a `POST` request with the following body attempts to create a user, but uses invalid JSON with unescaped line breaks:

```http
POST /users HTTP/1.1
Host: example.com
Content-Type: application/json
Content-Length: 38

{
  "email": "b@example.com",
  "username": "b.smith"
}
```

If the [content](https://developer.mozilla.org/en-US/docs/Glossary/HTTP%20Content) is in a valid format, we would expect a [201 Created](Web-HTTP-Reference-Status-201--15f471f688.md) response or another success message, but instead the server responds with a `400` and the response body includes a `message` field with some context so the client can retry the action with a properly-formed request:

```http
HTTP/1.1 400 Bad Request
Content-Type: application/json
Content-Length: 71

{
  "error": "Bad request",
  "message": "Request body could not be read properly.",
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status/400)

## See also

- [HTTP response status codes](Web-HTTP-Reference-Status--c471266999.md)
- [HTTP Status Code Definitions](https://httpwg.org/specs/rfc9110.html#status.400)
