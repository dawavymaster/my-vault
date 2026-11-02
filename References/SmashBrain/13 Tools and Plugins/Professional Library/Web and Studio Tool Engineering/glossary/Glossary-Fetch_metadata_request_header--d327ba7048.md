---
title: MDN — Fetch metadata request header
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Glossary/Fetch_metadata_request_header
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 51e97d0cd82c4169813af809a1e98a9dcba976f3010c3cbd0d42fe5b845ea3b0
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 234
---

# MDN — Fetch metadata request header

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Cross-site request forgery (CSRF)](Glossary-CSRF--b408b798ab.md) · [HTTP header](Glossary-HTTP_header--5ed89960de.md) · [Fetch metadata](../web-http/Web-HTTP-Guides-Fetch_metadata--9e4201ba1a.md) · [HTTP headers](../web-http/Web-HTTP-Reference-Headers--37f11ec82c.md) · [Sec-Fetch-Dest header](../web-http/Web-HTTP-Reference-Headers-Sec-Fetch-Dest--6c2409483d.md) · [Sec-Fetch-Mode header](../web-http/Web-HTTP-Reference-Headers-Sec-Fetch-Mode--c92bdce6c1.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Glossary/Fetch_metadata_request_header) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/glossary/fetch_metadata_request_header/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/glossary/fetch_metadata_request_header/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `glossary-definition`

## Reference text

A **fetch metadata request header** is an [HTTP request header](https://developer.mozilla.org/en-US/docs/Glossary/Request%20header) that provides additional information about the context from which the request originated. This allows the server to make decisions about whether a request should be allowed based on where the request came from and how the resource will be used.

With this information a server can implement a resource isolation policy, allowing external sites to request only those resources that are intended for sharing, and that are used appropriately. This approach can help mitigate common cross-site web vulnerabilities such as [CSRF](Glossary-CSRF--b408b798ab.md), Cross-site Script Inclusion (XSSI), timing attacks, and cross-origin information leaks.

These headers are prefixed with `Sec-`, and hence are [forbidden request headers](https://developer.mozilla.org/en-US/docs/Glossary/Forbidden%20request%20header). As such, they cannot be modified from JavaScript.

The fetch metadata request headers are:

- [Sec-Fetch-Site](../web-http/Web-HTTP-Reference-Headers-Sec-Fetch-Site--d9cd0935b5.md)
- [Sec-Fetch-Mode](../web-http/Web-HTTP-Reference-Headers-Sec-Fetch-Mode--c92bdce6c1.md)
- [Sec-Fetch-User](../web-http/Web-HTTP-Reference-Headers-Sec-Fetch-User--a61455f342.md)
- [Sec-Fetch-Dest](../web-http/Web-HTTP-Reference-Headers-Sec-Fetch-Dest--6c2409483d.md)

The following request headers are not _strictly_ "fetch metadata request headers", as they are not in the same specification, but similarly provide information about the context of how a resource will be used.
A server might use them to modify its caching behavior, or the information that is returned:

- [Sec-Purpose](../web-http/Web-HTTP-Reference-Headers-Sec-Purpose--733961bb12.md)
- [Service-Worker-Navigation-Preload](../web-http/Web-HTTP-Reference-Headers-Service-Worker-Navigation-Preload--4b834f96ba.md)

## See also

- [Fetch metadata](../web-http/Web-HTTP-Guides-Fetch_metadata--9e4201ba1a.md)
- [Protect your resources from web attacks with Fetch Metadata](https://web.dev/articles/fetch-metadata) (web.dev)
- [Fetch Metadata Request Headers playground](https://secmetadata.appspot.com/) (secmetadata.appspot.com)
- [List of all HTTP headers](../web-http/Web-HTTP-Reference-Headers--37f11ec82c.md)
- [List of all HTTP headers > Fetch metadata request headers](../web-http/Web-HTTP-Reference-Headers--37f11ec82c.md)
- Related glossary terms:
  - [Representation header](https://developer.mozilla.org/en-US/docs/Glossary/Representation%20header)
  - [HTTP header](Glossary-HTTP_header--5ed89960de.md)
  - [Response header](https://developer.mozilla.org/en-US/docs/Glossary/Response%20header)
  - [Request header](https://developer.mozilla.org/en-US/docs/Glossary/Request%20header)
