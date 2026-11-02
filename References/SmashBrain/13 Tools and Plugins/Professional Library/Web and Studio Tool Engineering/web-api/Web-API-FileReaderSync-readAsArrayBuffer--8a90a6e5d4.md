---
title: 'MDN — FileReaderSync: readAsArrayBuffer() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/FileReaderSync/readAsArrayBuffer
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 0874695f58ef12b0bb8978269ac1b52de661d0bd2443476ebbb2424109e742b3
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 182
---

# MDN — FileReaderSync: readAsArrayBuffer() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Blob](Web-API-Blob--ebae84163e.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [File](Web-API-File--8e419181af.md) · [FileReader](Web-API-FileReader--1e09fbd27a.md) · [FileReaderSync](Web-API-FileReaderSync--bf8dab5f24.md) · [Functions and classes available to Web Workers](Web-API-Web_Workers_API-Functions_and_classes_available_to_worker--aac14d9d59.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/FileReaderSync/readAsArrayBuffer) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/filereadersync/readasarraybuffer/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/filereadersync/readasarraybuffer/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.FileReaderSync.readAsArrayBuffer`

## Reference text

*[worker availability: see upstream page]*

The **`readAsArrayBuffer()`** method of the [FileReaderSync](Web-API-FileReaderSync--bf8dab5f24.md) interface allows you to read [File](Web-API-File--8e419181af.md) or [Blob](Web-API-Blob--ebae84163e.md) objects in a synchronous way into an [ArrayBuffer](../web-javascript/Web-JavaScript-Reference-Global_Objects-ArrayBuffer--ec22024866.md). This interface is [only available](Web-API-Web_Workers_API-Functions_and_classes_available_to_worker--aac14d9d59.md) in [workers](Web-API-Worker--631c914a06.md) as it enables synchronous I/O that could potentially block.

## Syntax

```js-nolint
readAsArrayBuffer(blob)
```

### Parameters

- `blob`
  - : The [File](Web-API-File--8e419181af.md) or [Blob](Web-API-Blob--ebae84163e.md) to read into the [File](Web-API-File--8e419181af.md) or [ArrayBuffer](../web-javascript/Web-JavaScript-Reference-Global_Objects-ArrayBuffer--ec22024866.md).

### Return value

An [ArrayBuffer](../web-javascript/Web-JavaScript-Reference-Global_Objects-ArrayBuffer--ec22024866.md) representing the file's data.

### Exceptions

The following exceptions can be raised by this method:

- `NotFoundError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if the resource represented by the DOM [File](Web-API-File--8e419181af.md) or [Blob](Web-API-Blob--ebae84163e.md) cannot be found, e.g., because it has been erased.
- `SecurityError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if one of the following problematic situation is detected:
    - the resource has been modified by a third party;
    - too many read are performed simultaneously;
    - the file pointed by the resource is unsafe for a use from the Web (like it is a system file).
- `NotReadableError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if the resource cannot be read due to a permission problem, like a concurrent lock.
- `EncodingError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if the resource is a data URL and exceed the limit length defined by each browser.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/FileReaderSync/readAsArrayBuffer)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/FileReaderSync/readAsArrayBuffer)

## See also

- [File API](https://developer.mozilla.org/en-US/docs/Web/API/File%20API)
- [File](Web-API-File--8e419181af.md)
- [FileReaderSync](Web-API-FileReaderSync--bf8dab5f24.md)
- [FileReader](Web-API-FileReader--1e09fbd27a.md)
- [Blob](Web-API-Blob--ebae84163e.md)
