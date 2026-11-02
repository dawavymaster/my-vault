---
title: MDN — Dictionary-ID header
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Dictionary-ID
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 4d3eb1fb6fb04afafec76f506ca6bed3f123ef3316b986ada62524d5459b4b3a
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 277
upstream_status:
- experimental
---

# MDN — Dictionary-ID header

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Compression Dictionary Transport](Web-HTTP-Guides-Compression_dictionary_transport--58551ba380.md) · [Use-As-Dictionary header](Web-HTTP-Reference-Headers-Use-As-Dictionary--5eb7c42b8f.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Dictionary-ID) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/reference/headers/dictionary-id/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/reference/headers/dictionary-id/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `http-header`
- browser-compat: `http.headers.Dictionary-ID`

## Reference text

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Dictionary-ID)

The HTTP **`Dictionary-ID`** request header references a dictionary that can be used in [Compression Dictionary Transport](https://developer.mozilla.org/en-US/docs/Glossary/Compression%20Dictionary%20Transport) to compress the server's response.

A server can indicate that a resource can be used as a dictionary by sending the [Use-As-Dictionary](Web-HTTP-Reference-Headers-Use-As-Dictionary--5eb7c42b8f.md) header with the response. The server may include an `id` directive in the `Use-As-Dictionary` header, thus assigning an ID value to the dictionary. If the server does this, then when the browser requests a resource that can be compressed using the dictionary, the resource request must include the `Dictionary-ID` header, and its value must match the ID that was given in `Use-As-Dictionary`.

This allows the server to identify and find a dictionary that is referenced by some arbitrary key, rather than having to use the [dictionary hash](https://developer.mozilla.org/en-US/docs/Glossary/hash%20function) as a key (if that approach is used, the server will have to hash every response that includes the `Use-As-Dictionary` header just in case the resource might eventually be used as a dictionary).

Note that while the server can identify and locate the dictionary from its `Dictionary-ID`, it must still check the hash from the `Available-Dictionary` header to confirm that it is a correct match.

See the [Compression Dictionary Transport guide](Web-HTTP-Guides-Compression_dictionary_transport--58551ba380.md) for more information.

## Syntax

```http
Dictionary-ID: "<string-identifier>"
```

## Directives

- `<string-identifier>`
  - : A string representing the dictionary's server-assigned ID.

## Examples

For example, suppose the server has sent a `Use-As-Dictionary` header containing an `id="dictionary-12345"` directive:

```http
Use-As-Dictionary: match="/js/app.*.js", id="dictionary-12345"
```

When the client requests a matching resource, it will include this `id` value in a `Dictionary-ID header`:

```http
Accept-Encoding: gzip, br, zstd, dcb, dcz
Available-Dictionary: :pZGm1Av0IEBKARczz7exkNYsZb8LzaMrV7J32a2fFG4=:
Dictionary-ID: "dictionary-12345"
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Dictionary-ID)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Dictionary-ID)

## See also

- [Compression Dictionary Transport guide](Web-HTTP-Guides-Compression_dictionary_transport--58551ba380.md)
- [Available-Dictionary](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Available-Dictionary)
- [Use-As-Dictionary](Web-HTTP-Reference-Headers-Use-As-Dictionary--5eb7c42b8f.md)
