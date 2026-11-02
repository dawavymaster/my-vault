---
title: MDN — 205 Reset Content
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status/205
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 24337f20b065a6f1a782b812c3b08573e6f0b74868fb4bbacc60d38ac6a89ae3
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 263
---

# MDN — 205 Reset Content

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Transfer-Encoding header](Web-HTTP-Reference-Headers-Transfer-Encoding--d9e8c7b447.md) · [HTTP request methods](Web-HTTP-Reference-Methods--8deb07e25e.md) · [HTTP response status codes](Web-HTTP-Reference-Status--c471266999.md) · [204 No Content](Web-HTTP-Reference-Status-204--6772c75135.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status/205) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/reference/status/205/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/reference/status/205/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `http-status-code`
- spec-urls: `https://www.rfc-editor.org/info/rfc9110/#status.205`

## Reference text

The HTTP **`205 Reset Content`** [successful response](Web-HTTP-Reference-Status--c471266999.md) status code indicates that the request has been successfully processed and the client should reset the document view.

This response is intended to support use cases where the user receives content that supports data entry, submits user-edited data in a request, and the content needs to be reset for the next entry.
The instruction to "reset content" can mean clearing the contents of a form, resetting a canvas state, or refreshing a UI; the implementation depends on the client.

> [!NOTE]
> In web applications that use the `205` status, it's assumed that the client handles resetting content after a `205` response.
> This is typically done via JavaScript, as resetting content such as forms after a `205` response is not handled natively by browsers.

Note that the response must not include any content, and browsers may reject responses that do so.
The response should not include the [Content-Length](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Content-Length) header either, but if it does the value must be `0`.
The empty response may also be indicated using the [Transfer-Encoding: chunked](Web-HTTP-Reference-Headers-Transfer-Encoding--d9e8c7b447.md) header with an empty chunk.

## Status

```http
205 Reset Content
```

## Examples

### Resetting a form after receiving a `205 Reset Content`

The client in this example sends a `POST` request to submit a form with the comment `Hello!`:

```http
POST /submit HTTP/1.1
Host: example.com
Content-Type: application/x-www-form-urlencoded
Content-Length: 16

comment=Hello%21
```

After successfully processing the form submission, the server responds with the following `205` response, indicating that the client should reset the form.

```http
HTTP/1.1 205 Reset Content
Content-Type: text/html; charset=utf-8
Date: Wed, 26 Jun 2024 12:00:00 GMT
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status/205)

## See also

- [204](Web-HTTP-Reference-Status-204--6772c75135.md) No Content
- [HTTP request methods](Web-HTTP-Reference-Methods--8deb07e25e.md)
- [HTTP response status codes](Web-HTTP-Reference-Status--c471266999.md)
