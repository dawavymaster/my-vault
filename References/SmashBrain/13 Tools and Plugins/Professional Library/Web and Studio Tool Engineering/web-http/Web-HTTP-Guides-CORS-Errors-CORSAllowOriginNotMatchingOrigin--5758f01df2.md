---
title: 'MDN — Reason: CORS header ''Access-Control-Allow-Origin'' does not match ''xyz'''
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/CORS/Errors/CORSAllowOriginNotMatchingOrigin
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 5b3b5008034742387c1c645f92a3c58d70f112bb0be2b24239b6d303e2da0238
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 191
---

# MDN — Reason: CORS header 'Access-Control-Allow-Origin' does not match 'xyz'

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CORS](../glossary/Glossary-CORS--da176def7b.md) · [Cross-Origin Resource Sharing (CORS)](Web-HTTP-Guides-CORS--171fb169f5.md) · [CORS errors](Web-HTTP-Guides-CORS-Errors--f7ef0a0013.md) · [Access-Control-Allow-Origin header](Web-HTTP-Reference-Headers-Access-Control-Allow-Origin--35bf33a11b.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/CORS/Errors/CORSAllowOriginNotMatchingOrigin) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/guides/cors/errors/corsalloworiginnotmatchingorigin/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/guides/cors/errors/corsalloworiginnotmatchingorigin/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `http-cors-error`

## Reference text

## Reason

```plain
Reason: CORS header 'Access-Control-Allow-Origin' does not match 'xyz'
```

## What went wrong?

The origin making the request does not match the origin permitted by the [Access-Control-Allow-Origin](Web-HTTP-Reference-Headers-Access-Control-Allow-Origin--35bf33a11b.md) header. This error can also occur if the response includes more than one `Access-Control-Allow-Origin` header.

If the service your code is accessing uses a CORS request under your control, make
sure it is configured to include your origin in its `Access-Control-Allow-Origin` header. In addition, confirm that only one such header is
included in responses, and that it includes only a single origin.

For example, in Apache, add a line such as the following to the server's configuration
(within the appropriate `<Directory>`, `<Location>`,
`<Files>`, or `<VirtualHost>` section). The
configuration is typically found in a `.conf` file (`httpd.conf`
and `apache.conf` are common names for these), or in an
`.htaccess` file.

> [!WARNING]
> You must include the HTTPS or HTTP protocol as part of the origin.

```apacheconf
Header set Access-Control-Allow-Origin 'origin'
```

For Nginx, the command to set up this header is:

```nginx
add_header 'Access-Control-Allow-Origin' 'origin'
```

## See also

- [CORS errors](Web-HTTP-Guides-CORS-Errors--f7ef0a0013.md)
- Glossary: [CORS](../glossary/Glossary-CORS--da176def7b.md)
- [CORS introduction](Web-HTTP-Guides-CORS--171fb169f5.md)
- [Enable CORS: I want to add CORS support to my server](https://enable-cors.org/server.html)
