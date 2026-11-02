---
title: MDN — Representation header
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Glossary/Representation_header
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: f988fbe2774eb1c338390577aa823d9d6d8fcd4000b67c36a5cc0524130d0af9
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 261
---

# MDN — Representation header

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [HTTP header](Glossary-HTTP_header--5ed89960de.md) · [HTTP conditional requests](../web-http/Web-HTTP-Guides-Conditional_requests--c7a11c1f9d.md) · [Content negotiation](../web-http/Web-HTTP-Guides-Content_negotiation--115f3a92cb.md) · [HTTP headers](../web-http/Web-HTTP-Reference-Headers--37f11ec82c.md) · [Content-Digest header](../web-http/Web-HTTP-Reference-Headers-Content-Digest--2475aad0ac.md) · [Content-Encoding header](../web-http/Web-HTTP-Reference-Headers-Content-Encoding--943fa9c90b.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Glossary/Representation_header) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/glossary/representation_header/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/glossary/representation_header/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `glossary-definition`

## Reference text

A **representation header** (or 'representation metadata') is an [HTTP header](Glossary-HTTP_header--5ed89960de.md) that describes how to interpret the data contained in the message.

For example, the content in a particular message might be encoded for transport, the whole resource might be formatted as a particular media type such as XML, JSON, HTML or Markdown, localized to a particular written language or geographical region, and/or compressed using a particular algorithm.
The representation headers allow the underlying data to be extracted and understood.
The underlying resource is semantically the same in each case, but its representation is different.

While representations are different forms of resources, representations can themselves also be transmitted in various forms: an HTTP message frames (cf., e.g., HTTP/1.1's [Transfer-Encoding](../web-http/Web-HTTP-Reference-Headers-Transfer-Encoding--d9e8c7b447.md)), a particular stream of octets (cf., e.g., [Content-Range](../web-http/Web-HTTP-Reference-Headers-Content-Range--76e47a31af.md)) derived from the _selected representation_.

Clients specify the formats that they prefer to be sent during [Content Negotiation](../web-http/Web-HTTP-Guides-Content_negotiation--115f3a92cb.md) (using `Accept-*` headers), and the representation headers tell the client the format of the _selected representation_ they received.

Representation headers may be present in both HTTP request and response messages with various methods.
If sent as a response to a `HEAD` request, they describe the body content representation that _would_ be selected if the resource was requested with a `GET` request.

Representation headers include:

- [Content-Length](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Content-Length)
- [Content-Range](../web-http/Web-HTTP-Reference-Headers-Content-Range--76e47a31af.md)
- [Content-Type](../web-http/Web-HTTP-Reference-Headers-Content-Type--a54bfbf41d.md)
- [Content-Encoding](../web-http/Web-HTTP-Reference-Headers-Content-Encoding--943fa9c90b.md)
- [Content-Location](../web-http/Web-HTTP-Reference-Headers-Content-Location--1ee68d7f6e.md)
- [Content-Language](../web-http/Web-HTTP-Reference-Headers-Content-Language--3ea3298af8.md)

- Validators used in [conditional requests](../web-http/Web-HTTP-Guides-Conditional_requests--c7a11c1f9d.md), such as:
  - [Last-Modified](../web-http/Web-HTTP-Reference-Headers-Last-Modified--3ce5372a86.md)
  - [ETag](../web-http/Web-HTTP-Reference-Headers-ETag--fa929a4aeb.md)

Representation headers are not mutually exclusive with [content headers](https://developer.mozilla.org/en-US/docs/Glossary/Content%20header).

## See also

- Related glossary terms:
  - [Content header](https://developer.mozilla.org/en-US/docs/Glossary/Content%20header)
- [RFC 9110, section 3.2: Representations](https://httpwg.org/specs/rfc9110.html#representations)
- [List of all HTTP headers](../web-http/Web-HTTP-Reference-Headers--37f11ec82c.md)
- [Repr-Digest](../web-http/Web-HTTP-Reference-Headers-Repr-Digest--c71c5bb57a.md), [Want-Repr-Digest](../web-http/Web-HTTP-Reference-Headers-Want-Repr-Digest--3e0a387c02.md)
- [Content-Digest](../web-http/Web-HTTP-Reference-Headers-Content-Digest--2475aad0ac.md), [Want-Content-Digest](../web-http/Web-HTTP-Reference-Headers-Want-Content-Digest--faa9b8da7d.md)
