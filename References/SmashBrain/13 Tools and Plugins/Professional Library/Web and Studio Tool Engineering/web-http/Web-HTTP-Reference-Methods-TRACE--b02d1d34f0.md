---
title: MDN — TRACE request method
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Methods/TRACE
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 10a6d07f2bc0758833f6ec0ad29df8414b58ff6c9b2fa204ebaf9a7b490dc79b
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 378
---

# MDN — TRACE request method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Cacheable](../glossary/Glossary-Cacheable--a85b2f5ca1.md) · [Idempotent](../glossary/Glossary-Idempotent--1653046f47.md) · [Safe (HTTP Methods)](../glossary/Glossary-Safe-HTTP--2a462c8c22.md) · [Web forms](../learn_web_development/Learn_web_development-Extensions-Forms--a92a91dd49.md) · [HTTP headers](Web-HTTP-Reference-Headers--37f11ec82c.md) · [Content-Type header](Web-HTTP-Reference-Headers-Content-Type--a54bfbf41d.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Methods/TRACE) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/reference/methods/trace/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/reference/methods/trace/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `http-method`
- spec-urls: `https://www.rfc-editor.org/info/rfc9110/#TRACE`

## Reference text

The **`TRACE`** HTTP method performs a message loop-back test along the path to the target resource.

The final recipient of the request should reflect the message as received (excluding any fields that might include sensitive data) back to the client as the message body of a [200 OK](Web-HTTP-Reference-Status-200--6a89325454.md) response with a [Content-Type](Web-HTTP-Reference-Headers-Content-Type--a54bfbf41d.md) of `message/http`.
The final recipient is either the origin server or the first server to receive a [Max-Forwards](Web-HTTP-Reference-Headers-Max-Forwards--b02fdd2758.md) value of `0` in the request.

The client must not send [content](https://developer.mozilla.org/en-US/docs/Glossary/HTTP%20Content) in the request, or generate headers that might include sensitive data such as user credentials or cookies.
Not all servers implement the `TRACE` method, and some server owners have historically disallowed the use of the `TRACE` method due to security concerns.
In such cases, a [405 Method Not Allowed](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status/405) [client error response](Web-HTTP-Reference-Status--c471266999.md) will be sent.

<table class="properties">
  <tbody>
    <tr>
      <th scope="row">Request has body</th>
      <td>No</td>
    </tr>
    <tr>
      <th scope="row">Successful response has body</th>
      <td>Yes</td>
    </tr>
    <tr>
      <th scope="row">[Safe](../glossary/Glossary-Safe-HTTP--2a462c8c22.md)</th>
      <td>Yes</td>
    </tr>
    <tr>
      <th scope="row">[Idempotent](../glossary/Glossary-Idempotent--1653046f47.md)</th>
      <td>Yes</td>
    </tr>
    <tr>
      <th scope="row">[Cacheable](../glossary/Glossary-Cacheable--a85b2f5ca1.md)</th>
      <td>No</td>
    </tr>
    <tr>
      <th scope="row">Allowed in <a href="../learn_web_development/Learn_web_development-Extensions-Forms--a92a91dd49.md">HTML forms</a></th>
      <td>No</td>
    </tr>
  </tbody>
</table>

## Syntax

```http
TRACE <request-target>["?"<query>] HTTP/1.1
```

- `<request-target>`
  - : Identifies the target resource of the request when combined with the information provided in the [Host](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Host) header.
    This is an absolute path (e.g., `/path/to/file.html`) in requests to an origin server, and an absolute URL in requests to proxies (e.g., `http://www.example.com/path/to/file.html`).
- `<query>` *[optional]*
  - : An optional query component preceded by a question-mark `?`.
    Often used to carry identifying information in the form of `key=value` pairs.

## Examples

### Successful TRACE request

A `TRACE` request can be performed using `curl`:

```bash
curl -v -X TRACE example.com
```

This produces the following HTTP request:

```http
TRACE / HTTP/1.1
Host: example.com
User-Agent: curl/8.7.1
Accept: */*
```

A [200 OK](Web-HTTP-Reference-Status-200--6a89325454.md) response with the request headers contained in response body is sent back to the client:

```http
HTTP/1.1 200 OK
Content-Length: 123
Date: Wed, 04 Sep 2024 11:50:24 GMT
Server: Apache/2.4.59 (Unix)
Content-Type: message/http

TRACE / HTTP/1.1
Host: example.com
User-Agent: curl/8.7.1
Accept: */*
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Methods/TRACE)

## Browser compatibility

The browser doesn't use the `TRACE` method for user-initiated actions, so "browser compatibility" doesn't apply.

## See also

- [HTTP request methods](Web-HTTP-Reference-Methods--8deb07e25e.md)
- [HTTP response status codes](Web-HTTP-Reference-Status--c471266999.md)
- [HTTP headers](Web-HTTP-Reference-Headers--37f11ec82c.md)
- [Cross-Site Tracing (XST)](https://community.owasp.org/attacks/Cross_Site_Tracing)
