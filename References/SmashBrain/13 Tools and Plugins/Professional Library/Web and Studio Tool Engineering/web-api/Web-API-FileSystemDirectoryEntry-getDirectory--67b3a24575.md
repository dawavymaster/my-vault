---
title: 'MDN — FileSystemDirectoryEntry: getDirectory() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/FileSystemDirectoryEntry/getDirectory
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: f93dd388fb7a1a5b77a57725783bbbf0267e68faf5137ec824a7fd0a96a77f2a
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 601
---

# MDN — FileSystemDirectoryEntry: getDirectory() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [FileReader](Web-API-FileReader--1e09fbd27a.md) · [FileSystemDirectoryEntry](Web-API-FileSystemDirectoryEntry--7132d0fc64.md) · [FileSystemDirectoryEntry: getFile() method](Web-API-FileSystemDirectoryEntry-getFile--ec775c4e70.md) · [File and Directory Entries API](Web-API-File_and_Directory_Entries_API--41e40f50c8.md) · [JSON.parse()](../web-javascript/Web-JavaScript-Reference-Global_Objects-JSON-parse--c41aac6af9.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/FileSystemDirectoryEntry/getDirectory) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/filesystemdirectoryentry/getdirectory/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/filesystemdirectoryentry/getdirectory/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.FileSystemDirectoryEntry.getDirectory`

## Reference text

The [FileSystemDirectoryEntry](Web-API-FileSystemDirectoryEntry--7132d0fc64.md) interface's method
**`getDirectory()`** returns a
[FileSystemDirectoryEntry](Web-API-FileSystemDirectoryEntry--7132d0fc64.md) object corresponding to a directory contained
somewhere within the directory subtree rooted at the directory on which it's called.

## Syntax

```js-nolint
getDirectory()
getDirectory(path)
getDirectory(path, options)
getDirectory(path, options, successCallback)
getDirectory(path, options, successCallback, errorCallback)
```

### Parameters

- `path` *[optional]*
  - : A string representing an absolute path or a path relative to the
    directory on which the method is called, describing which directory entry to return.
    Absolute paths may not be able to be used, for security reasons.
- `options` *[optional]*
  - : An object which allows you
    to specify whether or not to create the entry if it's missing and if it's an error if
    the file already exists. These options are currently not useful in Web contexts.
    See the [options parameter](#options_parameter) section for more details.
- `successCallback` *[optional]*
  - : A method to be called once the [FileSystemDirectoryEntry](Web-API-FileSystemDirectoryEntry--7132d0fc64.md) has been
    created. The method receives a single parameter: the
    `FileSystemDirectoryEntry` object representing the directory in question.
- `errorCallback` *[optional]*
  - : A method to be called if an error occurs. Receives as its sole input parameter a
    [DomException](Web-API-DOMException--e2b088cb9e.md) object describing the error which occurred.

#### `options` parameter

The `options` parameter object accepts the following parameters:

- `create` *[optional]*
  - : If this property is `true`, and the requested directory doesn't exist, the user agent should create it.
    The default is `false`.
    The parent directory must already exist.
- `exclusive` *[optional]*
  - : If `true`, and the `create` option is also `true`, the directory must not exist prior to issuing the call.
    Instead, it must be possible for it to be created newly at call time.
    The default is `false`. This parameter is ignored if `create` is `false`.

The table below describes the result of each possible combination of these flags depending on whether or not the target directory path already exists.

| `create` option | `exclusive` option | Path condition                 | Result                                                                                                                                              |
| --------------- | ------------------ | ------------------------------ | --------------------------------------------------------------------------------------------------------------------------------------------------- |
| `false`         | _Ignored_          | Path exists and is a directory | The `successCallback` is called with a [FileSystemDirectoryEntry](Web-API-FileSystemDirectoryEntry--7132d0fc64.md).                                                                     |
| `false`         | _Ignored_          | Path exists but is a file      | The `errorCallback` is called with an appropriate error code (if the callback was provided).                                                        |
| `true`          | `false`            | Path exists                    | The existing directory is removed and replaced with a new one, then the `successCallback` is called with a [FileSystemDirectoryEntry](Web-API-FileSystemDirectoryEntry--7132d0fc64.md). |
| `true`          | `false`            | Path doesn't exist             | The directory is created, then a [FileSystemDirectoryEntry](Web-API-FileSystemDirectoryEntry--7132d0fc64.md) is passed to the `successCallback`.                                        |
| `true`          | `true`             | Path exists                    | The `errorCallback` is called with an appropriate error, such as `DOMException.PATH_EXISTS_ERR`.                                                    |
| `true`          | `true`             | Path doesn't exist             | The directory is created, then a [FileSystemDirectoryEntry](Web-API-FileSystemDirectoryEntry--7132d0fc64.md) is passed to the `successCallback`.                                        |

### Return value

None ([undefined](../web-javascript/Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md)).

### Exceptions

- `NotFoundError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if the `create` option was not specified (or was specified as
    `false`), and the directory doesn't exist.
- `SecurityError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if the request to access the directory was denied for security reasons.
- `TypeMismatchError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if the path specified is not a directory; it's probably a file, but might be an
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
calls [getFile()](Web-API-FileSystemDirectoryEntry-getFile--ec775c4e70.md) to get a
[FileSystemFileEntry](https://developer.mozilla.org/en-US/docs/Web/API/FileSystemFileEntry) object representing the dictionary file; the success
callback for this, in turn, creates a new [FileReader](Web-API-FileReader--1e09fbd27a.md) and uses it to load
the contents of the file. When that is loaded successfully (as indicated by the
[loadend](https://developer.mozilla.org/en-US/docs/Web/API/FileReader/loadend_event) event being fired), the loaded text is passed into
[JSON.parse()](../web-javascript/Web-JavaScript-Reference-Global_Objects-JSON-parse--c41aac6af9.md) to be reconstituted into a JavaScript object.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/FileSystemDirectoryEntry/getDirectory)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/FileSystemDirectoryEntry/getDirectory)

## See also

- [File and Directory Entries API](Web-API-File_and_Directory_Entries_API--41e40f50c8.md)
- [FileSystemDirectoryEntry](Web-API-FileSystemDirectoryEntry--7132d0fc64.md)
