---
title: MDN — FileReaderSync
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/FileReaderSync
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: c51ac9be745c9d7aeea43e1f1665e1ca209f61468e0f0a96e7fe7eb37dd729ea
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 171
---

# MDN — FileReaderSync

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Blob](Web-API-Blob--ebae84163e.md) · [File](Web-API-File--8e419181af.md) · [FileReader](Web-API-FileReader--1e09fbd27a.md) · [FileReaderSync: readAsArrayBuffer() method](Web-API-FileReaderSync-readAsArrayBuffer--8a90a6e5d4.md) · [FileReaderSync: readAsDataURL() method](Web-API-FileReaderSync-readAsDataURL--a3a7543e18.md) · [FileReaderSync: readAsText() method](Web-API-FileReaderSync-readAsText--59b9dcf5cc.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/FileReaderSync) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/filereadersync/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/filereadersync/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.FileReaderSync`

## Reference text

*[worker availability: see upstream page]*

The **`FileReaderSync`** interface allows you to read [File](Web-API-File--8e419181af.md) or [Blob](Web-API-Blob--ebae84163e.md) objects synchronously. This interface is [only available](Web-API-Web_Workers_API-Functions_and_classes_available_to_worker--aac14d9d59.md) in [workers](Web-API-Worker--631c914a06.md) as it enables synchronous I/O that could potentially block.

## Constructor

- [FileReaderSync()](https://developer.mozilla.org/en-US/docs/Web/API/FileReaderSync/FileReaderSync)
  - : Returns a new `FileReaderSync` object.

## Instance properties

This interface does not have any properties.

## Instance methods

- [FileReaderSync.readAsArrayBuffer()](Web-API-FileReaderSync-readAsArrayBuffer--8a90a6e5d4.md)
  - : This method converts a specified [Blob](Web-API-Blob--ebae84163e.md) or a [File](Web-API-File--8e419181af.md) into an [ArrayBuffer](../web-javascript/Web-JavaScript-Reference-Global_Objects-ArrayBuffer--ec22024866.md) representing the input data as a binary string.
- [FileReaderSync.readAsBinaryString()](https://developer.mozilla.org/en-US/docs/Web/API/FileReaderSync/readAsBinaryString) *[deprecated]*
  - : This method converts a specified [Blob](Web-API-Blob--ebae84163e.md) or a [File](Web-API-File--8e419181af.md) into a string representing the input data as a binary string. This method is deprecated, consider using `readAsArrayBuffer()` instead.
- [FileReaderSync.readAsText()](Web-API-FileReaderSync-readAsText--59b9dcf5cc.md)
  - : This method converts a specified [Blob](Web-API-Blob--ebae84163e.md) or a [File](Web-API-File--8e419181af.md) into a string representing the input data as a text string. The optional **`encoding`** parameter indicates the encoding to be used (e.g., iso-8859-1 or UTF-8). If not present, the method will apply a detection algorithm for it.
- [FileReaderSync.readAsDataURL()](Web-API-FileReaderSync-readAsDataURL--a3a7543e18.md)
  - : This method converts a specified [Blob](Web-API-Blob--ebae84163e.md) or a [File](Web-API-File--8e419181af.md) into a string representing the input data as a data URL.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/FileReaderSync)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/FileReaderSync)

## See also

- [FileReader](Web-API-FileReader--1e09fbd27a.md)
- [Blob](Web-API-Blob--ebae84163e.md)
- [File](Web-API-File--8e419181af.md)
