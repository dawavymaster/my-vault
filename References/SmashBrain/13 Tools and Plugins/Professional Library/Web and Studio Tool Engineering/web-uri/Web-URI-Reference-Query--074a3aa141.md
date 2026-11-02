---
title: MDN — URI query
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/URI/Reference/Query
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: b71ef8a07b4eefd3d65b7dab57ea6fb0b88dee97775f0d4ebecea1f954e24966
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 156
---

# MDN — URI query

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [URIs](Web-URI--bf798014c0.md) · [URI fragment](Web-URI-Reference-Fragment--4ebdbf920a.md) · [URI path](Web-URI-Reference-Path--bc2351c14b.md) · [URI schemes](Web-URI-Reference-Schemes--0465d15070.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/URI/Reference/Query) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/uri/reference/query/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/uri/reference/query/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `uri-component`
- spec-urls: `https://www.rfc-editor.org/info/rfc3986/#section-3.4`

## Reference text

The **query** of a URI is the section that comes after the [path](Web-URI-Reference-Path--bc2351c14b.md).
It contains non-hierarchical data to identify a resource within the scope of the URI's [scheme](Web-URI-Reference-Schemes--0465d15070.md) and naming authority along with data in the path component.

## Syntax

```url
?query
```

- `query`
  - : A sequence of any characters, except for the `#` character, which starts the [fragment](Web-URI-Reference-Fragment--4ebdbf920a.md).
    The exact format of the query is defined by the resource itself.

## Description

Consider the following URL:

```url
http://www.example.com:80/path/to/myfile.html?key1=value1&key2=value2#SomewhereInTheDocument
```

`?key1=value1&key2=value2` is the query component containing parameters for the web server to process.
The specific parameters in the example are a list of key/value pairs separated by the `&` symbol.
Web servers can use the parameters to modify responses, like applying filtering, search, or sorting results, although this is implementation-specific.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/URI/Reference/Query)

## See also

- [URIs](Web-URI--bf798014c0.md)
