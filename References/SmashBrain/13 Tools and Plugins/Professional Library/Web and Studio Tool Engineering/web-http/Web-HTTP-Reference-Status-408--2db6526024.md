---
title: MDN — 408 Request Timeout
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status/408
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 323063206f41266c4b0eb2b2c371b67fd6054b0bae2def1406dff32e3d7781bc
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 195
---

# MDN — 408 Request Timeout

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [`<input type="file">` HTML attribute value](../web-html/Web-HTML-Reference-Elements-input-file--04f6cdd7d6.md) · [Connection header](Web-HTTP-Reference-Headers-Connection--695b84850e.md) · [HTTP response status codes](Web-HTTP-Reference-Status--c471266999.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status/408) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/reference/status/408/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/reference/status/408/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `http-status-code`
- spec-urls: `https://httpwg.org/specs/rfc9110.html#status.408`

## Reference text

The HTTP **`408 Request Timeout`** [client error response](Web-HTTP-Reference-Status--c471266999.md) status code indicates that the server would like to shut down this unused connection.
A `408` is sent on an idle connection by some servers, _even without any previous request by the client_.

A server should send the [Connection: close](Web-HTTP-Reference-Headers-Connection--695b84850e.md) header field in the response, since `408` implies that the server has decided to close the connection rather than continue waiting.

This response is used much more since some browsers, like Chrome and Firefox, use HTTP pre-connection mechanisms to speed up surfing.

> [!NOTE]
> Some servers will shut down a connection without sending this message.

## Status

```http
408 Request Timeout
```

## Examples

### Timeout in form submission

The following example shows what a client may send when an [`<input type="file">`](../web-html/Web-HTML-Reference-Elements-input-file--04f6cdd7d6.md) element uses an image on form submission with `method="post"`:

```http
POST /upload HTTP/1.1
Host: example.com
Content-Type: multipart/form-data; boundary=----Boundary1234
Content-Length: 4012345

------Boundary1234
Content-Disposition: form-data; name="file"; filename="myImage.jpg"
Content-Type: image/jpeg

\xFF\xD8\xFF\xE0\x00...(binary data)
------Boundary1234--
```

If the data is not received in full due to network issues or latency, the server may timeout the connection.
Clients may repeat the request again, and a new connection will be used:

```http
HTTP/1.1 408 Request Timeout
Content-Type: text/html

<html>
<head>
    <title>408 Request Timeout</title>
</head>
<body>
    <h1>408 Request Timeout</h1>
    <p>Failed to process request in time. Please try again.</p>
</body>
</html>
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status/408)

## See also

- [HTTP response status codes](Web-HTTP-Reference-Status--c471266999.md)
- [Connection](Web-HTTP-Reference-Headers-Connection--695b84850e.md)
- [X-DNS-Prefetch-Control](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/X-DNS-Prefetch-Control)
