---
title: MDN — HTTP/2
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Glossary/HTTP_2
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 19db28fb1723e00bbc33e480c390e9ec0a56898c2dbb7a64e01c830970783a4c
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 211
---

# MDN — HTTP/2

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [HTTP](Glossary-HTTP--6db631c8fe.md) · [`rel="preload"` HTML attribute value](../web-html/Web-HTML-Reference-Attributes-rel-preload--9268e8a2cd.md) · [HTTP: Hypertext Transfer Protocol](../web-http/Web-HTTP--b32a60486b.md) · [103 Early Hints](../web-http/Web-HTTP-Reference-Status-103--0b4235e2fc.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Glossary/HTTP_2) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/glossary/http_2/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/glossary/http_2/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `glossary-definition`

## Reference text

**HTTP/2** is a major revision of the [HTTP network protocol](../web-http/Web-HTTP--b32a60486b.md).

The primary goals for HTTP/2 are to reduce [latency](https://developer.mozilla.org/en-US/docs/Glossary/latency) and [head-of-line blocking](https://developer.mozilla.org/en-US/docs/Glossary/head%20of%20line%20blocking), by enabling full request and response multiplexing and support for request prioritization, and to minimize protocol overhead via efficient compression of HTTP header fields (HPACK).

HTTP/2 also introduced a mechanism called Server Push, which allowed a server to send resources to a client in anticipation that the client would need them very soon.
Server Push proved tricky to implement in practice, and has been removed from most major browser engines.
It has been replaced by alternative methods such as [`rel="preload"`](../web-html/Web-HTML-Reference-Attributes-rel-preload--9268e8a2cd.md) and [103 Early hints](../web-http/Web-HTTP-Reference-Status-103--0b4235e2fc.md).

HTTP/2 does not modify the semantics of HTTP, meaning the core concepts found in HTTP/1.1, such as methods, status codes, URIs, and header fields, remain the same.
Instead, HTTP/2 modifies how the data is formatted (framed) and transported between the client and server, both of which manage the entire process, and hides protocol complexity within a framing layer.
As a result, all existing applications can be delivered over the protocol without modification.

## See also

- [HTTP](../web-http/Web-HTTP--b32a60486b.md) on MDN
- Related glossary terms:
  - [HTTP](Glossary-HTTP--6db631c8fe.md)
  - [Latency](https://developer.mozilla.org/en-US/docs/Glossary/Latency), [Head-of-line blocking](https://developer.mozilla.org/en-US/docs/Glossary/head%20of%20line%20blocking)
- [RFC 7540](https://www.rfc-editor.org/rfc/rfc7540.html)
- [HTTP/2](https://en.wikipedia.org/wiki/HTTP/2) on Wikipedia
