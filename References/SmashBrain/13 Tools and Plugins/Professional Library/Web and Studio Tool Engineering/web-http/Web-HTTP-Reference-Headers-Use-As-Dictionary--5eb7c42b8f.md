---
title: MDN — Use-As-Dictionary header
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Use-As-Dictionary
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 32bbf18120013eed9430c663f48bbf1b527661bfd75ca843a8963305e893cc5f
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 457
upstream_status:
- experimental
---

# MDN — Use-As-Dictionary header

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Request: destination property](../web-api/Web-API-Request-destination--0e9848a408.md) · [URL Pattern API](../web-api/Web-API-URL_Pattern_API--3c748c76df.md) · [HTTP caching](Web-HTTP-Guides-Caching--c7a858d8c2.md) · [Compression Dictionary Transport](Web-HTTP-Guides-Compression_dictionary_transport--58551ba380.md) · [Dictionary-ID header](Web-HTTP-Reference-Headers-Dictionary-ID--d3bc116ea4.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Use-As-Dictionary) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/reference/headers/use-as-dictionary/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/reference/headers/use-as-dictionary/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `http-header`
- browser-compat: `http.headers.Use-As-Dictionary`

## Reference text

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Use-As-Dictionary)

The HTTP **`Use-As-Dictionary`** response header lists the matching criteria that the [Compression Dictionary Transport](https://developer.mozilla.org/en-US/docs/Glossary/Compression%20Dictionary%20Transport) dictionary can be used for, for future requests.

The browser uses the dictionary only while the response that carries this header is [fresh](Web-HTTP-Guides-Caching--c7a858d8c2.md), or while `stale-while-revalidate` still allows that response to be served stale. A response sent with `no-cache` or `no-store` is never used as a dictionary, and one sent with `must-revalidate` is used only until its `max-age` runs out. See [Dictionary freshness](Web-HTTP-Guides-Compression_dictionary_transport--58551ba380.md) for more details.

See the [Compression Dictionary Transport guide](Web-HTTP-Guides-Compression_dictionary_transport--58551ba380.md) for more information.

## Syntax

```http
Use-As-Dictionary: match="<url-pattern>"
Use-As-Dictionary: match-dest=("<destination1>" "<destination2>", …)
Use-As-Dictionary: id="<string-identifier>"
Use-As-Dictionary: type="raw"

// Multiple, in any order
Content-Encoding: match="<url-pattern>", match-dest=("<destination1>")
```

## Directives

- `match`
  - : A string value containing a [URL Pattern](../web-api/Web-API-URL_Pattern_API--3c748c76df.md): only resources whose URLs match this pattern may use this resource as a dictionary. Regular expression capturing groups are not allowed, so [URLPattern.hasRegExpGroups](https://developer.mozilla.org/en-US/docs/Web/API/URLPattern/hasRegExpGroups) must be `false`.
- `match-dest`
  - : A space-separated list of strings, with each string in quotes and the whole value enclosed in parentheses, that provides a list of [Fetch request destinations](../web-api/Web-API-Request-destination--0e9848a408.md) that requests must match if they are to use this dictionary.
- `id`
  - : A string value that specifies a server identifier for the dictionary. This ID value will then be added in the [Dictionary-ID](Web-HTTP-Reference-Headers-Dictionary-ID--d3bc116ea4.md) request header when the browser requests a resource which can use this dictionary.
- `type`
  - : A string value that describes the file format of the supplied dictionary. Currently only `raw` is supported (which is the default) so this is more for future compatibility.

## Examples

### Path prefix

```http
Use-As-Dictionary: match="/product/*"
```

This says the dictionary is only to be used for URLs starting with `/product/`.

### Versioned directories

```http
Use-As-Dictionary: match="/app/*/main.js"
```

This uses a wildcard to match multiple versions of a file.

### Destinations

```http
Use-As-Dictionary: match="/product/*", match-dest=("document")
```

This uses `match-dest` to ensure the dictionary is only used for `document` requests so `<script src="/product/js/app.js">` resource requests for example would not match.

```http
Use-As-Dictionary: match="/product/*", match-dest=("document" "frame")
```

This would allow the dictionary to match both top-level documents and iframes.

### Id

```http
Use-As-Dictionary: match="/product/*", id="dictionary-12345"
```

When `Use-As-Dictionary` includes an `id` directive, as in this example, the `id` value will be included in the [Dictionary-ID](Web-HTTP-Reference-Headers-Dictionary-ID--d3bc116ea4.md) request header for resources that can use this dictionary. The resource request will also include the SHA-256 hash of the dictionary surrounded by colons in the [Available-Dictionary](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Available-Dictionary) header:

```http
Accept-Encoding: gzip, br, zstd, dcb, dcz
Available-Dictionary: :pZGm1Av0IEBKARczz7exkNYsZb8LzaMrV7J32a2fFG4=:
Dictionary-ID: "dictionary-12345"
```

The server must still check the hash from the `Available-Dictionary` header — the `Dictionary-ID` is additional information for the server to identify the dictionary but does not replace the need for the `Available-Dictionary` header.

### Type

```http
Use-As-Dictionary: match="/product/*", type="raw"
```

Currently, only `raw` is supported (which is the default) so this is more for future compatibility.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Use-As-Dictionary)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Use-As-Dictionary)

## See also

- [Compression Dictionary Transport guide](Web-HTTP-Guides-Compression_dictionary_transport--58551ba380.md)
- [Available-Dictionary](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Available-Dictionary)
- [Dictionary-ID](Web-HTTP-Reference-Headers-Dictionary-ID--d3bc116ea4.md)
