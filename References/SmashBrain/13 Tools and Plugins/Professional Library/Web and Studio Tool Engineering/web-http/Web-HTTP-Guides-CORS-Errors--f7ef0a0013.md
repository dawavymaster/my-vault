---
title: MDN — CORS errors
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/CORS/Errors
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 740eb36d1a749716a1c627a9f37014af6b524ae2963d696525e375a5f664fa4e
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 1323
---

# MDN — CORS errors

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CORS](../glossary/Glossary-CORS--da176def7b.md) · [CORS-safelisted request header](../glossary/Glossary-CORS-safelisted_request_header--7469dd381f.md) · [Request: mode property](../web-api/Web-API-Request-mode--ccf8750b05.md) · [Response: type property](../web-api/Web-API-Response-type--e2e4755add.md) · [Window: fetch() method](../web-api/Web-API-Window-fetch--920006feb5.md) · [Use cross-origin images in a canvas](../web-html/Web-HTML-How_to-CORS_enabled_image--c7544e165a.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/CORS/Errors) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/guides/cors/errors/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/guides/cors/errors/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `landing-page`

## Reference text

[Cross-Origin Resource Sharing](Web-HTTP-Guides-CORS--171fb169f5.md) ([CORS](../glossary/Glossary-CORS--da176def7b.md)) is a standard that allows a server to relax the [same-origin policy](../web-security/Web-Security-Defenses-Same-origin_policy--4710be36ce.md). This is used to explicitly allow some cross-origin requests while rejecting others. For example, if a site offers an embeddable service, it may be necessary to relax certain restrictions. Setting up such a CORS configuration isn't necessarily easy and may present some challenges. In these pages, we'll look into some common CORS error messages and how to resolve them.

If the CORS configuration isn't set up correctly, the browser console will present an error like `"Cross-Origin Request Blocked: The Same Origin Policy disallows reading the remote resource at [some site]"` indicating that the request was blocked due to violating the CORS security rules. This might not necessarily be a set-up mistake, though. It's possible that the request is in fact intentionally being disallowed by the user's web application and remote external service. However, if the endpoint is meant to be available, some debugging is needed to succeed.

## Identifying a CORS issue

To understand the underlying issue with the CORS configuration, you need to find out which request is at fault and why. These steps may help you do so:

1. Navigate to the website or web app in question and open the [Developer Tools](https://firefox-source-docs.mozilla.org/devtools-user/index.html).
2. Now try to reproduce the failing transaction and check the [console](https://firefox-source-docs.mozilla.org/devtools-user/web_console/index.html) if you are seeing a CORS violation error message. It will probably look like this:

[Source image: Firefox console showing CORS error](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/CORS/Errors/cors-error2.png)

The text of the error message will be something similar to the following:

```plain
Cross-Origin Request Blocked: The Same Origin Policy disallows
reading the remote resource at https://some-url-here. (Reason:
additional information here).
```

> [!NOTE]
> For security reasons, specifics about what went wrong with a CORS request _are not available to JavaScript code_. All the code knows is that an error occurred. The only way to determine what specifically went wrong is to look at the browser's console for details.

## Client-side considerations

Most CORS errors can only be resolved on the server, because the server controls whether cross-origin access is allowed. However, there are some things you can do on the client side:

### Avoid triggering a preflight

Browsers send a [preflight request](Web-HTTP-Guides-CORS--171fb169f5.md) before the actual request when certain conditions are met (custom headers, methods other than `GET`/`HEAD`/`POST`, or non-simple content types). If the server does not handle preflight requests, you can restructure your request to qualify as a [simple request](Web-HTTP-Guides-CORS--171fb169f5.md):

- Use only `GET`, `HEAD`, or `POST` methods.
- Set only [CORS-safelisted request headers](../glossary/Glossary-CORS-safelisted_request_header--7469dd381f.md) (such as [Accept](Web-HTTP-Reference-Headers-Accept--9b35a58863.md), [Content-Language](Web-HTTP-Reference-Headers-Content-Language--3ea3298af8.md), or [Content-Type](Web-HTTP-Reference-Headers-Content-Type--a54bfbf41d.md)).
- Use only `application/x-www-form-urlencoded`, `multipart/form-data`, or `text/plain` for [Content-Type](Web-HTTP-Reference-Headers-Content-Type--a54bfbf41d.md).

Simple requests bypass the preflight step entirely, which avoids a class of CORS errors related to preflight handling.

### Use `no-cors` mode for opaque responses

If you do not need to read the response body or headers - for example, when sending analytics beacons or loading resources into a cache via a service worker - you can set the [mode](../web-api/Web-API-Request-mode--ccf8750b05.md) to `"no-cors"` in a [fetch()](../web-api/Web-API-Window-fetch--920006feb5.md) call:

```js
fetch("https://api.example.com/log", {
  method: "POST",
  mode: "no-cors",
  body: data,
});
```

The response will be [opaque](../web-api/Web-API-Response-type--e2e4755add.md): its status is `0`, its headers are empty, and its body is not readable by JavaScript. This is by design - `no-cors` disables the CORS check, but in exchange you lose all access to the response content.

### Use a proxy server

If you do not control the remote server and it does not set CORS headers, you can route requests through a server you do control. Your server fetches the resource on your behalf and returns it with appropriate CORS headers. This approach adds latency and introduces a dependency on your proxy, but it works when other options are unavailable.

## CORS error messages

Firefox's console displays messages in its console when requests fail due to CORS. Part of the error text is a "reason" message that provides added insight into what went wrong. The reason messages are listed below; click the message to open an article explaining the error in more detail and offering possible solutions.

- [Reason: CORS disabled](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/CORS/Errors/CORSDisabled)
- [Reason: CORS request did not succeed](Web-HTTP-Guides-CORS-Errors-CORSDidNotSucceed--34fd21bae8.md)
- [Reason: CORS header 'Origin' cannot be added](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/CORS/Errors/CORSOriginHeaderNotAdded)
- [Reason: CORS request external redirect not allowed](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/CORS/Errors/CORSExternalRedirectNotAllowed)
- [Reason: CORS request not http](Web-HTTP-Guides-CORS-Errors-CORSRequestNotHttp--2d1e75e6d3.md)
- [Reason: CORS header 'Access-Control-Allow-Origin' missing](Web-HTTP-Guides-CORS-Errors-CORSMissingAllowOrigin--9e7d69c60e.md)
- [Reason: CORS header 'Access-Control-Allow-Origin' does not match 'xyz'](Web-HTTP-Guides-CORS-Errors-CORSAllowOriginNotMatchingOrigin--5758f01df2.md)
- [Reason: Credential is not supported if the CORS header 'Access-Control-Allow-Origin' is '\*'](Web-HTTP-Guides-CORS-Errors-CORSNotSupportingCredentials--dc638ca0a2.md)
- [Reason: Did not find method in CORS header 'Access-Control-Allow-Methods'](Web-HTTP-Guides-CORS-Errors-CORSMethodNotFound--21792105f3.md)
- [Reason: expected 'true' in CORS header 'Access-Control-Allow-Credentials'](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/CORS/Errors/CORSMissingAllowCredentials)
- [Reason: CORS preflight channel did not succeed](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/CORS/Errors/CORSPreflightDidNotSucceed)
- [Reason: invalid token 'xyz' in CORS header 'Access-Control-Allow-Methods'](Web-HTTP-Guides-CORS-Errors-CORSInvalidAllowMethod--9718c8ffb7.md)
- [Reason: invalid token 'xyz' in CORS header 'Access-Control-Allow-Headers'](Web-HTTP-Guides-CORS-Errors-CORSInvalidAllowHeader--9b6f1fa902.md)
- [Reason: missing token 'xyz' in CORS header 'Access-Control-Allow-Headers' from CORS preflight channel](Web-HTTP-Guides-CORS-Errors-CORSMissingAllowHeaderFromPreflight--b88b33fd5a.md)
- [Reason: Multiple CORS header 'Access-Control-Allow-Origin' not allowed](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/CORS/Errors/CORSMultipleAllowOriginNotAllowed)

Most CORS errors can only be resolved on the server, because the server controls whether cross-origin access is allowed. However, there are some things you can do on the client side:

### Avoid triggering a preflight

Browsers send a [preflight request](Web-HTTP-Guides-CORS--171fb169f5.md) before the actual request when certain conditions are met (custom headers, methods other than `GET`/`HEAD`/`POST`, or non-simple content types). If the server does not handle preflight requests, you can restructure your request to qualify as a [simple request](Web-HTTP-Guides-CORS--171fb169f5.md):

- Use only `GET`, `HEAD`, or `POST` methods.
- Set only [CORS-safelisted request headers](../glossary/Glossary-CORS-safelisted_request_header--7469dd381f.md) (such as [Accept](Web-HTTP-Reference-Headers-Accept--9b35a58863.md), [Content-Language](Web-HTTP-Reference-Headers-Content-Language--3ea3298af8.md), or [Content-Type](Web-HTTP-Reference-Headers-Content-Type--a54bfbf41d.md)).
- Use only `application/x-www-form-urlencoded`, `multipart/form-data`, or `text/plain` for [Content-Type](Web-HTTP-Reference-Headers-Content-Type--a54bfbf41d.md).

Simple requests bypass the preflight step entirely, which avoids a class of CORS errors related to preflight handling.

### Use `no-cors` mode for opaque responses

If you do not need to read the response body or headers — for example, when sending analytics beacons or loading resources into a cache via a service worker — you can set the [mode](../web-api/Web-API-Request-mode--ccf8750b05.md) to `"no-cors"` in a [fetch()](../web-api/Web-API-Window-fetch--920006feb5.md) call:

```js
fetch("https://api.example.com/log", {
  method: "POST",
  mode: "no-cors",
  body: data,
});
```

The response will be [opaque](../web-api/Web-API-Response-type--e2e4755add.md): its status is `0`, its headers are empty, and its body is not readable by JavaScript. This is by design — `no-cors` disables the CORS check, but in exchange you lose all access to the response content.

### Use a proxy server

If you do not control the remote server and it does not set CORS headers, you can route requests through a server you do control. Your server fetches the resource on your behalf and returns it with appropriate CORS headers. This approach adds latency and introduces a dependency on your proxy, but it works when other options are unavailable.

## See also

- Glossary: [CORS](../glossary/Glossary-CORS--da176def7b.md)
- [CORS introduction](Web-HTTP-Guides-CORS--171fb169f5.md)
- [Server-side CORS settings](Web-HTTP-Guides-CORS--171fb169f5.md)
- [CORS enabled image](../web-html/Web-HTML-How_to-CORS_enabled_image--c7544e165a.md)
- [CORS settings attributes](../web-html/Web-HTML-Reference-Attributes-crossorigin--d9a62f6d84.md)
