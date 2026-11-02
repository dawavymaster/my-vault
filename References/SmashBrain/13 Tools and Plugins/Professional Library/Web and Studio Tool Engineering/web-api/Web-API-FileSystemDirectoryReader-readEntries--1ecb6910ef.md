---
title: 'MDN — FileSystemDirectoryReader: readEntries() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/FileSystemDirectoryReader/readEntries
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 3f3700f7752b8181d846c606c5900415b86d3a43c2fc95787d72bea48cbeb8f7
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 206
---

# MDN — FileSystemDirectoryReader: readEntries() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [DataTransferItem: webkitGetAsEntry() method](Web-API-DataTransferItem-webkitGetAsEntry--7ddd7bd702.md) · [FileSystem](Web-API-FileSystem--0da53eadf4.md) · [FileSystemDirectoryEntry](Web-API-FileSystemDirectoryEntry--7132d0fc64.md) · [FileSystemEntry](Web-API-FileSystemEntry--05c2426188.md) · [File and Directory Entries API](Web-API-File_and_Directory_Entries_API--41e40f50c8.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/FileSystemDirectoryReader/readEntries) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/filesystemdirectoryreader/readentries/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/filesystemdirectoryreader/readentries/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.FileSystemDirectoryReader.readEntries`

## Reference text

The [FileSystemDirectoryReader](https://developer.mozilla.org/en-US/docs/Web/API/FileSystemDirectoryReader) interface's **`readEntries()`** method retrieves the directory entries
within the directory being read and delivers them in an array to a provided callback function.

The objects in the array are all based upon [FileSystemEntry](Web-API-FileSystemEntry--05c2426188.md).
Generally, they are either [FileSystemFileEntry](https://developer.mozilla.org/en-US/docs/Web/API/FileSystemFileEntry) objects, which represent standard files, or [FileSystemDirectoryEntry](Web-API-FileSystemDirectoryEntry--7132d0fc64.md) objects, which represent directories.

## Syntax

```js-nolint
readEntries(successCallback)
readEntries(successCallback, errorCallback)
```

### Parameters

- `successCallback`
  - : A function which is called when the directory's contents have been retrieved. The
    function receives a single input parameter: an array of file system entry objects,
    each based on [FileSystemEntry](Web-API-FileSystemEntry--05c2426188.md). Generally, they are either
    [FileSystemFileEntry](https://developer.mozilla.org/en-US/docs/Web/API/FileSystemFileEntry) objects, which represent standard files, or
    [FileSystemDirectoryEntry](Web-API-FileSystemDirectoryEntry--7132d0fc64.md) objects, which represent directories. If there
    are no files left, or you've already called `readEntries()` on this
    [FileSystemDirectoryReader](https://developer.mozilla.org/en-US/docs/Web/API/FileSystemDirectoryReader), the array is empty.
- `errorCallback` *[optional]*
  - : A callback function which is called if an error occurs while reading from the
    directory. It receives one input parameter: a [DOMException](Web-API-DOMException--e2b088cb9e.md) object
    describing the error which occurred.

### Return value

None ([undefined](../web-javascript/Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md)).

## Examples

See [`DataTransferItem.webkitGetAsEntry()`](Web-API-DataTransferItem-webkitGetAsEntry--7ddd7bd702.md) for example code that uses this method.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/FileSystemDirectoryReader/readEntries)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/FileSystemDirectoryReader/readEntries)

In Chromium-based browsers, `readEntries()` will only return the first 100 `FileSystemEntry` instances. In order to obtain all of the
instances, `readEntries()` must be called multiple times.

## See also

- [File and Directory Entries API](Web-API-File_and_Directory_Entries_API--41e40f50c8.md)
- [FileSystemDirectoryEntry](Web-API-FileSystemDirectoryEntry--7132d0fc64.md)
- [FileSystem](Web-API-FileSystem--0da53eadf4.md)
