---
title: MDN — FileSystemHandle
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/FileSystemHandle
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 79aafb804ddc3bbdc274c45a30dac509e1f0a58a6a31722b57446ad20bd1e038
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 248
---

# MDN — FileSystemHandle

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [FileSystemDirectoryHandle](Web-API-FileSystemDirectoryHandle--8944f9ac6b.md) · [FileSystemFileHandle](Web-API-FileSystemFileHandle--611ab8691f.md) · [FileSystemHandle: queryPermission() method](Web-API-FileSystemHandle-queryPermission--fee05c06b3.md) · [FileSystemHandle: requestPermission() method](Web-API-FileSystemHandle-requestPermission--ee5410b55e.md) · [File System API](Web-API-File_System_API--ad68eb0532.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/FileSystemHandle) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/filesystemhandle/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/filesystemhandle/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.FileSystemHandle`

## Reference text

*[secure context required]**[worker availability: see upstream page]*

The **`FileSystemHandle`** interface of the [File System API](https://developer.mozilla.org/en-US/docs/Web/API/File%20System%20API) is an object which represents a file or directory entry. Multiple handles can represent the same entry. For the most part you do not work with `FileSystemHandle` directly but rather its child interfaces [FileSystemFileHandle](Web-API-FileSystemFileHandle--611ab8691f.md) and [FileSystemDirectoryHandle](Web-API-FileSystemDirectoryHandle--8944f9ac6b.md).

## Interfaces based on FileSystemHandle

Below is a list of interfaces based on the `FileSystemHandle` interface.

- [FileSystemFileHandle](Web-API-FileSystemFileHandle--611ab8691f.md)
  - : Represents a handle to a file entry.
- [FileSystemDirectoryHandle](Web-API-FileSystemDirectoryHandle--8944f9ac6b.md)
  - : Provides a handle to a directory entry.

## Instance properties

- [kind](https://developer.mozilla.org/en-US/docs/Web/API/FileSystemHandle/kind) *[read-only]*
  - : Returns the type of entry. This is `'file'` if the associated entry is a file or `'directory'`.
- [name](https://developer.mozilla.org/en-US/docs/Web/API/FileSystemHandle/name) *[read-only]*
  - : Returns the name of the associated entry.

## Instance methods

- [isSameEntry()](https://developer.mozilla.org/en-US/docs/Web/API/FileSystemHandle/isSameEntry)
  - : Compares two handles to see if the associated entries (either a file or directory) match.
- [queryPermission()](Web-API-FileSystemHandle-queryPermission--fee05c06b3.md) *[experimental]*
  - : Queries the current permission state of the current handle.
- [remove()](https://developer.mozilla.org/en-US/docs/Web/API/FileSystemHandle/remove) *[experimental]* [Upstream template: Non-standard_Inline]
  - : Requests removal of the entry represented by the handle from the underlying file system.
- [requestPermission()](Web-API-FileSystemHandle-requestPermission--ee5410b55e.md) *[experimental]*
  - : Requests read or readwrite permissions for the file handle.

## Examples

### Checking Type

The below code allows the user to choose a file from the file picker and then tests to see whether the handle returned is a file or directory

```js
// store a reference to our file handle
let fileHandle;

async function getFile() {
  // open file picker
  [fileHandle] = await window.showOpenFilePicker();

  if (fileHandle.kind === "file") {
    // run file code
  } else if (fileHandle.kind === "directory") {
    // run directory code
  }
}
```

### Query/Request Permissions

The following asynchronous function returns true if user has granted read or readwrite permissions to the file handle. Permission is requested if not.

```js
// fileHandle is a FileSystemFileHandle
// withWrite is a boolean set to true if write

async function verifyPermission(fileHandle, withWrite) {
  const opts = {};
  if (withWrite) {
    opts.mode = "readwrite";
  }

  // Check if we already have permission, if so, return true.
  if ((await fileHandle.queryPermission(opts)) === "granted") {
    return true;
  }

  // Request permission to the file, if the user grants permission, return true.
  if ((await fileHandle.requestPermission(opts)) === "granted") {
    return true;
  }

  // The user did not grant permission, return false.
  return false;
}
```

### Comparing Entries

The following function compares a single entry with an array of entries, and returns a new array with any matching entries removed.

```js
function removeMatches(fileEntry, entriesArr) {
  const newArr = entriesArr.filter((entry) => !fileEntry.isSameEntry(entry));

  return newArr;
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/FileSystemHandle)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/FileSystemHandle)

## See also

- [File System API](Web-API-File_System_API--ad68eb0532.md)
- [The File System Access API: simplifying access to local files](https://developer.chrome.com/docs/capabilities/web-apis/file-system-access)
