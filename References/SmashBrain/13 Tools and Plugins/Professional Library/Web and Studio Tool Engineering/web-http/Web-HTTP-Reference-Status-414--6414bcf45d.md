---
title: MDN — 414 URI Too Long
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status/414
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 9ae034c7e7b1f69943bef27da7246d72879c6e9e8669a89fa2a5cf549e40e57c
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 198
---

# MDN — 414 URI Too Long

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [`<form>` HTML form element](../web-html/Web-HTML-Reference-Elements-form--e617bd7006.md) · [GET request method](Web-HTTP-Reference-Methods-GET--ad23c6f3bd.md) · [POST request method](Web-HTTP-Reference-Methods-POST--c4c52dff3d.md) · [HTTP response status codes](Web-HTTP-Reference-Status--c471266999.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status/414) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/reference/status/414/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/reference/status/414/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `http-status-code`
- spec-urls: `https://httpwg.org/specs/rfc9110.html#status.414`

## Reference text

The HTTP **`414 URI Too Long`** [client error response](Web-HTTP-Reference-Status--c471266999.md) status code indicates that a URI requested by the client was longer than the server is willing to interpret.

There are a few rare conditions when this error might occur:

- a client has improperly converted a [POST](Web-HTTP-Reference-Methods-POST--c4c52dff3d.md) request to a [GET](Web-HTTP-Reference-Methods-GET--ad23c6f3bd.md) request with long query information,
- a client has descended into a loop of redirection (for example, a redirected URI prefix that points to a suffix of itself), or
- the server is under attack by a client attempting to exploit potential security holes.

Some systems implement `414 URI Too Long` as `414 Request-URI Too Large`.

## Status

```http
414 URI Too Long
```

## Examples

### Form submission using GET

In the following example, an HTML [`<form>` method](../web-html/Web-HTML-Reference-Elements-form--e617bd7006.md) accidentally uses `get` instead of `post`.
A large amount of form data is appended to the URL specified at the form's `action` attribute and is sent as a GET request:

```http
GET /search?feedback=it+was+the+best+of+times+it+was+the+worst+of+times… HTTP/1.1
Host: example.com
```

The particular server's URI length limit is reached with this request and a 414 is sent in response:

```http
HTTP/1.1 414 URI Too Long
Content-Type: text/html; charset=UTF-8
Date: Fri, 28 Jun 2024 11:40:58 GMT
Content-Length: 1234

<!doctype html>
<head>
  <title>414 - URI Too Long</title>
</head>
  <body>
    <h1>414 - URI Too Long</h1>
    <p>The URI provided was too long for the server to process.</p>
  </body>
</html>
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status/414)

## See also

- [HTTP response status codes](Web-HTTP-Reference-Status--c471266999.md)
- [URI](https://developer.mozilla.org/en-US/docs/Glossary/URI)
