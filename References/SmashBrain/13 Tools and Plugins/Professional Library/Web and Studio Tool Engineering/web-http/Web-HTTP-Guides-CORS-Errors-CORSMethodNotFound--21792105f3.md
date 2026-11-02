---
title: 'MDN — Reason: Did not find method in CORS header ''Access-Control-Allow-Methods'''
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/CORS/Errors/CORSMethodNotFound
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: a84da8393bb9d0f682145857dad9cb9d557ea0a45daa82bef2226ac9058f951e
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 192
---

# MDN — Reason: Did not find method in CORS header 'Access-Control-Allow-Methods'

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CORS](../glossary/Glossary-CORS--da176def7b.md) · [Cross-Origin Resource Sharing (CORS)](Web-HTTP-Guides-CORS--171fb169f5.md) · [CORS errors](Web-HTTP-Guides-CORS-Errors--f7ef0a0013.md) · [Reason: invalid token 'xyz' in CORS header 'Access-Control-Allow-Methods'](Web-HTTP-Guides-CORS-Errors-CORSInvalidAllowMethod--9718c8ffb7.md) · [HTTP request methods](Web-HTTP-Reference-Methods--8deb07e25e.md) · [PUT request method](Web-HTTP-Reference-Methods-PUT--e2f7affe00.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/CORS/Errors/CORSMethodNotFound) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/guides/cors/errors/corsmethodnotfound/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/guides/cors/errors/corsmethodnotfound/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `http-cors-error`

## Reference text

## Reason

```plain
Reason: Did not find method in CORS header 'Access-Control-Allow-Methods'
```

## What went wrong?

The HTTP method being used by the [CORS](../glossary/Glossary-CORS--da176def7b.md) request is not included in the
list of methods specified by the response's
[Access-Control-Allow-Methods](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Access-Control-Allow-Methods) header. This header specifies a
comma-delimited list of the HTTP methods which may be used when using CORS to access
the URL specified in the request; if the request is using any other method, this error
occurs.

For example, if the response includes:

```http
Access-Control-Allow-Methods: GET,HEAD,POST
```

Trying to use a [PUT](Web-HTTP-Reference-Methods-PUT--e2f7affe00.md) request will fail with this error.

Make sure your code only uses the permitted HTTP methods when accessing the service.

> [!NOTE]
> If the server includes any unrecognized or undefined method names in its `Access-Control-Allow-methods` header, a different error occurs: [Reason: invalid token 'xyz' in CORS header 'Access-Control-Allow-Methods'](Web-HTTP-Guides-CORS-Errors-CORSInvalidAllowMethod--9718c8ffb7.md).

If the server is not under your control, see [Client-side considerations](Web-HTTP-Guides-CORS-Errors--f7ef0a0013.md) for alternative approaches.

## See also

- [CORS errors](Web-HTTP-Guides-CORS-Errors--f7ef0a0013.md)
- Glossary: [CORS](../glossary/Glossary-CORS--da176def7b.md)
- [CORS introduction](Web-HTTP-Guides-CORS--171fb169f5.md)
- [HTTP request methods](Web-HTTP-Reference-Methods--8deb07e25e.md)
