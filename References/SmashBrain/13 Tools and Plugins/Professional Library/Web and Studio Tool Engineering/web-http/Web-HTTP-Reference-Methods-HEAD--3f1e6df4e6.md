---
title: MDN — HEAD request method
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Methods/HEAD
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: b747219aed0bf3bbf44fb43b2efa7a3241d0e65c2582fe429f3ca0941e7bfd4f
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 406
---

# MDN — HEAD request method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Cacheable](../glossary/Glossary-Cacheable--a85b2f5ca1.md) · [Idempotent](../glossary/Glossary-Idempotent--1653046f47.md) · [Safe (HTTP Methods)](../glossary/Glossary-Safe-HTTP--2a462c8c22.md) · [Web forms](../learn_web_development/Learn_web_development-Extensions-Forms--a92a91dd49.md) · [HTTP caching](Web-HTTP-Guides-Caching--c7a858d8c2.md) · [HTTP headers](Web-HTTP-Reference-Headers--37f11ec82c.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Methods/HEAD) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/reference/methods/head/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/reference/methods/head/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `http-method`
- browser-compat: `http.methods.HEAD`

## Reference text

The **`HEAD`** HTTP method requests the metadata of a resource in the form of [headers](Web-HTTP-Reference-Headers--37f11ec82c.md) that the server would have sent if the [GET](Web-HTTP-Reference-Methods-GET--ad23c6f3bd.md) method was used instead.
This method can be used in cases where a URL might produce a large download, for example, a `HEAD` request can read the [Content-Length](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Content-Length) header to check the file size before downloading the file with a `GET`.

If the response to a `HEAD` request shows that a cached URL response is now outdated, the cached copy is invalidated even if no `GET` request was made.

> [!WARNING]
> If a response to a `HEAD` request has a body, the response body must be ignored.
> Any [representation headers](https://developer.mozilla.org/en-US/docs/Glossary/Representation%20header) that describe the erroneous body are assumed to describe the response body that a `GET` request would have received.

<table class="properties">
  <tbody>
    <tr>
      <th scope="row">Request has body</th>
      <td>No</td>
    </tr>
    <tr>
      <th scope="row">Successful response has body</th>
      <td>No</td>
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
      <td>Yes</td>
    </tr>
    <tr>
      <th scope="row">
        Allowed in <a href="../learn_web_development/Learn_web_development-Extensions-Forms--a92a91dd49.md">HTML forms</a>
      </th>
      <td>No</td>
    </tr>
  </tbody>
</table>

## Syntax

```http
HEAD <request-target>["?"<query>] HTTP/1.1
```

- `<request-target>`
  - : Identifies the target resource of the request when combined with the information provided in the [Host](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Host) header.
    This is an absolute path (e.g., `/path/to/file.html`) in requests to an origin server, and an absolute URL in requests to proxies (e.g., `http://www.example.com/path/to/file.html`).
- `<query>` *[optional]*
  - : An optional query component preceded by a question-mark `?`.
    Often used to carry identifying information in the form of `key=value` pairs.

## Examples

### Successfully retrieving resource metadata

The following `curl` command creates a `HEAD` request for `example.com`:

```bash
curl --head example.com
```

This is the equivalent to a `GET` request, except the server shouldn't include a message body in the response.
It creates an HTTP request that looks like this:

```http
HEAD / HTTP/1.1
Host: example.com
User-Agent: curl/8.6.0
Accept: */*
```

The server sends back a [200 OK](Web-HTTP-Reference-Status-200--6a89325454.md) response comprised only of headers.
The response is effectively metadata that describes the resource instead of the resource itself (some [caching](Web-HTTP-Guides-Caching--c7a858d8c2.md) headers are omitted in this example for brevity):

```http
HTTP/1.1 200 OK
Content-Type: text/html; charset=UTF-8
Date: Wed, 04 Sep 2024 10:33:11 GMT
Content-Length: 1234567
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Methods/HEAD)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Methods/HEAD)

## See also

- [HTTP request methods](Web-HTTP-Reference-Methods--8deb07e25e.md)
- [HTTP response status codes](Web-HTTP-Reference-Status--c471266999.md)
- [HTTP headers](Web-HTTP-Reference-Headers--37f11ec82c.md)
- [GET](Web-HTTP-Reference-Methods-GET--ad23c6f3bd.md) method
