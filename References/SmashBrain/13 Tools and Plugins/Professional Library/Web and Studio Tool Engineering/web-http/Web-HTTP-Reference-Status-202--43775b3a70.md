---
title: MDN — 202 Accepted
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status/202
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 27f820cd61b44b209bf8bfde1911056ac16b45df73f3cfb7a45f031bb99e7899
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 192
---

# MDN — 202 Accepted

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Accept header](Web-HTTP-Reference-Headers-Accept--9b35a58863.md) · [HTTP request methods](Web-HTTP-Reference-Methods--8deb07e25e.md) · [HTTP response status codes](Web-HTTP-Reference-Status--c471266999.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status/202) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/reference/status/202/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/reference/status/202/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `http-status-code`
- spec-urls: `https://httpwg.org/specs/rfc9110.html#status.202`

## Reference text

The HTTP **`202 Accepted`** [successful response](Web-HTTP-Reference-Status--c471266999.md) status code indicates that a request has been accepted for processing, but processing has not been completed or may not have started.
The actual processing of the request is not guaranteed; a task or action may fail or be disallowed when a server tries to process it.

A `202` response is non-committal, meaning there is no way to later send an asynchronous HTTP response to indicate the outcome of the processing.
This response code is typically used when the request is handled by another process or server, or when requests are processed in batches.

## Status

```http
202 Accepted
```

## Examples

### Begin automated task

In the following example, we want to kick off an automation process to email dog owners about a pickup task:

```http
POST /tasks HTTP/1.1
Host: example.com
Content-Type: application/json

{
  "task": "emailDogOwners",
  "template": "pickup"
}
```

The response indicates that the request to start a task was accepted for processing.
A URL is sent in the response body so the client can track changes to the status of the task:

```http
HTTP/1.1 202 Accepted
Date: Wed, 26 Jun 2024 12:00:00 GMT
Server: Apache/2.4.1 (Unix)
Content-Type: application/json

{
  "message": "Request accepted. Starting to process task.",
  "taskId": "123",
  "monitorUrl": "http://example.com/tasks/123/status"
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status/202)

## See also

- [Accept](Web-HTTP-Reference-Headers-Accept--9b35a58863.md)
- [HTTP request methods](Web-HTTP-Reference-Methods--8deb07e25e.md)
- [HTTP response status codes](Web-HTTP-Reference-Status--c471266999.md)
