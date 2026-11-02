---
title: MDN — CORS-safelisted request header
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Glossary/CORS-safelisted_request_header
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 4041aa787e7578f17351b31f3b95411289bffb62bc196c31625c826dfaf02dc8
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 198
---

# MDN — CORS-safelisted request header

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CORS](Glossary-CORS--da176def7b.md) · [HTTP headers](../web-http/Web-HTTP-Reference-Headers--37f11ec82c.md) · [Accept header](../web-http/Web-HTTP-Reference-Headers-Accept--9b35a58863.md) · [Accept-Language header](../web-http/Web-HTTP-Reference-Headers-Accept-Language--12b7491af4.md) · [Access-Control-Allow-Headers header](../web-http/Web-HTTP-Reference-Headers-Access-Control-Allow-Headers--a9125fc65f.md) · [Content-Language header](../web-http/Web-HTTP-Reference-Headers-Content-Language--3ea3298af8.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Glossary/CORS-safelisted_request_header) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/glossary/cors-safelisted_request_header/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/glossary/cors-safelisted_request_header/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `glossary-definition`

## Reference text

A [**CORS-safelisted request header**](https://fetch.spec.whatwg.org/#cors-safelisted-request-header) (also known as "simple header") is one of the following [HTTP headers](../web-http/Web-HTTP-Reference-Headers--37f11ec82c.md):

- [Accept](../web-http/Web-HTTP-Reference-Headers-Accept--9b35a58863.md)
- [Accept-Language](../web-http/Web-HTTP-Reference-Headers-Accept-Language--12b7491af4.md)
- [Content-Language](../web-http/Web-HTTP-Reference-Headers-Content-Language--3ea3298af8.md)
- [Content-Type](../web-http/Web-HTTP-Reference-Headers-Content-Type--a54bfbf41d.md)
- [Range](../web-http/Web-HTTP-Reference-Headers-Range--12573fa401.md)

When containing only these headers (and values that meet the additional requirements laid out below), a request doesn't need to send a [preflight request](https://developer.mozilla.org/en-US/docs/Glossary/preflight%20request) in the context of [CORS](Glossary-CORS--da176def7b.md).

You can safelist more headers using the [Access-Control-Allow-Headers](../web-http/Web-HTTP-Reference-Headers-Access-Control-Allow-Headers--a9125fc65f.md) header and also list the above headers there to circumvent the following additional restrictions.

## Additional restrictions

CORS-safelisted headers must also fulfill the following requirements in order to be a CORS-safelisted request header:

- [Accept-Language](../web-http/Web-HTTP-Reference-Headers-Accept-Language--12b7491af4.md) and [Content-Language](../web-http/Web-HTTP-Reference-Headers-Content-Language--3ea3298af8.md) can only have values consisting of `0-9`, `A-Z`, `a-z`, space or `*,-.;=`.
- [Accept](../web-http/Web-HTTP-Reference-Headers-Accept--9b35a58863.md) and [Content-Type](../web-http/Web-HTTP-Reference-Headers-Content-Type--a54bfbf41d.md) can't contain a _CORS-unsafe request header byte_: `0x00-0x1F` (except for `0x09 (HT)`, which is allowed), `"():<>?@[\]{}`, and `0x7F (DEL)`.
- [Content-Type](../web-http/Web-HTTP-Reference-Headers-Content-Type--a54bfbf41d.md) needs to have a MIME type of its parsed value (ignoring parameters) of either `application/x-www-form-urlencoded`, `multipart/form-data`, or `text/plain`.
- [Range](../web-http/Web-HTTP-Reference-Headers-Range--12573fa401.md) needs to have a value of a single byte range in the form of `bytes=[0-9]+-[0-9]*`.
  See the [Range](../web-http/Web-HTTP-Reference-Headers-Range--12573fa401.md) header documentation for more details.
- For any header: the value's length can't be greater than 128.

## See also

- Related glossary terms:
  - [CORS-safelisted response header](https://developer.mozilla.org/en-US/docs/Glossary/CORS-safelisted%20response%20header)
  - [Forbidden request header](https://developer.mozilla.org/en-US/docs/Glossary/Forbidden%20request%20header)
  - [Request header](https://developer.mozilla.org/en-US/docs/Glossary/Request%20header)
