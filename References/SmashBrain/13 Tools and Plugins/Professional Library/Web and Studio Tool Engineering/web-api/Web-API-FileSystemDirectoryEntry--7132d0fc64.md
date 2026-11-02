---
title: MDN — FileSystemDirectoryEntry
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/FileSystemDirectoryEntry
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: ef79f313cb71df35b71516a2cb2bcc883da4c7a04834d20c55266f01a0370faa
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 248
---

# MDN — FileSystemDirectoryEntry

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [FileSystemDirectoryEntry: getDirectory() method](Web-API-FileSystemDirectoryEntry-getDirectory--67b3a24575.md) · [FileSystemDirectoryEntry: getFile() method](Web-API-FileSystemDirectoryEntry-getFile--ec775c4e70.md) · [FileSystemEntry](Web-API-FileSystemEntry--05c2426188.md) · [File and Directory Entries API](Web-API-File_and_Directory_Entries_API--41e40f50c8.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/FileSystemDirectoryEntry) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/filesystemdirectoryentry/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/filesystemdirectoryentry/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.FileSystemDirectoryEntry`

## Reference text

The **`FileSystemDirectoryEntry`** interface of the [File and Directory Entries API](Web-API-File_and_Directory_Entries_API--41e40f50c8.md) represents a directory in a file system. It provides methods which make it possible to access and manipulate the files in a directory, as well as to access the entries within the directory.

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/FileSystemDirectoryEntry)

## Basic concepts

You can create a new directory by calling [getDirectory()](Web-API-FileSystemDirectoryEntry-getDirectory--67b3a24575.md). If you want to create subdirectories, create each child directory in sequence. If you try creating a directory using a full path that includes parent directories that do not exist yet, an error is returned. So create the hierarchy by recursively adding a new path after creating the parent directory.

### Example

In the following code snippet, we create a directory called "Documents."

```js
// Taking care of the browser-specific prefixes.
window.requestFileSystem =
  window.requestFileSystem || window.webkitRequestFileSystem;
window.directoryEntry = window.directoryEntry || window.webkitDirectoryEntry;

// …

function onFs(fs) {
  fs.root.getDirectory(
    "Documents",
    { create: true },
    (directoryEntry) => {
      // directoryEntry.isFile === false
      // directoryEntry.isDirectory === true
      // directoryEntry.name === 'Documents'
      // directoryEntry.fullPath === '/Documents'
    },
    onError,
  );
}

// Opening a file system with temporary storage
window.requestFileSystem(TEMPORARY, 1024 * 1024 /* 1MB */, onFs, onError);
```

## Instance properties

_This interface has no properties of its own, but inherits properties from its parent interface, [FileSystemEntry](Web-API-FileSystemEntry--05c2426188.md)._

## Instance methods

_This interface inherits methods from its parent interface, [FileSystemEntry](Web-API-FileSystemEntry--05c2426188.md)._

- [createReader()](https://developer.mozilla.org/en-US/docs/Web/API/FileSystemDirectoryEntry/createReader)
  - : Creates a [FileSystemDirectoryReader](https://developer.mozilla.org/en-US/docs/Web/API/FileSystemDirectoryReader) object which can be used to read the entries in this directory.
- [getDirectory()](Web-API-FileSystemDirectoryEntry-getDirectory--67b3a24575.md)
  - : Returns a `FileSystemDirectoryEntry` object representing a directory located at a given path, relative to the directory on which the method is called.
- [getFile()](Web-API-FileSystemDirectoryEntry-getFile--ec775c4e70.md)
  - : Returns a [FileSystemFileEntry](https://developer.mozilla.org/en-US/docs/Web/API/FileSystemFileEntry) object representing a file located within the directory's hierarchy, given a path relative to the directory on which the method is called.
- [removeRecursively()](https://developer.mozilla.org/en-US/docs/Web/API/FileSystemDirectoryEntry/removeRecursively) *[deprecated]* [Upstream template: Non-standard_inline]
  - : Removes the directory as well as all of its content, hierarchically iterating over its entire subtree of descendant files and directories.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/FileSystemDirectoryEntry)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/FileSystemDirectoryEntry)

## See also

- [File and Directory Entries API](Web-API-File_and_Directory_Entries_API--41e40f50c8.md)
- [FileSystemDirectoryReader](https://developer.mozilla.org/en-US/docs/Web/API/FileSystemDirectoryReader)
- [FileSystemEntry](Web-API-FileSystemEntry--05c2426188.md)
- [FileSystemFileEntry](https://developer.mozilla.org/en-US/docs/Web/API/FileSystemFileEntry)
