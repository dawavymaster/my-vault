---
title: 'MDN — Reason: CORS request not HTTP'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/CORS/Errors/CORSRequestNotHttp
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 9f200dfd123f833ab59c6c80a399487470a5b6f79e2e3c0897ea4d0863b4253f
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 286
---

# MDN — Reason: CORS request not HTTP

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CORS](../glossary/Glossary-CORS--da176def7b.md) · [How do you set up a local testing server?](../learn_web_development/Learn_web_development-Howto-Tools_and_setup-set_up_a_local_testin--5a4a9d9eca.md) · [What is a URL?](../learn_web_development/Learn_web_development-Howto-Web_mechanics-What_is_a_URL--62aa68bb08.md) · [Using textures in WebGL](../web-api/Web-API-WebGL_API-Tutorial-Using_textures_in_WebGL--a6f8bdd733.md) · [Window: fetch() method](../web-api/Web-API-Window-fetch--920006feb5.md) · [XMLHttpRequest](../web-api/Web-API-XMLHttpRequest--5aa22a9d3f.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/CORS/Errors/CORSRequestNotHttp) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/guides/cors/errors/corsrequestnothttp/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/guides/cors/errors/corsrequestnothttp/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `http-cors-error`

## Reference text

## Reason

```plain
Reason: CORS request not HTTP
```

## What went wrong?

[CORS](../glossary/Glossary-CORS--da176def7b.md) requests may only use the HTTP or HTTPS URL scheme, but the URL specified by the request is of a different type.
This often occurs if the URL specifies a local file, using the `file:///` scheme.

To fix this problem, make sure you use HTTPS URLs when issuing requests involving CORS, such as [fetch()](../web-api/Web-API-Window-fetch--920006feb5.md), [XMLHttpRequest](../web-api/Web-API-XMLHttpRequest--5aa22a9d3f.md), Web Fonts (`@font-face`), and [WebGL textures](../web-api/Web-API-WebGL_API-Tutorial-Using_textures_in_WebGL--a6f8bdd733.md), and XSL stylesheets.

### Loading a local file

Local files from the same directory and subdirectories were historically treated as being from the [same origin](../web-security/Web-Security-Defenses-Same-origin_policy--4710be36ce.md).
This meant that a file and all its resources could be loaded from a local directory or subdirectory during testing, without triggering a CORS error.

Unfortunately this had security implications, as noted in this advisory: [CVE-2019-11730](https://www.mozilla.org/en-US/security/advisories/mfsa2019-21/#CVE-2019-11730).
Many browsers, including Firefox and Chrome, now treat all local files as having _opaque origins_ (by default).
As a result, loading a local file with included local resources will now result in CORS errors.

Developers who need to perform local testing should now [set up a local server](../learn_web_development/Learn_web_development-Howto-Tools_and_setup-set_up_a_local_testin--5a4a9d9eca.md).
As all files are served from the same scheme and domain (`localhost`) they all have the same origin, and do not trigger cross-origin errors.

> [!NOTE]
> This change is in line with the [URL specification](https://url.spec.whatwg.org/#origin), which leaves the origin behavior for files to the implementation, but recommends that file origins are treated as opaque if in doubt.

## See also

- [CORS errors](Web-HTTP-Guides-CORS-Errors--f7ef0a0013.md)
- [CORS introduction](Web-HTTP-Guides-CORS--171fb169f5.md)
- [What is a URL?](../learn_web_development/Learn_web_development-Howto-Web_mechanics-What_is_a_URL--62aa68bb08.md)
