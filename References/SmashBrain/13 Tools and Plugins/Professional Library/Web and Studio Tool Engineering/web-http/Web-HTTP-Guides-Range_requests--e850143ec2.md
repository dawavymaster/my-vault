---
title: MDN — HTTP range requests
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/Range_requests
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: ac89f930b3eaeff2ee0452fd22cd1effa0426977670d075bc551aa6158e24734
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 698
---

# MDN — HTTP range requests

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Accept-Ranges header](Web-HTTP-Reference-Headers-Accept-Ranges--d9a5c4de4f.md) · [Content-Range header](Web-HTTP-Reference-Headers-Content-Range--76e47a31af.md) · [Content-Type header](Web-HTTP-Reference-Headers-Content-Type--a54bfbf41d.md) · [ETag header](Web-HTTP-Reference-Headers-ETag--fa929a4aeb.md) · [If-Range header](Web-HTTP-Reference-Headers-If-Range--c1f13491b9.md) · [Last-Modified header](Web-HTTP-Reference-Headers-Last-Modified--3ce5372a86.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/Range_requests) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/guides/range_requests/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/guides/range_requests/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `guide`

## Reference text

An HTTP [Range](Web-HTTP-Reference-Headers-Range--12573fa401.md) request asks the server to send parts of a resource back to a client.
Range requests are useful for various clients, including media players that support random access, data tools that require only part of a large file, and download managers that let users pause and resume a download.

## Checking if a server supports partial requests

If an HTTP response includes the [Accept-Ranges](Web-HTTP-Reference-Headers-Accept-Ranges--d9a5c4de4f.md) header with any value other than `none`, the server supports range requests.
If responses omit the `Accept-Ranges` header, it indicates the server doesn't support partial requests.
If range requests are not supported, applications can adapt to this condition; for instance, download managers can disable pause buttons that relied on range requests to resume a download.

To check if a server supports range requests, you can issue a [HEAD](Web-HTTP-Reference-Methods-HEAD--3f1e6df4e6.md) request to inspect headers without requesting the resource in full.
If you use [curl](https://curl.se/), you can use the `-I` flag to make a `HEAD` request:

```bash
curl -I https://i.imgur.com/z4d4kWk.jpg
```

This will produce the following HTTP request:

```http
HEAD /z4d4kWk.jpg HTTP/2
Host: i.imgur.com
User-Agent: curl/8.7.1
Accept: */*
```

The response only contains headers and doesn't include a response body:

```http
HTTP/2 200
content-type: image/jpeg
last-modified: Thu, 02 Feb 2017 11:15:53 GMT
…
accept-ranges: bytes
content-length: 146515
```

In this response, `Accept-Ranges: bytes` indicates that 'bytes' can be used as units to define a range (currently, no other unit is possible).
The [Content-Length](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Content-Length) header is also helpful as it indicates the total size of the image if you were to make the same request using the `GET` method instead.

## Requesting a specific range from a server

If the server supports range requests, you can specify which part (or parts) of the document you want the server to return by including the [Range](Web-HTTP-Reference-Headers-Range--12573fa401.md) header in an HTTP request.

### Single part ranges

We can request a single range from a resource using curl for illustration.
The `-H` option appends a header line to the request, which in this case is the `Range` header requesting the first 1024 bytes.
The last option is `--output -` which will allow printing the binary output to the terminal:

```bash
curl https://i.imgur.com/z4d4kWk.jpg -i -H "Range: bytes=0-1023" --output -
```

The issued request looks like this:

```http
GET /z4d4kWk.jpg HTTP/2
Host: i.imgur.com
User-Agent: curl/8.7.1
Accept: */*
Range: bytes=0-1023
```

The server responds with a [206 Partial Content](Web-HTTP-Reference-Status-206--32d1cc2235.md) status:

```http
HTTP/2 206
content-type: image/jpeg
content-length: 1024
content-range: bytes 0-1023/146515
…

(binary content)
```

The [Content-Length](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Content-Length) header indicates the size of the requested range, not the full size of the image.
The [Content-Range](Web-HTTP-Reference-Headers-Content-Range--76e47a31af.md) response header indicates where this partial message belongs within the full resource.

### Multipart ranges

The [Range](Web-HTTP-Reference-Headers-Range--12573fa401.md) header also allows you to get multiple ranges at once in a multipart document. The ranges are separated by a comma.

```bash
curl http://www.example.com -i -H "Range: bytes=0-50, 100-150"
```

The server responds with the [206 Partial Content](Web-HTTP-Reference-Status-206--32d1cc2235.md) status as shown below.
The response contains a [Content-Type](Web-HTTP-Reference-Headers-Content-Type--a54bfbf41d.md) header, indicating that a multipart byterange follows.
The boundary string (`3d6b6a416f9b5` in this case) separates the body parts, each of which has its own `Content-Type` and `Content-Range` fields:

```http
HTTP/1.1 206 Partial Content
Content-Type: multipart/byteranges; boundary=3d6b6a416f9b5
Content-Length: 282

--3d6b6a416f9b5
Content-Type: text/html
Content-Range: bytes 0-50/1270

<!doctype html>
<html lang="en-US">
<head>
    <title>Example Do
--3d6b6a416f9b5
Content-Type: text/html
Content-Range: bytes 100-150/1270

eta http-equiv="Content-type" content="text/html; c
--3d6b6a416f9b5--
```

### Conditional range requests

When resuming to request more parts of a resource, you need to guarantee that the stored resource has not been modified since the last fragment has been received.

The [If-Range](Web-HTTP-Reference-Headers-If-Range--c1f13491b9.md) HTTP request header makes a range request conditional: if the condition is fulfilled, the range request will be issued and the server sends back a [206](Web-HTTP-Reference-Status-206--32d1cc2235.md) `Partial Content` answer with the appropriate body. If the condition is not fulfilled, the full resource is sent back, with a [200](Web-HTTP-Reference-Status-200--6a89325454.md) `OK` status. This header can be used either with a [Last-Modified](Web-HTTP-Reference-Headers-Last-Modified--3ce5372a86.md) validator, or with an [ETag](Web-HTTP-Reference-Headers-ETag--fa929a4aeb.md), but not with both.

```http
If-Range: Wed, 21 Oct 2015 07:28:00 GMT
```

## Partial request responses

There are three relevant statuses, when working with range requests:

- A successful range request elicits a [206](Web-HTTP-Reference-Status-206--32d1cc2235.md) `Partial Content` status from the server.
- A range request that is out of bounds will result in a [416](Web-HTTP-Reference-Status-416--4ec0ecb24b.md) `Requested Range Not Satisfiable` status, meaning that none of the range values overlap the extent of the resource. For example, the first-byte-pos of every range might be greater than the resource length.
- If range requests are not supported, an [200](Web-HTTP-Reference-Status-200--6a89325454.md) `OK` status is sent back and the entire response body is transmitted.

## Comparison to chunked `Transfer-Encoding`

The [Transfer-Encoding](Web-HTTP-Reference-Headers-Transfer-Encoding--d9e8c7b447.md) header allows chunked encoding, which is useful when larger amounts of data are sent to the client and the total size of the response is not known until the request has been fully processed. The server sends data to the client straight away without buffering the response or determining the exact length, which leads to improved latency. Range requests and chunking are compatible and can be used with or without each other.

## See also

- Related status codes [200](Web-HTTP-Reference-Status-200--6a89325454.md), [206](Web-HTTP-Reference-Status-206--32d1cc2235.md), [416](Web-HTTP-Reference-Status-416--4ec0ecb24b.md).
- Related headers: [Accept-Ranges](Web-HTTP-Reference-Headers-Accept-Ranges--d9a5c4de4f.md), [Range](Web-HTTP-Reference-Headers-Range--12573fa401.md), [Content-Range](Web-HTTP-Reference-Headers-Content-Range--76e47a31af.md), [If-Range](Web-HTTP-Reference-Headers-If-Range--c1f13491b9.md), [Transfer-Encoding](Web-HTTP-Reference-Headers-Transfer-Encoding--d9e8c7b447.md).
