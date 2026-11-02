---
title: 'MDN — Reason: invalid token ''xyz'' in CORS header ''Access-Control-Allow-Methods'''
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/CORS/Errors/CORSInvalidAllowMethod
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 9490562feaedcacb97ecec15ac66625728427047f83cf713b8e6524a2ea0e3da
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 184
---

# MDN — Reason: invalid token 'xyz' in CORS header 'Access-Control-Allow-Methods'

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CORS](../glossary/Glossary-CORS--da176def7b.md) · [Cross-Origin Resource Sharing (CORS)](Web-HTTP-Guides-CORS--171fb169f5.md) · [CORS errors](Web-HTTP-Guides-CORS-Errors--f7ef0a0013.md) · [HTTP request methods](Web-HTTP-Reference-Methods--8deb07e25e.md) · [GET request method](Web-HTTP-Reference-Methods-GET--ad23c6f3bd.md) · [HEAD request method](Web-HTTP-Reference-Methods-HEAD--3f1e6df4e6.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/CORS/Errors/CORSInvalidAllowMethod) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/guides/cors/errors/corsinvalidallowmethod/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/guides/cors/errors/corsinvalidallowmethod/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `http-cors-error`

## Reference text

## Reason

```plain
Reason: invalid token 'xyz' in CORS header 'Access-Control-Allow-Methods'
```

## What went wrong?

The response to the [CORS](../glossary/Glossary-CORS--da176def7b.md) request that was sent by the server includes
an [Access-Control-Allow-Methods](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Access-Control-Allow-Methods) header which includes at least one
invalid method name.

The `Access-Control-Allow-Methods` header is sent by the server to let the
client know what [HTTP request methods](Web-HTTP-Reference-Methods--8deb07e25e.md) it
supports for CORS requests. The header's value is a comma-delineated string of HTTP
method names, such as [GET](Web-HTTP-Reference-Methods-GET--ad23c6f3bd.md), [POST](Web-HTTP-Reference-Methods-POST--c4c52dff3d.md), or
[HEAD](Web-HTTP-Reference-Methods-HEAD--3f1e6df4e6.md). If any of the specified values are not recognized by the client
[user agent](https://developer.mozilla.org/en-US/docs/Glossary/user%20agent), this error occurs.

This is a problem that most likely can only be fixed on the server side, by modifying
the server's configuration to no longer send the invalid or unknown method name with the
`Access-Control-Allow-Methods` header. It may also be worth checking to
ensure that the user agent or HTTP library you're using on the client is up-to-date.

## See also

- [CORS errors](Web-HTTP-Guides-CORS-Errors--f7ef0a0013.md)
- Glossary: [CORS](../glossary/Glossary-CORS--da176def7b.md)
- [CORS introduction](Web-HTTP-Guides-CORS--171fb169f5.md)
- [HTTP request methods](Web-HTTP-Reference-Methods--8deb07e25e.md)
