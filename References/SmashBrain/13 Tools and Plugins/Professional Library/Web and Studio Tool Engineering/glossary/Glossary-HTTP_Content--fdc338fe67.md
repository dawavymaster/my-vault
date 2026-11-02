---
title: MDN — HTTP content
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Glossary/HTTP_Content
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 3c312531b4db5194d5c03b9cb7fba6f11c18705c47ac23ca6385daa94a9208e6
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 220
---

# MDN — HTTP content

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Content-Location header](../web-http/Web-HTTP-Reference-Headers-Content-Location--1ee68d7f6e.md) · [GET request method](../web-http/Web-HTTP-Reference-Methods-GET--ad23c6f3bd.md) · [HEAD request method](../web-http/Web-HTTP-Reference-Methods-HEAD--3f1e6df4e6.md) · [POST request method](../web-http/Web-HTTP-Reference-Methods-POST--c4c52dff3d.md) · [PUT request method](../web-http/Web-HTTP-Reference-Methods-PUT--e2f7affe00.md) · [200 OK](../web-http/Web-HTTP-Reference-Status-200--6a89325454.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Glossary/HTTP_Content) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/glossary/http_content/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/glossary/http_content/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `glossary-definition`

## Reference text

In HTTP messages, the **content** describes the 'information' conveyed in the message body (which follows the header section), after any message framing from HTTP/1.1 chunked transfer encoding has been removed.
This was referred to as a "payload" in HTTP/1.1, but message "content" distinguishes from frame payloads in HTTP/2 and HTTP/3 where the data in a single frame could be header data, body data, or other control information.

The purpose of message content in HTTP requests and responses depends on the request method and response status code.
For example, in a [PUT](../web-http/Web-HTTP-Reference-Methods-PUT--e2f7affe00.md) request, the content represents the desired state of the resource, but in a [POST](../web-http/Web-HTTP-Reference-Methods-POST--c4c52dff3d.md) request, it is information to be processed.
A [200 OK](../web-http/Web-HTTP-Reference-Status-200--6a89325454.md) response to a [GET](../web-http/Web-HTTP-Reference-Methods-GET--ad23c6f3bd.md) request shows the current state of the resource, while an error response describes the error.

Some responses, like those to [HEAD](../web-http/Web-HTTP-Reference-Methods-HEAD--3f1e6df4e6.md) requests or [204 No Content](../web-http/Web-HTTP-Reference-Status-204--6772c75135.md) and [304 Not Modified](../web-http/Web-HTTP-Reference-Status-204--6772c75135.md) status codes, do not include content at all.

In the following HTTP/1.1 response, the message body contains the content `Mozilla Developer Network`:

```http
HTTP/1.1 200 OK
Content-Type: text/plain

Mozilla Developer Network
```

In the next HTTP/1.1 response, transfer encoding encodes the data into chunks.
The content is still `Mozilla Developer Network` in the end, but the message body includes different message data to separate the chunks:

```http
HTTP/1.1 200 OK
Content-Type: text/plain
Transfer-Encoding: chunked

7\r\n
Mozilla\r\n
9\r\n
Developer\r\n
7\r\n
Network\r\n
0\r\n
\r\n
```

## See also

- [Content-Location](../web-http/Web-HTTP-Reference-Headers-Content-Location--1ee68d7f6e.md)
- [413 Content Too Large](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status/413)
- [Content header](https://developer.mozilla.org/en-US/docs/Glossary/Content%20header)
- [RFC 9110, section 6.4: Content](https://httpwg.org/specs/rfc9110.html#rfc.section.6.4) (obsoletes [RFC 7231](https://datatracker.ietf.org/doc/html/rfc7231#section-3.3) Payload Semantics)
  - [Changes from RFC 7231](https://httpwg.org/specs/rfc9110.html#changes.from.rfc.7231)
