---
title: MDN — FileSystemDirectoryHandle
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/FileSystemDirectoryHandle
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 46ed6febdc5aa2de72329aefd828309b9a0c0303224a9b922c708e37c59720e4
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 301
---

# MDN — FileSystemDirectoryHandle

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DataTransferItem: getAsFileSystemHandle() method](Web-API-DataTransferItem-getAsFileSystemHandle--225a374b57.md) · [FileSystemDirectoryHandle: getDirectoryHandle() method](Web-API-FileSystemDirectoryHandle-getDirectoryHandle--37981bb425.md) · [FileSystemDirectoryHandle: getFileHandle() method](Web-API-FileSystemDirectoryHandle-getFileHandle--0ac507714c.md) · [FileSystemDirectoryHandle: removeEntry() method](Web-API-FileSystemDirectoryHandle-removeEntry--cda17b0f2b.md) · [FileSystemFileHandle](Web-API-FileSystemFileHandle--611ab8691f.md) · [FileSystemHandle](Web-API-FileSystemHandle--ee6f5c7480.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/FileSystemDirectoryHandle) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/filesystemdirectoryhandle/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/filesystemdirectoryhandle/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.FileSystemDirectoryHandle`

## Reference text

*[secure context required]**[worker availability: see upstream page]*

The **`FileSystemDirectoryHandle`** interface of the [File System API](https://developer.mozilla.org/en-US/docs/Web/API/File%20System%20API) provides a handle to a file system directory.

The interface can be accessed via the [window.showDirectoryPicker()](Web-API-Window-showDirectoryPicker--9cd5438ce0.md), [StorageManager.getDirectory()](Web-API-StorageManager-getDirectory--4f117b2515.md), [DataTransferItem.getAsFileSystemHandle()](Web-API-DataTransferItem-getAsFileSystemHandle--225a374b57.md), and [FileSystemDirectoryHandle.getDirectoryHandle()](Web-API-FileSystemDirectoryHandle-getDirectoryHandle--37981bb425.md) methods.

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/FileSystemDirectoryHandle)

## Instance properties

_Inherits properties from its parent, [FileSystemHandle](Web-API-FileSystemHandle--ee6f5c7480.md)._

## Instance methods

_Inherits methods from its parent, [FileSystemHandle](Web-API-FileSystemHandle--ee6f5c7480.md)._

Regular methods:

- [FileSystemDirectoryHandle.getDirectoryHandle()](Web-API-FileSystemDirectoryHandle-getDirectoryHandle--37981bb425.md)
  - : Returns a [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) fulfilled with a `FileSystemDirectoryHandle` for a subdirectory with the specified name within the directory handle on which the method is called.
- [FileSystemDirectoryHandle.getFileHandle()](Web-API-FileSystemDirectoryHandle-getFileHandle--0ac507714c.md)
  - : Returns a [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) fulfilled with a [FileSystemFileHandle](Web-API-FileSystemFileHandle--611ab8691f.md) for a file with the specified name, within the directory the method is called.
- [FileSystemDirectoryHandle.removeEntry()](Web-API-FileSystemDirectoryHandle-removeEntry--cda17b0f2b.md)
  - : Attempts to asynchronously remove an entry if the directory handle contains a file or directory called the name specified.
- [FileSystemDirectoryHandle.resolve()](https://developer.mozilla.org/en-US/docs/Web/API/FileSystemDirectoryHandle/resolve)
  - : Returns a [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) fulfilled with an [Array](../web-javascript/Web-JavaScript-Reference-Global_Objects-Array--7d63b9ddc6.md) of directory names from the parent handle to the specified child entry, with the name of the child entry as the last array item.

[Asynchronous iterator](../web-javascript/Web-JavaScript-Reference-Iteration_protocols--02fa3206c8.md) methods:

- [FileSystemDirectoryHandle.entries()](https://developer.mozilla.org/en-US/docs/Web/API/FileSystemDirectoryHandle/entries)
  - : Returns a new _async iterator_ of a given object's own enumerable property `[key, value]` pairs.
- [FileSystemDirectoryHandle.keys()](https://developer.mozilla.org/en-US/docs/Web/API/FileSystemDirectoryHandle/keys)
  - : Returns a new _async iterator_ containing the keys for each item in `FileSystemDirectoryHandle`.
- [FileSystemDirectoryHandle.values()](https://developer.mozilla.org/en-US/docs/Web/API/FileSystemDirectoryHandle/values)
  - : Returns a new _async iterator_ containing the values for each index in the `FileSystemDirectoryHandle` object.
- `FileSystemDirectoryHandle[Symbol.asyncIterator]()`
  - : Returns a new _async iterator_ of a given object's own enumerable property `[key, value]` pairs.

## Examples

### Return directory handle

The following example returns a directory handle with the specified name; if the directory does not already exist it is created.

```js
const dirName = "directoryToGetName";

// assuming we have a directory handle: 'currentDirHandle'
const subDir = await currentDirHandle.getDirectoryHandle(dirName, {
  create: true,
});
```

### Return file path

The following asynchronous function uses `resolve()` to find the path to a chosen file, relative to a specified directory handle.

```js
async function returnPathDirectories(directoryHandle) {
  // Get a file handle by showing a file picker:
  const handle = await self.showOpenFilePicker();
  if (!handle) {
    // User canceled, or otherwise failed to open a file.
    return;
  }

  // Check if handle exists inside our directory handle
  const relativePaths = await directoryHandle.resolve(handle);

  if (relativePaths === null) {
    // Not inside directory handle
  } else {
    // relativePath is an array of names, giving the relative path

    for (const name of relativePaths) {
      // log each entry
      console.log(name);
    }
  }
}
```

### Return handles for all files in a directory

The following example scans recursively through a directory to return [FileSystemFileHandle](Web-API-FileSystemFileHandle--611ab8691f.md) objects for each file in that directory:

```js
async function* getFilesRecursively(entry) {
  if (entry.kind === "file") {
    const file = await entry.getFile();
    if (file !== null) {
      file.relativePath = getRelativePath(entry);
      yield file;
    }
  } else if (entry.kind === "directory") {
    for await (const handle of entry.values()) {
      yield* getFilesRecursively(handle);
    }
  }
}
for await (const fileHandle of getFilesRecursively(directoryHandle)) {
  console.log(fileHandle);
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/FileSystemDirectoryHandle)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/FileSystemDirectoryHandle)

## See also

- [File System API](Web-API-File_System_API--ad68eb0532.md)
- [The File System Access API: simplifying access to local files](https://developer.chrome.com/docs/capabilities/web-apis/file-system-access)
