---
title: 'MDN — Reason: missing token ''xyz'' in CORS header ''Access-Control-Allow-Headers''
  from CORS preflight channel'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/CORS/Errors/CORSMissingAllowHeaderFromPreflight
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 16cb8b016e54ff1027fe1728ec84276f90e02f63f2f5d634349d044570515c8b
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 176
---

# MDN — Reason: missing token 'xyz' in CORS header 'Access-Control-Allow-Headers' from CORS preflight channel

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CORS](../glossary/Glossary-CORS--da176def7b.md) · [Cross-Origin Resource Sharing (CORS)](Web-HTTP-Guides-CORS--171fb169f5.md) · [CORS errors](Web-HTTP-Guides-CORS-Errors--f7ef0a0013.md) · [HTTP headers](Web-HTTP-Reference-Headers--37f11ec82c.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/CORS/Errors/CORSMissingAllowHeaderFromPreflight) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/guides/cors/errors/corsmissingallowheaderfrompreflight/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/guides/cors/errors/corsmissingallowheaderfrompreflight/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `http-cors-error`

## Reference text

## Reason

```plain
Reason: missing token 'xyz' in CORS header 'Access-Control-Allow-Headers' from CORS preflight channel
```

## What went wrong?

The `Access-Control-Allow-Headers` header is sent by the server to let the client know which headers it supports for [CORS](../glossary/Glossary-CORS--da176def7b.md) requests. The value of `Access-Control-Allow-Headers` should be a comma-delineated list of header names, such as `X-Custom-Information` or any of the standard but non-basic header names (which are always allowed).

This error occurs when attempting to preflight a header that is not expressly allowed (that is, it's not included in the list specified by the `Access-Control-Allow-Headers` header sent by the server). To fix this, the server needs to be updated so that it allows the indicated header, or you need to avoid using that header.

If the server is not under your control, see [Client-side considerations](Web-HTTP-Guides-CORS-Errors--f7ef0a0013.md) for alternative approaches.

## See also

- [CORS errors](Web-HTTP-Guides-CORS-Errors--f7ef0a0013.md)
- Glossary: [CORS](../glossary/Glossary-CORS--da176def7b.md)
- [CORS introduction](Web-HTTP-Guides-CORS--171fb169f5.md)
- [HTTP headers](Web-HTTP-Reference-Headers--37f11ec82c.md)
