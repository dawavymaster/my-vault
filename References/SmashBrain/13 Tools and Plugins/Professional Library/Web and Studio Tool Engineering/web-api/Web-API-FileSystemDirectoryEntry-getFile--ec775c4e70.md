---
title: 'MDN — FileSystemDirectoryEntry: getFile() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/FileSystemDirectoryEntry/getFile
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 898ada1de033ecd9ca358a1a1f3c2262cf7af347201e202f0bc8498496727856
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 587
---

# MDN — FileSystemDirectoryEntry: getFile() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [FileReader](Web-API-FileReader--1e09fbd27a.md) · [FileSystemDirectoryEntry](Web-API-FileSystemDirectoryEntry--7132d0fc64.md) · [File and Directory Entries API](Web-API-File_and_Directory_Entries_API--41e40f50c8.md) · [JSON.parse()](../web-javascript/Web-JavaScript-Reference-Global_Objects-JSON-parse--c41aac6af9.md) · [undefined](../web-javascript/Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/FileSystemDirectoryEntry/getFile) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/filesystemdirectoryentry/getfile/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/filesystemdirectoryentry/getfile/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.FileSystemDirectoryEntry.getFile`

## Reference text

The [FileSystemDirectoryEntry](Web-API-FileSystemDirectoryEntry--7132d0fc64.md) interface's method
**`getFile()`** returns a
[FileSystemFileEntry](https://developer.mozilla.org/en-US/docs/Web/API/FileSystemFileEntry) object corresponding to a file contained somewhere
within the directory subtree rooted at the directory on which it's called.

## Syntax

```js-nolint
getFile()
getFile(path)
getFile(path, options)
getFile(path, options, successCallback)
getFile(path, options, successCallback, errorCallback)
```

### Parameters

- `path` *[optional]*
  - : A string specifying the path, relative to the directory on which
    the method is called, describing which file's entry to return.
- `options` *[optional]*
  - : An object which allows you
    to specify whether or not to create the entry if it's missing and if it's an error if
    the file already exists. These options are currently not useful in Web contexts.
    See the [options parameter](#options_parameter) section for more details.
- `successCallback` *[optional]*
  - : A method to be called once the [FileSystemFileEntry](https://developer.mozilla.org/en-US/docs/Web/API/FileSystemFileEntry) has been created.
    The method receives a single parameter: the `FileSystemFileEntry` object
    representing the file in question.
- `errorCallback` *[optional]*
  - : A method to be called if an error occurs. Receives as its sole input parameter a
    [DOMException](Web-API-DOMException--e2b088cb9e.md) object describing the error which occurred.

#### `options` parameter

The `options` parameter object accepts the following parameters:

- `create` *[optional]*
  - : If this property is `true`, and the requested file doesn't exist, the user agent should create it.
    The default is `false`.
    The parent directory must already exist.
- `exclusive` *[optional]*
  - : If `true`, and the `create` option is also `true`, the file must not exist prior to issuing the call.
    Instead, it must be possible for it to be created newly at call time.
    The default is `false`. This parameter is ignored if `create` is `false`.

The table below describes the result of each possible combination of these flags depending on whether or not the target file path already exists.

| `create` option | `exclusive` option | Path condition                 | Result                                                                                                                                    |
| --------------- | ------------------ | ------------------------------ | ----------------------------------------------------------------------------------------------------------------------------------------- |
| `false`         | _Ignored_          | Path exists and is a file      | The `successCallback` is called with a [FileSystemFileEntry](https://developer.mozilla.org/en-US/docs/Web/API/FileSystemFileEntry).                                                                |
| `false`         | _Ignored_          | Path exists but is a directory | The `errorCallback` is called with an appropriate error code (if the callback was provided).                                              |
| `true`          | `false`            | Path exists                    | The existing file is removed and replaced with a new one, then the `successCallback` is called with a [FileSystemFileEntry](https://developer.mozilla.org/en-US/docs/Web/API/FileSystemFileEntry). |
| `true`          | `false`            | Path doesn't exist             | The file is created, then a [FileSystemFileEntry](https://developer.mozilla.org/en-US/docs/Web/API/FileSystemFileEntry) is passed to the `successCallback`.                                        |
| `true`          | `true`             | Path exists                    | The `errorCallback` is called with an appropriate error, such as `DOMException.PATH_EXISTS_ERR`.                                          |
| `true`          | `true`             | Path doesn't exist             | The file is created, then a [FileSystemFileEntry](https://developer.mozilla.org/en-US/docs/Web/API/FileSystemFileEntry) is passed to the `successCallback`.                                        |

### Return value

None ([undefined](../web-javascript/Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md)).

### Exceptions

- `NotFoundError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if the `create` option was not specified (or was specified as
    `false`), and the file doesn't exist.
- `SecurityError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if the request to access the file was denied for security reasons.
- `TypeMismatchError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if the path specified is not a file; it's probably a directory, but might be an
    unsupported file descriptor such as a pipe; this depends on the user agent to some
    extent.

## Examples

In this example, a function is presented whose job it is to locate within a user's app
data directory a JSON file containing a user dictionary for a specified language, then
load that dictionary.

```js
let dictionary = null;

function loadDictionaryForLanguage(appDataDirEntry, lang) {
  dictionary = null;

  appDataDirEntry.getDirectory("Dictionaries", {}, (dirEntry) => {
    dirEntry.getFile(`${lang}-dict.json`, {}, (fileEntry) => {
      fileEntry.file((dictFile) => {
        let reader = new FileReader();

        reader.addEventListener("loadend", () => {
          dictionary = JSON.parse(reader.result);
        });

        reader.readAsText(dictFile);
      });
    });
  });
}
```

The `loadDictionaryForLanguage()` function starts by using
`getDirectory()` to obtain the [FileSystemDirectoryEntry](Web-API-FileSystemDirectoryEntry--7132d0fc64.md) object
representing a subfolder named "Dictionaries" located inside the specified app data
directory. The success callback for this takes the resulting directory entry object and
calls `getFile()` to get a
[FileSystemFileEntry](https://developer.mozilla.org/en-US/docs/Web/API/FileSystemFileEntry) object representing the dictionary file; the success
callback for this, in turn, creates a new [FileReader](Web-API-FileReader--1e09fbd27a.md) and uses it to load
the contents of the file. When that is loaded successfully (as indicated by the
[loadend](https://developer.mozilla.org/en-US/docs/Web/API/FileReader/loadend_event) event being fired), the loaded text is passed into
[JSON.parse()](../web-javascript/Web-JavaScript-Reference-Global_Objects-JSON-parse--c41aac6af9.md) to be reconstituted into a JavaScript object.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/FileSystemDirectoryEntry/getFile)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/FileSystemDirectoryEntry/getFile)

## See also

- [File and Directory Entries API](Web-API-File_and_Directory_Entries_API--41e40f50c8.md)
- [FileSystemFileEntry](https://developer.mozilla.org/en-US/docs/Web/API/FileSystemFileEntry)
