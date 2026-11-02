---
title: 'MDN — FileReaderSync: readAsDataURL() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/FileReaderSync/readAsDataURL
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: f567e638e98555e91df6a4fd1cd26fbdb6372d0729bb476e3458114c89b95b59
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 200
---

# MDN — FileReaderSync: readAsDataURL() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Blob](Web-API-Blob--ebae84163e.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [File](Web-API-File--8e419181af.md) · [FileReader](Web-API-FileReader--1e09fbd27a.md) · [FileReaderSync](Web-API-FileReaderSync--bf8dab5f24.md) · [File and Directory Entries API](Web-API-File_and_Directory_Entries_API--41e40f50c8.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/FileReaderSync/readAsDataURL) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/filereadersync/readasdataurl/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/filereadersync/readasdataurl/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.FileReaderSync.readAsDataURL`

## Reference text

*[worker availability: see upstream page]*

The **`readAsDataURL()`** method of the [FileReaderSync](Web-API-FileReaderSync--bf8dab5f24.md) interface allows you to read [File](Web-API-File--8e419181af.md) or [Blob](Web-API-Blob--ebae84163e.md) objects in a synchronous way into a string representing a data URL. This interface is [only available](Web-API-Web_Workers_API-Functions_and_classes_available_to_worker--aac14d9d59.md) in [workers](Web-API-Worker--631c914a06.md) as it enables synchronous I/O that could potentially block.

## Syntax

```js-nolint
readAsDataURL(blob)
```

### Parameters

- `blob`
  - : The [File](Web-API-File--8e419181af.md) or [Blob](Web-API-Blob--ebae84163e.md) to read.

### Return value

A string representing the input data as a data URL.

### Exceptions

The following exceptions can be raised by this method:

- `NotFoundError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if the resource represented by the DOM [File](Web-API-File--8e419181af.md) or [Blob](Web-API-Blob--ebae84163e.md) cannot be found, e.g., because it has been erased.
- `SecurityError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if one of the following problematic situation is detected:
    - the resource has been modified by a third party;
    - too many read operations are performed simultaneously;
    - the file pointed by the resource is unsafe for a use from the Web (like it is a system file).
- `NotReadableError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if the resource cannot be read due to a permission problem, like a concurrent lock.
- `EncodingError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if the resource is a data URL and exceed the limit length defined by each browser.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/FileReaderSync/readAsDataURL)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/FileReaderSync/readAsDataURL)

## See also

- [File and Directory Entries API](Web-API-File_and_Directory_Entries_API--41e40f50c8.md)
- [File](Web-API-File--8e419181af.md)
- [FileReaderSync](Web-API-FileReaderSync--bf8dab5f24.md)
- [FileReader](Web-API-FileReader--1e09fbd27a.md)
- [Blob](Web-API-Blob--ebae84163e.md)
