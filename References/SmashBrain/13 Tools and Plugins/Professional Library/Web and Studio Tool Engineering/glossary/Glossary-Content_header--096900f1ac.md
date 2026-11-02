---
title: MDN — Content header
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Glossary/Content_header
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: dc1a3ceb8353d50d6e52a2d9ff1c712b51c3ca422b104213890db46fbbc42701
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 235
---

# MDN — Content header

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [HTTP headers](../web-http/Web-HTTP-Reference-Headers--37f11ec82c.md) · [Content-Encoding header](../web-http/Web-HTTP-Reference-Headers-Content-Encoding--943fa9c90b.md) · [Content-Range header](../web-http/Web-HTTP-Reference-Headers-Content-Range--76e47a31af.md) · [Content-Type header](../web-http/Web-HTTP-Reference-Headers-Content-Type--a54bfbf41d.md) · [Trailer header](../web-http/Web-HTTP-Reference-Headers-Trailer--d763087653.md) · [Transfer-Encoding header](../web-http/Web-HTTP-Reference-Headers-Transfer-Encoding--d9e8c7b447.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Glossary/Content_header) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/glossary/content_header/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/glossary/content_header/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `glossary-definition`

## Reference text

**Content headers** are the group of [HTTP headers](../web-http/Web-HTTP-Reference-Headers--37f11ec82c.md) that describe the content of the body of an HTTP message, after any message framing in the body has been removed.
They specifically describe the properties of the [message content](https://developer.mozilla.org/en-US/docs/Glossary/HTTP%20Content) that is conveyed in a particular message _as it is transported_, such as the length of the content, the transport encoding, which part of the resource is carried in the data (for multi-part messages), and message integrity checks.
They differ from the [Representation headers](https://developer.mozilla.org/en-US/docs/Glossary/Representation%20header), which describe the encoding, media type, language, and other characteristics of the resource, and allow the underlying data to be interpreted.

These headers were defined as "Payload headers" in [RFC 7231](https://www.rfc-editor.org/rfc/rfc7231.html), but are now referred to as "Content headers" because data contained in HTTP/2 and HTTP/3 frame payloads could be header data, body data, or other control information.
Later HTTP specifications don't mention "content headers" or expand on the list of relevant headers, but the semantics remain the same, so this way of classifying headers is still useful.

> [!NOTE]
> There is some overlap between content headers and [representation headers](https://developer.mozilla.org/en-US/docs/Glossary/Representation%20header).

These headers may be present in both HTTP request and response messages and include:

- [Content-Encoding](../web-http/Web-HTTP-Reference-Headers-Content-Encoding--943fa9c90b.md)
- [Content-Length](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Content-Length)
- [Content-Range](../web-http/Web-HTTP-Reference-Headers-Content-Range--76e47a31af.md)
- [Content-Type](../web-http/Web-HTTP-Reference-Headers-Content-Type--a54bfbf41d.md)
- [Trailer](../web-http/Web-HTTP-Reference-Headers-Trailer--d763087653.md)
- [Transfer-Encoding](../web-http/Web-HTTP-Reference-Headers-Transfer-Encoding--d9e8c7b447.md)

## See also

- [HTTP headers](../web-http/Web-HTTP-Reference-Headers--37f11ec82c.md)
- Related glossary terms:
  - [Representation header](https://developer.mozilla.org/en-US/docs/Glossary/Representation%20header)
  - [HTTP Content](https://developer.mozilla.org/en-US/docs/Glossary/HTTP%20Content)
- [RFC 9110, section 6.4.1: Content semantics](https://httpwg.org/specs/rfc9110.html#rfc.section.6.4.1), specifically [Appendix B.3.: Changes from RFC 7231](https://httpwg.org/specs/rfc9110.html#changes.from.rfc.7231)
- [RFC 7231, section 3.3: Payload Semantics](https://datatracker.ietf.org/doc/html/rfc7231#section-3.3)
