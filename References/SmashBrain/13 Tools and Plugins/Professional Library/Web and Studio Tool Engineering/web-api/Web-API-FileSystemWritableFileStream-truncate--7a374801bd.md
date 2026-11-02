---
title: 'MDN — FileSystemWritableFileStream: truncate() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/FileSystemWritableFileStream/truncate
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 42c3df33380570c3a4b7798d5be535e1f2234e259a1422fad1739d74277527d8
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 302
---

# MDN — FileSystemWritableFileStream: truncate() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [FileSystemFileHandle](Web-API-FileSystemFileHandle--611ab8691f.md) · [FileSystemFileHandle: createWritable() method](Web-API-FileSystemFileHandle-createWritable--a023c89c02.md) · [FileSystemWritableFileStream](Web-API-FileSystemWritableFileStream--ef40082da2.md) · [File System API](Web-API-File_System_API--ad68eb0532.md) · [Storage quotas and eviction criteria](Web-API-Storage_API-Storage_quotas_and_eviction_criteria--63c478bdb4.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/FileSystemWritableFileStream/truncate) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/filesystemwritablefilestream/truncate/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/filesystemwritablefilestream/truncate/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.FileSystemWritableFileStream.truncate`

## Reference text

*[secure context required]**[worker availability: see upstream page]*

The **`truncate()`** method of the [FileSystemWritableFileStream](Web-API-FileSystemWritableFileStream--ef40082da2.md) interface resizes the file associated with the stream to the specified size in bytes.

If the size specified is larger than the current file size the file is padded with `0x00` bytes.

The file cursor is also updated when `truncate()` is called.
If the offset is smaller than the size, it remains unchanged.
If the offset is larger than size, the offset is set to that size.
This ensures that subsequent writes do not error.

No changes are written to the actual file on disk until the stream has been closed.
Changes are typically written to a temporary file instead.

## Syntax

```js-nolint
truncate(size)
```

### Parameters

- `size`
  - : A number specifying the number of bytes to resize the stream to.

### Return value

A [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that returns `undefined`.

### Exceptions

- `NotAllowedError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if [PermissionStatus.state](https://developer.mozilla.org/en-US/docs/Web/API/PermissionStatus/state) is not `granted`.
- [QuotaExceededError](https://developer.mozilla.org/en-US/docs/Web/API/QuotaExceededError)
  - : Thrown if the new size of the file is larger than the original size of the file, and exceeds the browser's [storage quota](Web-API-Storage_API-Storage_quotas_and_eviction_criteria--63c478bdb4.md).
- [TypeError](../web-javascript/Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md)
  - : Thrown if `size` is not a number or not defined.

## Examples

The following asynchronous function opens the 'Save File' picker, which returns a [FileSystemFileHandle](Web-API-FileSystemFileHandle--611ab8691f.md) once a file is selected. From this, a writable stream is created using the [FileSystemFileHandle.createWritable()](Web-API-FileSystemFileHandle-createWritable--a023c89c02.md) method.

Next, we write to the stream:

1. A text string is written to the stream.
2. The `truncate()` method is used to resize the file to 8 bytes.
3. A second text string is written to the start of the stream, overwriting the first write.

The stream is then closed.

```js
async function saveFile() {
  try {
    // create a new handle
    const newHandle = await window.showSaveFilePicker();

    // create a FileSystemWritableFileStream to write to
    const writableStream = await newHandle.createWritable();

    // write our file
    await writableStream.write("This is my first file content");
    await writableStream.truncate(8);
    await writableStream.write("my second file content");

    // close the file and write the contents to disk.
    await writableStream.close();
  } catch (err) {
    console.error(err.name, err.message);
  }
}
```

If you run the above function and then open the resulting file created on disk, you should see the text "This is my second file content".

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/FileSystemWritableFileStream/truncate)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/FileSystemWritableFileStream/truncate)

## See also

- [File System API](Web-API-File_System_API--ad68eb0532.md)
- [The File System Access API: simplifying access to local files](https://developer.chrome.com/docs/capabilities/web-apis/file-system-access)
