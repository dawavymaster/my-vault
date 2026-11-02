---
title: MDN — 404 Not Found
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status/404
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 5a40368b5069d08a84d3b54c94af14b66e384f4be023f9eceadf5d07e11a365c
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 297
---

# MDN — 404 Not Found

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Redirections in HTTP](Web-HTTP-Guides-Redirections--b80dfea8ec.md) · [HTTP response status codes](Web-HTTP-Reference-Status--c471266999.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status/404) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/reference/status/404/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/reference/status/404/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `http-status-code`
- spec-urls: `https://www.rfc-editor.org/info/rfc9110/#status.404`

## Reference text

The HTTP **`404 Not Found`** [client error response](Web-HTTP-Reference-Status--c471266999.md) status code indicates that the server cannot find the requested resource.
Links that lead to a 404 page are often called broken or dead links and can be subject to [link rot](https://en.wikipedia.org/wiki/Link_rot).

A 404 status code only indicates that the resource is missing without indicating if this is temporary or permanent.
If a resource is permanently removed, servers should send the [410 Gone](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status/410) status instead.

404 errors on a website can lead to a poor user experience for your visitors, so the number of broken links (internal and external) should be minimized to prevent frustration for readers.
Common causes of 404 responses are mistyped URLs or pages that are moved or deleted without redirection.
For more information, see the [Redirections in HTTP](Web-HTTP-Guides-Redirections--b80dfea8ec.md) guide.

## Status

```http
404 Not Found
```

## Examples

### Page not found

Fetching a non-existent page may look like the following request:

```http
GET /my-deleted-blog-post HTTP/1.1
Host: example.com
```

The server returns a response similar to this:

```http
HTTP/1.1 404 Not Found
Age: 249970
Cache-Control: max-age=604800
Content-Type: text/html; charset=UTF-8
Date: Fri, 28 Jun 2024 11:40:58 GMT
Expires: Fri, 05 Jul 2024 11:40:58 GMT
Last-Modified: Tue, 25 Jun 2024 14:14:48 GMT
Server: ECAcc (nyd/D13E)
Vary: Accept-Encoding
X-Cache: 404-HIT
Content-Length: 1256

<!doctype html>
<head>
    <title>404 not found</title>
    ...
```

### Custom error page in Apache

For the Apache server, you can specify a path to a custom 404 page in a `.htaccess` file.
The example below uses `notfound.html` as a page to show visitors on 404s, although a common approach is to name the file `404.html` or `404.php` (depending on the server-side technology) at the top-level of the server:

```apacheconf
ErrorDocument 404 /notfound.html
```

> [!NOTE]
> Custom 404 page design is a good thing in moderation.
> Feel free to make your 404 page humorous and human, but don't confuse your visitors as to why they are seeing something unexpected.
>
> For an example of a custom 404 page, see the [KonMari 404 page](https://konmari.com/404).

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status/404)

## See also

- [HTTP response status codes](Web-HTTP-Reference-Status--c471266999.md)
- [410](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status/410)
- [Wikipedia: HTTP 404](https://en.wikipedia.org/wiki/HTTP_404)
