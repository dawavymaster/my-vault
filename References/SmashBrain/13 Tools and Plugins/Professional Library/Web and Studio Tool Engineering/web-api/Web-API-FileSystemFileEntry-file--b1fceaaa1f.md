---
title: 'MDN — FileSystemFileEntry: file() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/FileSystemFileEntry/file
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 11f3a29ff7117ec9410777e581b81f86e69c5b895615176641972b7c5fa98241
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 194
---

# MDN — FileSystemFileEntry: file() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [File](Web-API-File--8e419181af.md) · [FileReader](Web-API-FileReader--1e09fbd27a.md) · [File and Directory Entries API](Web-API-File_and_Directory_Entries_API--41e40f50c8.md) · [undefined](../web-javascript/Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/FileSystemFileEntry/file) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/filesystemfileentry/file/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/filesystemfileentry/file/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.FileSystemFileEntry.file`

## Reference text

The [FileSystemFileEntry](https://developer.mozilla.org/en-US/docs/Web/API/FileSystemFileEntry) interface's method
**`file()`** returns a
[File](Web-API-File--8e419181af.md) object which can be used to read data from the file represented by
the directory entry.

## Syntax

```js-nolint
file(successCallback)
file(successCallback, errorCallback)
```

### Parameters

- `successCallback`
  - : A callback function which is called when the [File](Web-API-File--8e419181af.md) has been created
    successfully; the `File` is passed into the callback as the only parameter.
- `errorCallback` *[optional]*
  - : If provided, this must be a method which is called when an error occurs while trying
    to create the [File](Web-API-File--8e419181af.md). This callback receives as input a
    [DOMException](Web-API-DOMException--e2b088cb9e.md) object describing the error.

### Return value

None ([undefined](../web-javascript/Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md)).

## Examples

This example establishes a method, `readFile()`, reads a text file and calls
a specified callback function with the received text (in a string)
once the read is completed. If an error occurs, a specified (optional) error callback is
called.

```js
function readFile(entry, successCallback, errorCallback) {
  entry.file((file) => {
    let reader = new FileReader();

    reader.onload = () => {
      successCallback(reader.result);
    };

    reader.onerror = () => {
      errorCallback(reader.error);
    };

    reader.readAsText(file);
  }, errorCallback);
}
```

This function calls `file()`, specifying as its success callback a method
which proceeds to use a [FileReader](Web-API-FileReader--1e09fbd27a.md) to read the file as text. The
FileReader's [load](https://developer.mozilla.org/en-US/docs/Web/API/FileReader/load_event) event handler is set up to deliver the loaded string to
the `successCallback` specified when the `readFile()` method was
called; similarly, its [error](https://developer.mozilla.org/en-US/docs/Web/API/FileReader/error_event) handler is set up to call the
`errorCallback` specified.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/FileSystemFileEntry/file)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/FileSystemFileEntry/file)

## See also

- [File and Directory Entries API](Web-API-File_and_Directory_Entries_API--41e40f50c8.md)
