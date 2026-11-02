---
title: MDN — 412 Precondition Failed
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status/412
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 52d4242f1d53283be53a5a27a205983ef370a59d6fafbe20b1dece8727ed5048
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 202
---

# MDN — 412 Precondition Failed

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [HTTP conditional requests](Web-HTTP-Guides-Conditional_requests--c7a11c1f9d.md) · [If-Match header](Web-HTTP-Reference-Headers-If-Match--73ff191317.md) · [If-Unmodified-Since header](Web-HTTP-Reference-Headers-If-Unmodified-Since--ec9733c636.md) · [GET request method](Web-HTTP-Reference-Methods-GET--ad23c6f3bd.md) · [HEAD request method](Web-HTTP-Reference-Methods-HEAD--3f1e6df4e6.md) · [POST request method](Web-HTTP-Reference-Methods-POST--c4c52dff3d.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status/412) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/reference/status/412/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/reference/status/412/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `http-status-code`
- spec-urls: `https://www.rfc-editor.org/info/rfc9110/#status.412`

## Reference text

The HTTP **`412 Precondition Failed`** [client error response](Web-HTTP-Reference-Status--c471266999.md) status code indicates that access to the target resource was denied.
This happens with [conditional requests](Web-HTTP-Guides-Conditional_requests--c7a11c1f9d.md) on methods other than [GET](Web-HTTP-Reference-Methods-GET--ad23c6f3bd.md) or [HEAD](Web-HTTP-Reference-Methods-HEAD--3f1e6df4e6.md) when the condition defined by the [If-Unmodified-Since](Web-HTTP-Reference-Headers-If-Unmodified-Since--ec9733c636.md) or [If-Match](Web-HTTP-Reference-Headers-If-Match--73ff191317.md) headers is not fulfilled.
In that case, the request (usually an upload or a modification of a resource) cannot be made and this error response is sent back.

## Status

```http
412 Precondition Failed
```

## Examples

### Precondition failed

```http
ETag: "33a64df551425fcc55e4d42a148795d9f25f89d4"
ETag: W/"0815"
```

### Avoiding mid-air collisions

With the help of the `ETag` and the [If-Match](Web-HTTP-Reference-Headers-If-Match--73ff191317.md) headers, you can prevent conflicts or mid-air collisions.
For example, when editing some wiki pages, content is hashed and put into an `ETag` in successful responses:

```http
ETag: "33a64df551425fcc55e4d42a148795d9f25f89d4"
```

When saving changes to a wiki page (posting data), the [POST](Web-HTTP-Reference-Methods-POST--c4c52dff3d.md) request will contain the [If-Match](Web-HTTP-Reference-Headers-If-Match--73ff191317.md) header containing the `ETag` values that the client stored from the last edit to check freshness of the resource on the server:

```http
If-Match: "33a64df551425fcc55e4d42a148795d9f25f89d4"
```

If the hashes don't match, the document has been edited in-between and a `412 Precondition Failed` error is thrown.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status/412)

## See also

- [HTTP response status codes](Web-HTTP-Reference-Status--c471266999.md)
- [Conditional requests](Web-HTTP-Guides-Conditional_requests--c7a11c1f9d.md)
- [304](Web-HTTP-Reference-Status-304--20b448d92b.md)
- [If-Unmodified-Since](Web-HTTP-Reference-Headers-If-Unmodified-Since--ec9733c636.md), [If-Match](Web-HTTP-Reference-Headers-If-Match--73ff191317.md)
- [428](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status/428)
