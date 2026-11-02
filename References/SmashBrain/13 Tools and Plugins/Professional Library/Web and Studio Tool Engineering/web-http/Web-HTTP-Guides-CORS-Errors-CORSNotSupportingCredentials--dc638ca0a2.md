---
title: 'MDN — Reason: Credential is not supported if the CORS header ''Access-Control-Allow-Origin''
  is ''*'''
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/CORS/Errors/CORSNotSupportingCredentials
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: d8145939ff3e864a0c5d71a7c335b9d32cc9edcb9c935d6a4615f5f8aea45b94
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 162
---

# MDN — Reason: Credential is not supported if the CORS header 'Access-Control-Allow-Origin' is '*'

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CORS](../glossary/Glossary-CORS--da176def7b.md) · [Fetch API](../web-api/Web-API-Fetch_API--d5bc7c93f8.md) · [Request: credentials property](../web-api/Web-API-Request-credentials--6a56f4f003.md) · [Server-sent events](../web-api/Web-API-Server-sent_events--10884bcbe8.md) · [XMLHttpRequest](../web-api/Web-API-XMLHttpRequest--5aa22a9d3f.md) · [XMLHttpRequest: withCredentials property](../web-api/Web-API-XMLHttpRequest-withCredentials--7f29627b19.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/CORS/Errors/CORSNotSupportingCredentials) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/guides/cors/errors/corsnotsupportingcredentials/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/guides/cors/errors/corsnotsupportingcredentials/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `http-cors-error`

## Reference text

## Reason

```plain
Reason: Credential is not supported if the CORS header 'Access-Control-Allow-Origin' is '*'
```

## What went wrong?

The [CORS](../glossary/Glossary-CORS--da176def7b.md) request was attempted with the credentials flag set, but the server is configured using the wildcard (`"*"`) as the value of [Access-Control-Allow-Origin](Web-HTTP-Reference-Headers-Access-Control-Allow-Origin--35bf33a11b.md), which doesn't allow the use of credentials.

To correct this problem on the client side, ensure that the credentials flag's value is `false` when issuing your CORS request.

- If using the [Fetch API](../web-api/Web-API-Fetch_API--d5bc7c93f8.md), make sure [Request.credentials](../web-api/Web-API-Request-credentials--6a56f4f003.md) is `"omit"`.
- If the request is being issued using [XMLHttpRequest](../web-api/Web-API-XMLHttpRequest--5aa22a9d3f.md), make sure you're not setting [withCredentials](../web-api/Web-API-XMLHttpRequest-withCredentials--7f29627b19.md) to `true`.
- If using [Server-sent events](../web-api/Web-API-Server-sent_events--10884bcbe8.md), make sure [EventSource.withCredentials](https://developer.mozilla.org/en-US/docs/Web/API/EventSource/withCredentials) is `false` (it's the default value).

If, instead, you need to adjust the server's behavior, you'll need to change the value of `Access-Control-Allow-Origin` to grant access to the origin from which the client is loaded.

## See also

- [CORS errors](Web-HTTP-Guides-CORS-Errors--f7ef0a0013.md)
- Glossary: [CORS](../glossary/Glossary-CORS--da176def7b.md)
- [CORS introduction](Web-HTTP-Guides-CORS--171fb169f5.md)
