---
title: MDN — 226 IM Used
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status/226
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: c726062c483247fe576027e09d074d01076ec8d2167230fed461d076c9944bba
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 322
---

# MDN — 226 IM Used

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Delta](../glossary/Glossary-Delta--c55ae1e9b6.md) · [Compression in HTTP](Web-HTTP-Guides-Compression--7d1f8d29d4.md) · [ETag header](Web-HTTP-Reference-Headers-ETag--fa929a4aeb.md) · [If-None-Match header](Web-HTTP-Reference-Headers-If-None-Match--0a7b7a9297.md) · [HTTP request methods](Web-HTTP-Reference-Methods--8deb07e25e.md) · [GET request method](Web-HTTP-Reference-Methods-GET--ad23c6f3bd.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status/226) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/reference/status/226/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/reference/status/226/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `http-status-code`
- spec-urls: `https://www.rfc-editor.org/info/rfc3229/#section-10.4.1`

## Reference text

The HTTP **`226 IM Used`** [successful response](Web-HTTP-Reference-Status--c471266999.md) status code indicates that the server is returning a [delta](../glossary/Glossary-Delta--c55ae1e9b6.md) in response to a [GET](Web-HTTP-Reference-Methods-GET--ad23c6f3bd.md) request.
It is used in the context of _HTTP delta encodings_.

IM stands for _instance manipulation_, which refers to the algorithm generating a _delta_.
In delta encoding, a client sends a [GET](Web-HTTP-Reference-Methods-GET--ad23c6f3bd.md) request with two headers: `A-IM:`, which indicates a preference for a differencing algorithm, and [If-None-Match](Web-HTTP-Reference-Headers-If-None-Match--0a7b7a9297.md), which specifies the version of a resource it has.
The server responds with deltas relative to a given base document, rather than the document in full.
This response uses the `226` status code, an `IM:` header that describes the differencing algorithm used, and may include a `Delta-Base:` header with the [ETag](Web-HTTP-Reference-Headers-ETag--fa929a4aeb.md) matching the base document associated to the delta.

> [!WARNING]
> Poor support for HTTP delta encodings means there are few implementations.
> Instead, most systems rely solely on [compression methods](Web-HTTP-Guides-Compression--7d1f8d29d4.md) to reduce bandwidth, although a combination of compression and delta encodings is possible.
>
> Even if the client and server support delta encodings, proxies or caches may not, and the complexity of adding HTTP delta encodings to a system may outweigh the benefits.

## Status

```http
226 IM Used
```

## Examples

### Receiving a `208` with the `vcdiff` delta algorithm

In the following `GET` request, a client requests a resource and has a cached version with the ETag `abcd123`.
The `A-IM:` header indicates a preference for `vcdiff` and `diffe` delta algorithms:

```http
GET /resource.txt HTTP/1.1
Host: example.com
A-IM: vcdiff, diffe
If-None-Match: "abcd123"
```

Assuming the server supports delta encodings, it responds with the diff since the version with the ETag `abcd123`.
The `IM` header indicates that the `vcdiff` algorithm is used, and the `Delta-Base:` header indicates that the diff is based on a resource with ETag `abcd123`.

```http
HTTP/1.1 226 IM Used
ETag: "5678a23"
IM: vcdiff
Content-Type: text/plain
Content-Length: 123
Delta-Base: abcd123

...
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status/226)

## See also

- [200](Web-HTTP-Reference-Status-200--6a89325454.md)
- [HTTP request methods](Web-HTTP-Reference-Methods--8deb07e25e.md)
- [HTTP response status codes](Web-HTTP-Reference-Status--c471266999.md)
- [Syndication feed deltas help reduce subscription bandwidth costs](https://www.ctrl.blog/entry/feed-delta-updates/) (2017)
