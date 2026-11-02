---
title: MDN — 203 Non-Authoritative Information
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status/203
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: e3dfc77f2e50dfdb0c8c8393aa4b05a82e2c67a3cf45f1c4614b91457de3f105
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 247
---

# MDN — 203 Non-Authoritative Information

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [HTTP request methods](Web-HTTP-Reference-Methods--8deb07e25e.md) · [HTTP response status codes](Web-HTTP-Reference-Status--c471266999.md) · [200 OK](Web-HTTP-Reference-Status-200--6a89325454.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status/203) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/reference/status/203/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/reference/status/203/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `http-status-code`
- spec-urls: `https://httpwg.org/specs/rfc9110.html#status.203`

## Reference text

The HTTP **`203 Non-Authoritative Information`** [successful response](Web-HTTP-Reference-Status--c471266999.md) status code indicates that the request was successful, but a _transforming [proxy](https://developer.mozilla.org/en-US/docs/Glossary/Proxy%20server)_ has modified the headers or enclosed content from the origin server's [200](Web-HTTP-Reference-Status-200--6a89325454.md) (`OK`) response.

The purpose of this status code is to allow transforming proxies to notify clients when changes have been applied to successful responses, since this may impact decisions regarding the content later.
Transformations to messages can mean modifications of headers to indicate that a resource is from a mirror or a backup, but may also mean modifying content in a way that are presumed to be desirable to the client.
These modifications might include malware filtering, format transcoding, privacy filtering, or other hints to the client about future requests.

The `203` response is similar to the [`214`](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Warning#warning_codes) `Transformation Applied` value of the deprecated [Warning](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Warning) header, which may be applicable to responses with any status code.

## Status

```http
203 Non-Authoritative Information
```

## Examples

### Receiving a filtered message response

In this example, a user sends a `GET` request for content with ID `123` to `example.com`.

```http
GET /comments/123 HTTP/1.1
Host: example.com
```

A proxy has altered the message based on malware filtering rules for known unsafe attachments.
The response content has been modified, replacing the `attachment_url` value to a link with information about the filtering in place:

```http
HTTP/1.1 203 Non-Authoritative Information
Date: Wed, 26 Jun 2024 12:00:00 GMT
Server: Apache/2.4.1 (Unix)
Content-Type: application/json
Content-Length: 123

{
  "comment": "Check out my bio!",
  "attachment_url": "https://example.com/attachment-unavailable-faq"
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status/203)

## See also

- [200](Web-HTTP-Reference-Status-200--6a89325454.md)
- [Proxy server](https://developer.mozilla.org/en-US/docs/Glossary/Proxy%20server)
- [Warning](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Warning)
- [HTTP request methods](Web-HTTP-Reference-Methods--8deb07e25e.md)
- [HTTP response status codes](Web-HTTP-Reference-Status--c471266999.md)
