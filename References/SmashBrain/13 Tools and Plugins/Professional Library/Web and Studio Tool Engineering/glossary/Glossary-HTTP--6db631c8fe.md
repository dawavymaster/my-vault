---
title: MDN — HTTP
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Glossary/HTTP
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 6298db9f65d3e44a5a9e4fd22ee97260075d5572b4ba6b4978ccedef1c8ce7f8
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 165
---

# MDN — HTTP

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [HTTP/2](Glossary-HTTP_2--1b29724c74.md) · [Transport Layer Security (TLS)](Glossary-TLS--e0a20952b0.md) · [Window: fetch() method](../web-api/Web-API-Window-fetch--920006feb5.md) · [HTTP: Hypertext Transfer Protocol](../web-http/Web-HTTP--b32a60486b.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Glossary/HTTP) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/glossary/http/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/glossary/http/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `glossary-definition`

## Reference text

The HyperText Transfer Protocol (**HTTP**) is the underlying network [protocol](https://developer.mozilla.org/en-US/docs/Glossary/protocol) that enables transfer of hypermedia documents on the [Web](https://developer.mozilla.org/en-US/docs/Glossary/World%20Wide%20Web), typically between a browser and a server so that humans can read them. The current version of the HTTP specification is called [HTTP/2](Glossary-HTTP_2--1b29724c74.md).

As part of a [URI](https://developer.mozilla.org/en-US/docs/Glossary/URI), the "http" within "http\://example.com/" is called a "scheme". Resources using the "http" scheme are typically transported over unencrypted connections using the HTTP protocol. The "https" scheme (as in "https\://developer.mozilla.org") indicates that a resource is transported using the HTTP protocol, but over a secure [TLS](Glossary-TLS--e0a20952b0.md) channel.

HTTP is textual (all communication is done in plain text) and stateless (no communication is aware of previous communications). This property makes it ideal for humans to read documents (websites) on the world wide web. However, HTTP can also be used as a basis for [REST](https://developer.mozilla.org/en-US/docs/Glossary/REST) web services from server to server or [fetch()](../web-api/Web-API-Window-fetch--920006feb5.md) requests within websites to make them more dynamic.

## See also

- [HTTP on MDN](../web-http/Web-HTTP--b32a60486b.md)
- [HTTP](https://en.wikipedia.org/wiki/Hypertext_Transfer_Protocol) on Wikipedia
