---
title: MDN — Origin private file system
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/File_System_API/Origin_private_file_system
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 597aefbb9b033384d430411b5aeae16ed65ec21f9962353c86eca58a14eaf862
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 965
---

# MDN — Origin private file system

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Blob](Web-API-Blob--ebae84163e.md) · [File](Web-API-File--8e419181af.md) · [FileSystemDirectoryHandle](Web-API-FileSystemDirectoryHandle--8944f9ac6b.md) · [FileSystemDirectoryHandle: getDirectoryHandle() method](Web-API-FileSystemDirectoryHandle-getDirectoryHandle--37981bb425.md) · [FileSystemDirectoryHandle: getFileHandle() method](Web-API-FileSystemDirectoryHandle-getFileHandle--0ac507714c.md) · [FileSystemDirectoryHandle: removeEntry() method](Web-API-FileSystemDirectoryHandle-removeEntry--cda17b0f2b.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/File_System_API/Origin_private_file_system) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/file_system_api/origin_private_file_system/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/file_system_api/origin_private_file_system/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `guide`
- browser-compat: `api.StorageManager.getDirectory`

## Reference text

*[secure context required]*[MDN DefaultAPISidebar — File System API](https://developer.mozilla.org/en-US/docs/Web/API/File_System_API/Origin_private_file_system)*[worker availability: see upstream page]*

The **origin private file system** (OPFS) is a storage endpoint provided as part of the [File System API](Web-API-File_System_API--ad68eb0532.md), which is private to the origin of the page and not visible to the user like the regular file system. It provides access to a special kind of file that is highly optimized for performance and offers in-place write access to its content.

## Working with files using the File System Access API

The [File System Access API](https://wicg.github.io/file-system-access/), which extends the [File System API](Web-API-File_System_API--ad68eb0532.md), provides access to files using picker methods. For example:

1. [Window.showOpenFilePicker()](Web-API-Window-showOpenFilePicker--aee5f28d69.md) allows the user to choose a file to access, which results in a [FileSystemFileHandle](Web-API-FileSystemFileHandle--611ab8691f.md) object being returned.
2. [FileSystemFileHandle.getFile()](https://developer.mozilla.org/en-US/docs/Web/API/FileSystemFileHandle/getFile) is called to get access to the file's contents, the content is modified using [FileSystemFileHandle.createWritable()](Web-API-FileSystemFileHandle-createWritable--a023c89c02.md) / [FileSystemWritableFileStream.write()](Web-API-FileSystemWritableFileStream-write--4521f6a0d3.md).
3. [FileSystemHandle.requestPermission({mode: 'readwrite'})](Web-API-FileSystemHandle-requestPermission--ee5410b55e.md) is used to request the user's permission to save the changes.
4. If the user accepts the permission request, the changes are saved back to the original file.

This works, but it has some restrictions. These changes are being made to the user-visible file system, so there are a lot of security checks in place (for example, [safe browsing](https://developers.google.com/safe-browsing) in Chrome) to guard against malicious content being written to that file system. These writes are not in-place, and instead use a temporary file. The original is not modified unless it passes all the security checks.

As a result, these operations are fairly slow. It is not so noticeable when you are making small text updates, but the performance suffers when making more significant, large-scale file updates such as [SQLite](https://sqlite.org/wasm) database modifications.

## How does the OPFS solve such problems?

The OPFS offers low-level, byte-by-byte file access, which is private to the origin of the page and not visible to the user. As a result, it doesn't require the same series of security checks and permission grants and is therefore faster than File System Access API calls. It also has a set of synchronous calls available (other File System API calls are asynchronous) that can be run inside web workers only so as not to block the main thread.

To summarize how the OPFS differs from the user-visible file system:

- The OPFS is subject to [browser storage quota restrictions](Web-API-Storage_API-Storage_quotas_and_eviction_criteria--63c478bdb4.md), just like any other origin-partitioned storage mechanism (for example [IndexedDB API](https://developer.mozilla.org/en-US/docs/Web/API/IndexedDB%20API)). You can access the amount of storage space the OPFS is using via [navigator.storage.estimate()](Web-API-StorageManager-estimate--7f412b959f.md).
- Clearing storage data for the site deletes the OPFS.
- Permission prompts and security checks are not required to access files in the OPFS.
- Browsers persist the contents of the OPFS to disk somewhere, but you cannot expect to find the created files matched one-to-one. The OPFS is not intended to be visible to the user.

## How do you access the OPFS?

To access the OPFS in the first place, you call the [navigator.storage.getDirectory()](Web-API-StorageManager-getDirectory--4f117b2515.md) method. This returns a reference to a [FileSystemDirectoryHandle](Web-API-FileSystemDirectoryHandle--8944f9ac6b.md) object that represents the root of the OPFS.

## Manipulating the OPFS from the main thread

When accessing the OPFS from the main thread, you will use asynchronous, [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md)-based APIs. You can access file ([FileSystemFileHandle](Web-API-FileSystemFileHandle--611ab8691f.md)) and directory ([FileSystemDirectoryHandle](Web-API-FileSystemDirectoryHandle--8944f9ac6b.md)) handles by calling [FileSystemDirectoryHandle.getFileHandle()](Web-API-FileSystemDirectoryHandle-getFileHandle--0ac507714c.md) and [FileSystemDirectoryHandle.getDirectoryHandle()](Web-API-FileSystemDirectoryHandle-getDirectoryHandle--37981bb425.md) respectively on the [FileSystemDirectoryHandle](Web-API-FileSystemDirectoryHandle--8944f9ac6b.md) object representing the OPFS root (and child directories, as they are created).

> [!NOTE]
> Passing `{ create: true }` into the above methods causes the file or folder to be created if it doesn't exist.

```js
// Create a hierarchy of files and folders
const fileHandle = await opfsRoot.getFileHandle("my first file", {
  create: true,
});
const directoryHandle = await opfsRoot.getDirectoryHandle("my first folder", {
  create: true,
});
const nestedFileHandle = await directoryHandle.getFileHandle(
  "my first nested file",
  { create: true },
);
const nestedDirectoryHandle = await directoryHandle.getDirectoryHandle(
  "my first nested folder",
  { create: true },
);

// Access existing files and folders via their names
const existingFileHandle = await opfsRoot.getFileHandle("my first file");
const existingDirectoryHandle =
  await opfsRoot.getDirectoryHandle("my first folder");
```

### Reading a file

1. Make a [FileSystemDirectoryHandle.getFileHandle()](Web-API-FileSystemDirectoryHandle-getFileHandle--0ac507714c.md) call to return a [FileSystemFileHandle](Web-API-FileSystemFileHandle--611ab8691f.md) object.
2. Call the [FileSystemFileHandle.getFile()](https://developer.mozilla.org/en-US/docs/Web/API/FileSystemFileHandle/getFile) object to return a [File](Web-API-File--8e419181af.md) object. This is a specialized type of [Blob](Web-API-Blob--ebae84163e.md), and as such can be manipulated just like any other `Blob`. For example, you could access the text content directly via [Blob.text()](https://developer.mozilla.org/en-US/docs/Web/API/Blob/text).

### Writing a file

1. Make a [FileSystemDirectoryHandle.getFileHandle()](Web-API-FileSystemDirectoryHandle-getFileHandle--0ac507714c.md) call to return a [FileSystemFileHandle](Web-API-FileSystemFileHandle--611ab8691f.md) object.
2. Call [FileSystemFileHandle.createWritable()](Web-API-FileSystemFileHandle-createWritable--a023c89c02.md) to return a [FileSystemWritableFileStream](Web-API-FileSystemWritableFileStream--ef40082da2.md) object, which is a specialized type of [WritableStream](Web-API-WritableStream--fdacad6a88.md).
3. Write contents to it using a [FileSystemWritableFileStream.write()](Web-API-FileSystemWritableFileStream-write--4521f6a0d3.md) call.
4. Close the stream using [WritableStream.close()](Web-API-WritableStream-close--c02b5e7074.md).

### Deleting a file or folder

You can call [FileSystemDirectoryHandle.removeEntry()](Web-API-FileSystemDirectoryHandle-removeEntry--cda17b0f2b.md) on the parent directory, passing it the name of the item you want to remove:

```js
directoryHandle.removeEntry("my first nested file");
```

You can also call [FileSystemHandle.remove()](https://developer.mozilla.org/en-US/docs/Web/API/FileSystemHandle/remove) on the [FileSystemFileHandle](Web-API-FileSystemFileHandle--611ab8691f.md) or [FileSystemDirectoryHandle](Web-API-FileSystemDirectoryHandle--8944f9ac6b.md) representing the item you want to remove. To delete a folder including all subfolders, pass the `{ recursive: true }` option.

```js
await fileHandle.remove();
await directoryHandle.remove({ recursive: true });
```

The following provides a quick way to clear the entire OPFS:

```js
await (await navigator.storage.getDirectory()).remove({ recursive: true });
```

### Listing the contents of a folder

[FileSystemDirectoryHandle](Web-API-FileSystemDirectoryHandle--8944f9ac6b.md) is an [asynchronous iterator](../web-javascript/Web-JavaScript-Reference-Iteration_protocols--02fa3206c8.md). As such, you can iterate over it with a [`for await...of`](../web-javascript/Web-JavaScript-Reference-Statements-for-await-of--5254bf718f.md) loop and standard methods such as [`entries()`](https://developer.mozilla.org/en-US/docs/Web/API/FileSystemDirectoryHandle/entries), [`values()`](https://developer.mozilla.org/en-US/docs/Web/API/FileSystemDirectoryHandle/entries), and [`keys()`](https://developer.mozilla.org/en-US/docs/Web/API/FileSystemDirectoryHandle/entries).

For example:

```js
for await (let [name, handle] of directoryHandle) {
}
for await (let [name, handle] of directoryHandle.entries()) {
}
for await (let handle of directoryHandle.values()) {
}
for await (let name of directoryHandle.keys()) {
}
```

## Manipulating the OPFS from a web worker

Web Workers don't block the main thread, which means you can use the synchronous file access APIs in this context. Synchronous APIs are faster as they avoid having to deal with promises.

You can synchronously access a file by calling [FileSystemFileHandle.createSyncAccessHandle()](Web-API-FileSystemFileHandle-createSyncAccessHandle--580a95dfe8.md) on a regular [FileSystemFileHandle](Web-API-FileSystemFileHandle--611ab8691f.md):

> [!NOTE]
> Despite having "Sync" in its name, the `createSyncAccessHandle()` method itself is asynchronous.

```js
const opfsRoot = await navigator.storage.getDirectory();
const fileHandle = await opfsRoot.getFileHandle("my-high-speed-file.txt", {
  create: true,
});
const syncAccessHandle = await fileHandle.createSyncAccessHandle();
```

There are a number of _synchronous_ methods available on the returned [FileSystemSyncAccessHandle](Web-API-FileSystemSyncAccessHandle--3abf7f3c97.md):

- [getSize()](Web-API-FileSystemSyncAccessHandle-getSize--33789df27f.md): Returns the size of the file in bytes.
- [write()](Web-API-FileSystemSyncAccessHandle-write--e9ffb8bfb2.md): Writes the content of a buffer into the file, optionally at a given offset, and returns the number of written bytes. Checking the returned number of written bytes allows callers to detect and handle errors and partial writes.
- [read()](Web-API-FileSystemSyncAccessHandle-read--3194bdc656.md): Reads the contents of the file into a buffer, optionally at a given offset.
- [truncate()](Web-API-FileSystemSyncAccessHandle-truncate--f4944bf08b.md): Resizes the file to the given size.
- [flush()](Web-API-FileSystemSyncAccessHandle-flush--48602e0ce8.md): Ensures that the file contents contain all the modifications done through `write()`.
- [close()](Web-API-FileSystemSyncAccessHandle-close--05cde03a42.md): Closes the access handle.

Here is an example that uses all the methods mentioned above:

```js
const opfsRoot = await navigator.storage.getDirectory();
const fileHandle = await opfsRoot.getFileHandle("fast", { create: true });
const accessHandle = await fileHandle.createSyncAccessHandle();

const textEncoder = new TextEncoder();
const textDecoder = new TextDecoder();

// Initialize this variable for the size of the file.
let size;
// The current size of the file, initially `0`.
size = accessHandle.getSize();
// Encode content to write to the file.
const content = textEncoder.encode("Some text");
// Write the content at the beginning of the file.
accessHandle.write(content, { at: size });
// Flush the changes.
accessHandle.flush();
// The current size of the file, now `9` (the length of "Some text").
size = accessHandle.getSize();

// Encode more content to write to the file.
const moreContent = textEncoder.encode("More content");
// Write the content at the end of the file.
accessHandle.write(moreContent, { at: size });
// Flush the changes.
accessHandle.flush();
// The current size of the file, now `21` (the length of
// "Some textMore content").
size = accessHandle.getSize();

// Prepare a data view of the length of the file.
const dataView = new DataView(new ArrayBuffer(size));

// Read the entire file into the data view.
accessHandle.read(dataView, { at: 0 });
// Logs `"Some textMore content"`.
console.log(textDecoder.decode(dataView));

// Read starting at offset 9 into the data view.
accessHandle.read(dataView, { at: 9 });
// Logs `"More content"`.
console.log(textDecoder.decode(dataView));

// Truncate the file after 4 bytes.
accessHandle.truncate(4);
```

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/File_System_API/Origin_private_file_system)

## See also

- [The origin private file system](https://web.dev/articles/origin-private-file-system) on web.dev
