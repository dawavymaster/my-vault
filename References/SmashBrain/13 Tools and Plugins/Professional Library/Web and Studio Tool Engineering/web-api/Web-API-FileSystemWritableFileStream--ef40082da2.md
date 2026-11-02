---
title: MDN — FileSystemWritableFileStream
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/FileSystemWritableFileStream
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 8bdfd65f5dd3ba35aee4c1addf78579115e909888fd5d3ad3607926fffca59dc
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 164
---

# MDN — FileSystemWritableFileStream

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [FileSystemFileHandle](Web-API-FileSystemFileHandle--611ab8691f.md) · [FileSystemFileHandle: createWritable() method](Web-API-FileSystemFileHandle-createWritable--a023c89c02.md) · [FileSystemWritableFileStream: seek() method](Web-API-FileSystemWritableFileStream-seek--c3e5c2e76b.md) · [FileSystemWritableFileStream: truncate() method](Web-API-FileSystemWritableFileStream-truncate--7a374801bd.md) · [FileSystemWritableFileStream: write() method](Web-API-FileSystemWritableFileStream-write--4521f6a0d3.md) · [File System API](Web-API-File_System_API--ad68eb0532.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/FileSystemWritableFileStream) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/filesystemwritablefilestream/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/filesystemwritablefilestream/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.FileSystemWritableFileStream`

## Reference text

*[secure context required]**[worker availability: see upstream page]*

The **`FileSystemWritableFileStream`** interface of the [File System API](https://developer.mozilla.org/en-US/docs/Web/API/File%20System%20API) is a [WritableStream](Web-API-WritableStream--fdacad6a88.md) object with additional convenience methods, which operates on a single file on disk. The interface is accessed through the [FileSystemFileHandle.createWritable()](Web-API-FileSystemFileHandle-createWritable--a023c89c02.md) method.

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/FileSystemWritableFileStream)

## Instance properties

_Inherits properties from its parent, [WritableStream](Web-API-WritableStream--fdacad6a88.md)._

## Instance methods

_Inherits methods from its parent, [WritableStream](Web-API-WritableStream--fdacad6a88.md)._

- [FileSystemWritableFileStream.write()](Web-API-FileSystemWritableFileStream-write--4521f6a0d3.md)
  - : Writes content into the file the method is called on, at the current file cursor offset.
- [FileSystemWritableFileStream.seek()](Web-API-FileSystemWritableFileStream-seek--c3e5c2e76b.md)
  - : Updates the current file cursor offset to the position (in bytes) specified.
- [FileSystemWritableFileStream.truncate()](Web-API-FileSystemWritableFileStream-truncate--7a374801bd.md)
  - : Resizes the file associated with the stream to be the specified size in bytes.

## Examples

The following asynchronous function opens the 'Save File' picker, which returns a [FileSystemFileHandle](Web-API-FileSystemFileHandle--611ab8691f.md) once a file is selected. From this, a writable stream is created using the [FileSystemFileHandle.createWritable()](Web-API-FileSystemFileHandle-createWritable--a023c89c02.md) method.

A text string is then written to the stream, which is subsequently closed.

```js
async function saveFile() {
  // create a new handle
  const newHandle = await window.showSaveFilePicker();

  // create a FileSystemWritableFileStream to write to
  const writableStream = await newHandle.createWritable();

  // write our file
  await writableStream.write("This is my file content");

  // close the file and write the contents to disk.
  await writableStream.close();
}
```

The following examples show different options that can be passed into the `write()` method.

```js
// just pass in the data (no options)
writableStream.write(data);

// writes the data to the stream from the determined position
writableStream.write({ type: "write", position, data });

// updates the current file cursor offset to the position specified
writableStream.write({ type: "seek", position });

// resizes the file to be size bytes long
writableStream.write({ type: "truncate", size });
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/FileSystemWritableFileStream)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/FileSystemWritableFileStream)

## See also

- [File System API](Web-API-File_System_API--ad68eb0532.md)
- [The File System Access API: simplifying access to local files](https://developer.chrome.com/docs/capabilities/web-apis/file-system-access)
