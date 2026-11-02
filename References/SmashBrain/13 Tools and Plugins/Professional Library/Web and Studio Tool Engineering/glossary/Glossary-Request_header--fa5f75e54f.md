---
title: MDN — Request header
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Glossary/Request_header
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 64e673c01eed0354c6231b0726f09fdfa2728cfa9860f2afa6efdf250b7767c9
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 151
---

# MDN — Request header

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CORS](Glossary-CORS--da176def7b.md) · [HTTP headers](../web-http/Web-HTTP-Reference-Headers--37f11ec82c.md) · [Accept header](../web-http/Web-HTTP-Reference-Headers-Accept--9b35a58863.md) · [Authorization header](../web-http/Web-HTTP-Reference-Headers-Authorization--9c85a2a5e5.md) · [Content-Type header](../web-http/Web-HTTP-Reference-Headers-Content-Type--a54bfbf41d.md) · [GET request method](../web-http/Web-HTTP-Reference-Methods-GET--ad23c6f3bd.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Glossary/Request_header) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/glossary/request_header/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/glossary/request_header/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `glossary-definition`

## Reference text

A **request header** is an [HTTP header](https://developer.mozilla.org/en-US/docs/Glossary/HTTP%20header) that can be used in an HTTP request to provide information about the request context, so that the server can tailor the response. For example, the [Accept-*](../web-http/Web-HTTP-Reference-Headers-Accept--9b35a58863.md) headers indicate the allowed and preferred formats of the response. Other headers can be used to supply authentication credentials (e.g., [Authorization](../web-http/Web-HTTP-Reference-Headers-Authorization--9c85a2a5e5.md)), to control caching, or to get information about the user agent or referrer, etc.

Not all headers that can appear in a request are referred to as _request headers_ by the specification. For example, the [Content-Type](../web-http/Web-HTTP-Reference-Headers-Content-Type--a54bfbf41d.md) header is referred to as a [representation header](https://developer.mozilla.org/en-US/docs/Glossary/representation%20header).

In addition, [CORS](Glossary-CORS--da176def7b.md) defines a subset of request headers as [simple headers](https://developer.mozilla.org/en-US/docs/Glossary/CORS-safelisted%20request%20header), request headers that are always considered authorized and are not explicitly listed in responses to [preflight](https://developer.mozilla.org/en-US/docs/Glossary/preflight%20request) requests.

The HTTP message below shows a few request headers after a [GET](../web-http/Web-HTTP-Reference-Methods-GET--ad23c6f3bd.md) request:

```http
GET /home.html HTTP/1.1
Host: developer.mozilla.org
User-Agent: Mozilla/5.0 (Macintosh; Intel Mac OS X 10.9; rv:50.0) Gecko/20100101 Firefox/50.0
Accept: text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8
Accept-Language: en-US,en;q=0.5
Accept-Encoding: gzip, deflate, br
Referer: https://developer.mozilla.org/testpage.html
Connection: keep-alive
Upgrade-Insecure-Requests: 1
If-Modified-Since: Mon, 18 Jul 2016 02:36:04 GMT
If-None-Match: "c561c68d0ba92bbeb8b0fff2a9199f722e3a621a"
Cache-Control: max-age=0
```

## See also

- [List of all HTTP headers](../web-http/Web-HTTP-Reference-Headers--37f11ec82c.md)
- [RFC 9110, section 6.3: Header Fields](https://httpwg.org/specs/rfc9110.html#header.fields)
