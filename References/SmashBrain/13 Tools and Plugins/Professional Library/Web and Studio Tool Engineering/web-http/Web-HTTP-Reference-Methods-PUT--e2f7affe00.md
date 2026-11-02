---
title: MDN — PUT request method
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Methods/PUT
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 68aca2aa6a2fca761ad1fa669007ec30f95e069e0610089a88ee4f8d19bdd3ee
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 352
---

# MDN — PUT request method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Cacheable](../glossary/Glossary-Cacheable--a85b2f5ca1.md) · [Idempotent](../glossary/Glossary-Idempotent--1653046f47.md) · [Safe (HTTP Methods)](../glossary/Glossary-Safe-HTTP--2a462c8c22.md) · [Web forms](../learn_web_development/Learn_web_development-Extensions-Forms--a92a91dd49.md) · [Window: fetch() method](../web-api/Web-API-Window-fetch--920006feb5.md) · [HTTP headers](Web-HTTP-Reference-Headers--37f11ec82c.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Methods/PUT) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/reference/methods/put/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/reference/methods/put/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `http-method`
- spec-urls: `https://www.rfc-editor.org/info/rfc9110/#PUT`

## Reference text

The **`PUT`** HTTP method creates a new resource or replaces a representation of the target resource with the request [content](https://developer.mozilla.org/en-US/docs/Glossary/HTTP%20Content).

The difference between `PUT` and [POST](Web-HTTP-Reference-Methods-POST--c4c52dff3d.md) is that `PUT` is [idempotent](../glossary/Glossary-Idempotent--1653046f47.md): calling it once is no different from calling it several times successively (there are no _side_ effects).

<table class="properties">
  <tbody>
    <tr>
      <th scope="row">Request has body</th>
      <td>Yes</td>
    </tr>
    <tr>
      <th scope="row">Successful response has body</th>
      <td>May</td>
    </tr>
    <tr>
      <th scope="row">[Safe](../glossary/Glossary-Safe-HTTP--2a462c8c22.md)</th>
      <td>No</td>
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
      <th scope="row">
        Allowed in <a href="../learn_web_development/Learn_web_development-Extensions-Forms--a92a91dd49.md">HTML forms</a>
      </th>
      <td>No</td>
    </tr>
  </tbody>
</table>

## Syntax

```http
PUT <request-target>["?"<query>] HTTP/1.1
```

- `<request-target>`
  - : Identifies the target resource of the request when combined with the information provided in the [Host](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Host) header.
    This is an absolute path (e.g., `/path/to/file.html`) in requests to an origin server, and an absolute URL in requests to proxies (e.g., `http://www.example.com/path/to/file.html`).
- `<query>` *[optional]*
  - : An optional query component preceded by a question-mark `?`.
    Often used to carry identifying information in the form of `key=value` pairs.

## Examples

### Successfully creating a resource

The following `PUT` request asks to create a resource at `example.com/new.html` with the content `<p>New File</p>`:

```http
PUT /new.html HTTP/1.1
Host: example.com
Content-type: text/html
Content-length: 16

<p>New File</p>
```

If the target resource **does not** have a current representation and the `PUT` request successfully creates one, then the origin server must send a [201 Created](Web-HTTP-Reference-Status-201--15f471f688.md) response:

```http
HTTP/1.1 201 Created
Content-Location: /new.html
```

If the target resource **does** have a current representation and that representation is successfully modified with the state in the request, the origin server must send either a [200 OK](Web-HTTP-Reference-Status-200--6a89325454.md) or a [204 No Content](Web-HTTP-Reference-Status-204--6772c75135.md) to indicate successful completion of the request:

```http
HTTP/1.1 204 No Content
Content-Location: /existing.html
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Methods/PUT)

## Browser compatibility

The browser doesn't use the `PUT` method for user-initiated actions, so "browser compatibility" doesn't apply.
Developers can set this request method using [`fetch()`](../web-api/Web-API-Window-fetch--920006feb5.md).

## See also

- [HTTP request methods](Web-HTTP-Reference-Methods--8deb07e25e.md)
- [HTTP response status codes](Web-HTTP-Reference-Status--c471266999.md)
- [HTTP headers](Web-HTTP-Reference-Headers--37f11ec82c.md)
- [201 Created](Web-HTTP-Reference-Status-201--15f471f688.md), [204 No Content](Web-HTTP-Reference-Status-204--6772c75135.md) response statuses
