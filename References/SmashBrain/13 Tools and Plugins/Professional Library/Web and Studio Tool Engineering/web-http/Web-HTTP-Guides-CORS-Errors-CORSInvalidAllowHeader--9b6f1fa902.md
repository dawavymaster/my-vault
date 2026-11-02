---
title: 'MDN — Reason: invalid token ''xyz'' in CORS header ''Access-Control-Allow-Headers'''
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/CORS/Errors/CORSInvalidAllowHeader
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: d0d9e3a3b076480cf122ee10d50c2ee4f6ecf5a2d1c3a743aacb18fb41bac6a8
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 178
---

# MDN — Reason: invalid token 'xyz' in CORS header 'Access-Control-Allow-Headers'

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CORS](../glossary/Glossary-CORS--da176def7b.md) · [Cross-Origin Resource Sharing (CORS)](Web-HTTP-Guides-CORS--171fb169f5.md) · [CORS errors](Web-HTTP-Guides-CORS-Errors--f7ef0a0013.md) · [HTTP headers](Web-HTTP-Reference-Headers--37f11ec82c.md) · [Access-Control-Allow-Headers header](Web-HTTP-Reference-Headers-Access-Control-Allow-Headers--a9125fc65f.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/CORS/Errors/CORSInvalidAllowHeader) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/guides/cors/errors/corsinvalidallowheader/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/guides/cors/errors/corsinvalidallowheader/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `http-cors-error`

## Reference text

## Reason

```plain
Reason: invalid token 'xyz' in CORS header 'Access-Control-Allow-Headers'
```

## What went wrong?

The response to the [CORS](../glossary/Glossary-CORS--da176def7b.md) request that was sent by the server includes
an [Access-Control-Allow-Headers](Web-HTTP-Reference-Headers-Access-Control-Allow-Headers--a9125fc65f.md) header which includes at least one
invalid header name.

The `Access-Control-Allow-Headers` header is sent by the server in response
to a [preflight request](https://developer.mozilla.org/en-US/docs/Glossary/preflight%20request); it lets the client know which [HTTP headers](Web-HTTP-Reference-Headers--37f11ec82c.md) are permitted in CORS requests.
If the client [user agent](https://developer.mozilla.org/en-US/docs/Glossary/user%20agent) finds among the comma-delineated values
provided by the header any header name it does not recognize, this error occurs.

This is a problem that most likely can only be fixed on the server side, by modifying
the server's configuration to no longer send the invalid or unknown header name with the
`Access-Control-Allow-Headers` header. It may also be worth checking to
ensure that the user agent or HTTP library you're using on the client is up-to-date.

## See also

- [CORS errors](Web-HTTP-Guides-CORS-Errors--f7ef0a0013.md)
- Glossary: [CORS](../glossary/Glossary-CORS--da176def7b.md)
- [CORS introduction](Web-HTTP-Guides-CORS--171fb169f5.md)
- [HTTP headers](Web-HTTP-Reference-Headers--37f11ec82c.md)
