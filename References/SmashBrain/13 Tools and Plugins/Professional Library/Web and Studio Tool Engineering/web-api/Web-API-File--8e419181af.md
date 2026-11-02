---
title: MDN — File
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/File
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: dda34918a2cd987b1fb73a9187028f1cb19e52e5197b50beffbc802646d638cf
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 208
---

# MDN — File

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Blob](Web-API-Blob--ebae84163e.md) · [DataTransfer](Web-API-DataTransfer--cceb46f6c4.md) · [File: File() constructor](Web-API-File-File--386cdca162.md) · [File: lastModified property](Web-API-File-lastModified--614934aaca.md) · [FileList](Web-API-FileList--feb71d5c59.md) · [FileReader](Web-API-FileReader--1e09fbd27a.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/File) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/file/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/file/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.File`

## Reference text

*[worker availability: see upstream page]*

The **`File`** interface provides information about files and allows JavaScript in a web page to access their content.

`File` objects are generally retrieved from a [FileList](Web-API-FileList--feb71d5c59.md) object returned as a result of a user selecting files using the [input](../web-html/Web-HTML-Reference-Elements-input--468e218f3a.md) element, or from a drag and drop operation's [DataTransfer](Web-API-DataTransfer--cceb46f6c4.md) object.

A `File` object is a specific kind of [Blob](Web-API-Blob--ebae84163e.md), and can be used in any context that a Blob can. In particular, the following APIs accept both `Blob`s and `File` objects:

- [FileReader](Web-API-FileReader--1e09fbd27a.md)
- [URL.createObjectURL()](Web-API-URL-createObjectURL_static--a6930fe5f6.md)
- [Window.createImageBitmap()](Web-API-Window-createImageBitmap--1065e2af18.md) and [WorkerGlobalScope.createImageBitmap()](Web-API-WorkerGlobalScope-createImageBitmap--4d1fb7885a.md)
- the [`body`](Web-API-RequestInit--7425107633.md) option to [fetch()](Web-API-Window-fetch--920006feb5.md)
- [XMLHttpRequest.send()](Web-API-XMLHttpRequest-send--52f4080449.md)

See [Using files from web applications](Web-API-File_API-Using_files_from_web_applications--86739960b7.md) for more information and examples.

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/File)

## Constructor

- [File()](Web-API-File-File--386cdca162.md)
  - : Returns a newly constructed `File`.

## Instance properties

_The `File` interface also inherits properties from the [Blob](Web-API-Blob--ebae84163e.md) interface._

- [File.lastModified](Web-API-File-lastModified--614934aaca.md) *[read-only]*
  - : Returns the last modified time of the file, in millisecond since the UNIX epoch (January 1st, 1970 at Midnight).
- [File.lastModifiedDate](https://developer.mozilla.org/en-US/docs/Web/API/File/lastModifiedDate) *[deprecated]* *[read-only]* [Upstream template: Non-standard_Inline]
  - : Returns the last modified [Date](../web-javascript/Web-JavaScript-Reference-Global_Objects-Date--efe0dc9010.md) of the file referenced by the `File` object.
- [File.name](https://developer.mozilla.org/en-US/docs/Web/API/File/name) *[read-only]*
  - : Returns the name of the file referenced by the `File` object.
- [File.webkitRelativePath](https://developer.mozilla.org/en-US/docs/Web/API/File/webkitRelativePath) *[read-only]*
  - : Returns the path the URL of the `File` is relative to.

## Instance methods

_The `File` interface also inherits methods from the [Blob](Web-API-Blob--ebae84163e.md) interface._

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/File)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/File)

## See also

- [Using files from web applications](Web-API-File_API-Using_files_from_web_applications--86739960b7.md)
- [FileReader](Web-API-FileReader--1e09fbd27a.md)
