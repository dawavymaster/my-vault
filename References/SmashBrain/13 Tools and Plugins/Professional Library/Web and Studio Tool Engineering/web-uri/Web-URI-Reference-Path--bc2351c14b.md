---
title: MDN — URI path
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/URI/Reference/Path
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 8eb023b2a8633925896de687048eccef58cf76c11a16a330005dd9fbb9859f1e
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 222
---

# MDN — URI path

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [URL](../web-api/Web-API-URL--0c7990c7b3.md) · [URIs](Web-URI--bf798014c0.md) · [URI authority](Web-URI-Reference-Authority--8688bdb4c1.md) · [URI fragment](Web-URI-Reference-Fragment--4ebdbf920a.md) · [URI query](Web-URI-Reference-Query--074a3aa141.md) · [URI schemes](Web-URI-Reference-Schemes--0465d15070.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/URI/Reference/Path) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/uri/reference/path/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/uri/reference/path/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `uri-component`
- spec-urls: `https://www.rfc-editor.org/info/rfc3986/#section-3.3`

## Reference text

The **path** of a URI is the section that comes after the [authority](Web-URI-Reference-Authority--8688bdb4c1.md).
It contains data, usually organized in hierarchical form, to identify a resource within the scope of the URI's [scheme](Web-URI-Reference-Schemes--0465d15070.md) and naming authority.

## Syntax

```url
http://example.com:80<path>
urn:<path>
```

The path can contain nearly all characters, except `?` and `#` (which start the [query](Web-URI-Reference-Query--074a3aa141.md) and [fragment](Web-URI-Reference-Fragment--4ebdbf920a.md) respectively), and other characters reserved by the URI scheme. Some schemes (known as _hierarchical schemes_) further parse the path as a sequence of segments separated by slash (`/`) characters; others treat it as a single opaque string.

## Description

The path follows the authority and is terminated by the first question mark (`?`), number sign (`#`), or the end of the URI.
In the following two URIs:

```url
urn:nbn:de:bvb:19-epub-5359-3
https://example.com:80/images/animated/ayse.gif
```

`nbn:de:bvb:19-epub-5359-3` is the path of the [URN](Web-URI-Reference-Schemes-urn--4b5cc8f277.md). `/images/animated/ayse.gif` is the path of the `https` URI.

Every URI has a path component, meaning the paths in the following examples are a forward-slash (`/`) in the first URL and an empty path component in the second:

```url
https://example.com/
https://example.com
```

Browsers, including the [URL](../web-api/Web-API-URL--0c7990c7b3.md) web API, normalize empty paths to `/`.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/URI/Reference/Path)

## See also

- [URIs](Web-URI--bf798014c0.md)
