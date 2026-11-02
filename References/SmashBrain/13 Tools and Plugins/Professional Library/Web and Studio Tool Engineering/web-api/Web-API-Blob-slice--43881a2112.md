---
title: 'MDN — Blob: slice() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Blob/slice
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 48dfa08698df7a2ba64511b26190bd43fbe51410a7927ab6045cbac0e2aef277
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 240
---

# MDN — Blob: slice() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Blob](Web-API-Blob--ebae84163e.md) · [Using files from web applications](Web-API-File_API-Using_files_from_web_applications--86739960b7.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Blob/slice) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/blob/slice/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/blob/slice/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.Blob.slice`

## Reference text

*[worker availability: see upstream page]*

The **`slice()`** method of the [Blob](Web-API-Blob--ebae84163e.md) interface
creates and returns a new `Blob` object which contains data from a subset of
the blob on which it's called.

## Syntax

```js-nolint
slice()
slice(start)
slice(start, end)
slice(start, end, contentType)
```

### Parameters

- `start` *[optional]*
  - : An index into the [Blob](Web-API-Blob--ebae84163e.md) indicating the first byte to include in the
    new [Blob](Web-API-Blob--ebae84163e.md). If you specify a negative value, it's treated as an offset
    from the end of the [Blob](Web-API-Blob--ebae84163e.md) toward the beginning. For example, -10 would
    be the 10th from last byte in the [Blob](Web-API-Blob--ebae84163e.md). The default value is 0. If you
    specify a value for `start` that is larger than the size of the source
    [Blob](Web-API-Blob--ebae84163e.md), the returned [Blob](Web-API-Blob--ebae84163e.md) has size 0 and contains no data.
- `end` *[optional]*
  - : An index into the [Blob](Web-API-Blob--ebae84163e.md) indicating the first byte that will _not_ be
    included in the new [Blob](Web-API-Blob--ebae84163e.md) (i.e., the byte exactly at this index is not
    included). If you specify a negative value, it's treated as an offset from the end of
    the [Blob](Web-API-Blob--ebae84163e.md) toward the beginning. For example, -10 would be the 10th from
    last byte in the [Blob](Web-API-Blob--ebae84163e.md). The default value is `size`.
- `contentType` *[optional]*
  - : The content type to assign to the new [Blob](Web-API-Blob--ebae84163e.md); this will be the value of
    its `type` property. The default value is an empty string.

### Return value

A new [Blob](Web-API-Blob--ebae84163e.md) object containing the specified subset of the data contained
within the blob on which this method was called. The original blob is not altered.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Blob/slice)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Blob/slice)

## See also

- [Blob](Web-API-Blob--ebae84163e.md)
- [Using files from web applications](Web-API-File_API-Using_files_from_web_applications--86739960b7.md)
