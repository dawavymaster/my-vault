---
title: MDN — 304 Not Modified
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status/304
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 00a64320dfba9e588bbfdae36155e82645264885af114d582ef9182baa44483f
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 397
---

# MDN — 304 Not Modified

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [HTTP caching](Web-HTTP-Guides-Caching--c7a858d8c2.md) · [HTTP conditional requests](Web-HTTP-Guides-Conditional_requests--c7a11c1f9d.md) · [Redirections in HTTP](Web-HTTP-Guides-Redirections--b80dfea8ec.md) · [Cache-Control header](Web-HTTP-Reference-Headers-Cache-Control--66cb2caf32.md) · [Content-Location header](Web-HTTP-Reference-Headers-Content-Location--1ee68d7f6e.md) · [Date header](Web-HTTP-Reference-Headers-Date--0ffc24cc9e.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status/304) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/reference/status/304/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/reference/status/304/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `http-status-code`
- spec-urls: `https://www.rfc-editor.org/info/rfc9110/#status.304`

## Reference text

The HTTP **`304 Not Modified`** [redirection response](Web-HTTP-Reference-Status--c471266999.md) status code indicates that there is no need to retransmit the requested resources.

This response code is sent when the request is a [conditional](Web-HTTP-Guides-Conditional_requests--c7a11c1f9d.md) [GET](Web-HTTP-Reference-Methods-GET--ad23c6f3bd.md) or [HEAD](Web-HTTP-Reference-Methods-HEAD--3f1e6df4e6.md) request with an [If-None-Match](Web-HTTP-Reference-Headers-If-None-Match--0a7b7a9297.md) or an [If-Modified-Since](Web-HTTP-Reference-Headers-If-Modified-Since--82ccaab1f8.md) header and the condition evaluates to 'false'.
It confirms that the resource cached by the client is still valid and that the server would have sent a [200 OK](Web-HTTP-Reference-Status-200--6a89325454.md) response with the resource if the condition evaluated to 'true'.
See [HTTP caching](Web-HTTP-Guides-Caching--c7a858d8c2.md) for more information.

The response must not contain a body and must include the headers that would have been sent in an equivalent [200](Web-HTTP-Reference-Status-200--6a89325454.md) response, such as:

- [Cache-Control](Web-HTTP-Reference-Headers-Cache-Control--66cb2caf32.md)
- [Content-Location](Web-HTTP-Reference-Headers-Content-Location--1ee68d7f6e.md)
- [Date](Web-HTTP-Reference-Headers-Date--0ffc24cc9e.md)
- [ETag](Web-HTTP-Reference-Headers-ETag--fa929a4aeb.md)
- [Expires](Web-HTTP-Reference-Headers-Expires--effa2fe171.md)
- [Vary](Web-HTTP-Reference-Headers-Vary--c428ade074.md)

> [!NOTE]
> Many [developer tools' network panels](https://firefox-source-docs.mozilla.org/devtools-user/network_monitor/index.html) of browsers create extraneous requests leading to `304` responses, so that access to the local cache is visible to developers.

## Status

```http
304 Not Modified
```

## Examples

### 304 response to conditional requests

The examples below show [GET](Web-HTTP-Reference-Methods-GET--ad23c6f3bd.md) requests made using [curl](https://curl.se/) with conditional request headers.
The `--http1.1` flag is used to force the HTTP/1.1 protocol for readability.

The first request uses an `If-Modified-Since` condition with a future date of 21st November 2050.
This must evaluate to `false`, because the resource can't have been updated after a time that hasn't happened yet:

```bash
curl --http1.1 -I --header 'If-Modified-Since: Tue, 21 Nov 2050 08:00:00 GMT' \
 https://developer.mozilla.org/en-US/
```

This will result in the following HTTP request:

```http
GET /en-US/ HTTP/1.1
Host: developer.mozilla.org
User-Agent: curl/8.7.1
Accept: */*
If-Modified-Since: Tue, 21 Nov 2050 08:00:00 GMT
```

The response would be [200 OK](Web-HTTP-Reference-Status-200--6a89325454.md) with the current version of the resource if the resource had been updated after the timestamp in the [If-Modified-Since](Web-HTTP-Reference-Headers-If-Modified-Since--82ccaab1f8.md) header.
Instead, we get a `304` response that includes [ETag](Web-HTTP-Reference-Headers-ETag--fa929a4aeb.md), [Age](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Age) and [Expires](Web-HTTP-Reference-Headers-Expires--effa2fe171.md) headers, telling us our cached version of the resource is still current:

```http
HTTP/1.1 304 Not Modified
Date: Wed, 28 Aug 2024 09:52:35 GMT
Expires: Wed, 28 Aug 2024 10:01:53 GMT
Age: 3279
ETag: "b20a0973b226eeea30362acb81f9e0b3"
Cache-Control: public, max-age=3600
Vary: Accept-Encoding
X-cache: hit
Alt-Svc: clear
```

Now run another `curl` command using the `etag` value from the previous response with the [If-None-Match](Web-HTTP-Reference-Headers-If-None-Match--0a7b7a9297.md) condition (since this `etag` is the current version of the resource on the server we expect to receive a `304 Not Modified` response):

```bash
curl --http1.1 -I --header 'If-None-Match: "b20a0973b226eeea30362acb81f9e0b3"' \
 https://developer.mozilla.org/en-US/
```

This will result in the following HTTP request:

```http
GET /en-US/ HTTP/1.1
Host: developer.mozilla.org
User-Agent: curl/8.7.1
Accept: */*
If-None-Match: "b20a0973b226eeea30362acb81f9e0b3"
```

Because the `etag` value matches at the time of the request, the entity tag fails the condition, and a `304` response is returned:

```http
HTTP/1.1 304 Not Modified
Date: Wed, 28 Aug 2024 10:36:35 GMT
Expires: Wed, 28 Aug 2024 11:02:17 GMT
Age: 662
ETag: "b20a0973b226eeea30362acb81f9e0b3"
Cache-Control: public, max-age=3600
Vary: Accept-Encoding
X-cache: hit
Alt-Svc: clear
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status/304)

## Compatibility notes

Browser behavior differs if this response erroneously includes a body on persistent connections.
See [204 No Content](Web-HTTP-Reference-Status-204--6772c75135.md) for more details.

## See also

- [Redirections in HTTP](Web-HTTP-Guides-Redirections--b80dfea8ec.md)
- [HTTP response status codes](Web-HTTP-Reference-Status--c471266999.md)
- [HTTP conditional requests](Web-HTTP-Guides-Conditional_requests--c7a11c1f9d.md)
- [If-Modified-Since](Web-HTTP-Reference-Headers-If-Modified-Since--82ccaab1f8.md)
- [If-None-Match](Web-HTTP-Reference-Headers-If-None-Match--0a7b7a9297.md)
