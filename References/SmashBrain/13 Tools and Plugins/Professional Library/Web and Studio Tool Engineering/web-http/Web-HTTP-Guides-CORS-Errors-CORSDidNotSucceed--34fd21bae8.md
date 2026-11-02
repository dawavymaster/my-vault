---
title: 'MDN — Reason: CORS request did not succeed'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/CORS/Errors/CORSDidNotSucceed
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 64f850c1ffbe2d87dec538780dafea4ffe028da5745aecb949c9b6805fc3ab8f
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 305
---

# MDN — Reason: CORS request did not succeed

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CORS](../glossary/Glossary-CORS--da176def7b.md) · [HTTP](../glossary/Glossary-HTTP--6db631c8fe.md) · [Transport Layer Security (TLS)](../glossary/Glossary-TLS--e0a20952b0.md) · [Cross-Origin Resource Sharing (CORS)](Web-HTTP-Guides-CORS--171fb169f5.md) · [CORS errors](Web-HTTP-Guides-CORS-Errors--f7ef0a0013.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/CORS/Errors/CORSDidNotSucceed) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/guides/cors/errors/corsdidnotsucceed/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/guides/cors/errors/corsdidnotsucceed/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `http-cors-error`

## Reference text

## Reason

```plain
Reason: CORS request did not succeed
```

## What went wrong?

The [HTTP](../glossary/Glossary-HTTP--6db631c8fe.md) request which makes use of CORS failed because the HTTP connection failed at either the network or protocol level. The error is not directly related to CORS, but is a fundamental network error of some kind.

In many cases, it is caused by a browser plugin (e.g., an ad blocker or privacy protector) blocking the request.

## How to fix

- Check DevTools > Network to see whether the request failed due to DNS resolution, a timeout, a connection being refused, or a TLS handshake error.
- Disable browser extensions or try a private browsing window, as ad blockers, firewalls, and privacy tools can block network requests.
- Fix certificate or [TLS](../glossary/Glossary-TLS--e0a20952b0.md) issues, such as expired or invalid certificates.
- Avoid mixed content: if the page is loaded over HTTPS, requests to HTTP resources can fail.
  Serve the API over HTTPS instead.
- Confirm that the server is responding correctly and that the endpoint returns a response.

If you are using a local dev server, ensure that the correct scheme and port are used and that the service is running.

Other possible causes include:

- Trying to access an `https` resource that has an invalid certificate will cause this error.
- Trying to access an `http` resource from a page with an `https` origin will also cause this error.
- From Firefox 68 to Firefox 84, `https` pages were not permitted to access `http://localhost`.
  This has been changed with [Bug 1488740](https://bugzil.la/1488740).
- The server did not respond to the actual request (even if it responded to the [Preflight request](https://developer.mozilla.org/en-US/docs/Glossary/Preflight%20request)).
  One scenario might be an HTTP service being developed that panicked without returning any data.
- The window is in "Private Browsing" mode (which may have security requirements that could block a CORS request).

## See also

- [CORS errors](Web-HTTP-Guides-CORS-Errors--f7ef0a0013.md)
- Glossary: [CORS](../glossary/Glossary-CORS--da176def7b.md)
- [CORS introduction](Web-HTTP-Guides-CORS--171fb169f5.md)
