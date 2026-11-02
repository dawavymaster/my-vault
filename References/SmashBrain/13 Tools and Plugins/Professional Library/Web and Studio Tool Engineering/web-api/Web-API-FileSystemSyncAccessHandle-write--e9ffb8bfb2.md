---
title: 'MDN — FileSystemSyncAccessHandle: write() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/FileSystemSyncAccessHandle/write
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: f6470508839efa3a6f892f49633c1377678e4ff14dfe21b4e7945255307c0bd2
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 384
---

# MDN — FileSystemSyncAccessHandle: write() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [FileSystemSyncAccessHandle](Web-API-FileSystemSyncAccessHandle--3abf7f3c97.md) · [FileSystemSyncAccessHandle: close() method](Web-API-FileSystemSyncAccessHandle-close--05cde03a42.md) · [FileSystemSyncAccessHandle: flush() method](Web-API-FileSystemSyncAccessHandle-flush--48602e0ce8.md) · [FileSystemSyncAccessHandle: getSize() method](Web-API-FileSystemSyncAccessHandle-getSize--33789df27f.md) · [FileSystemSyncAccessHandle: truncate() method](Web-API-FileSystemSyncAccessHandle-truncate--f4944bf08b.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/FileSystemSyncAccessHandle/write) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/filesystemsyncaccesshandle/write/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/filesystemsyncaccesshandle/write/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.FileSystemSyncAccessHandle.write`

## Reference text

*[secure context required]**[worker availability: see upstream page]*

The **`write()`** method of the
[FileSystemSyncAccessHandle](Web-API-FileSystemSyncAccessHandle--3abf7f3c97.md) interface writes the content of a specified buffer to the file associated with the handle, optionally at a given offset.

Files within the [origin private file system](Web-API-File_System_API-Origin_private_file_system--9a145aba11.md) are not visible to end-users, therefore are not subject to the same security checks as methods running on files within the user-visible file system. As a result, writes performed using `FileSystemSyncAccessHandle.write()` are much more performant. This makes them suitable for significant, large-scale file updates such as [SQLite](https://sqlite.org/wasm) database modifications.

## Syntax

```js-nolint
write(buffer, options)
```

### Parameters

- `buffer`
  - : An [ArrayBuffer](../web-javascript/Web-JavaScript-Reference-Global_Objects-ArrayBuffer--ec22024866.md) or `ArrayBufferView` (such as a [DataView](../web-javascript/Web-JavaScript-Reference-Global_Objects-DataView--bbd870b5aa.md)) representing the buffer to be written to the file.
- `options` *[optional]*
  - : An options object containing the following properties:
    - `at`
      - : A number representing the offset in bytes from the start of the file that the buffer should be written at.

> [!NOTE]
> You cannot directly manipulate the contents of an `ArrayBuffer`. Instead, you create a typed array object like an [Int8Array](../web-javascript/Web-JavaScript-Reference-Global_Objects-Int8Array--874ad0c71b.md) or a [DataView](../web-javascript/Web-JavaScript-Reference-Global_Objects-DataView--bbd870b5aa.md) object, which represents the buffer in a specific format, and use that to read and write the contents of the buffer.

### Return value

A number representing the number of bytes written to the file.

### Exceptions

- `InvalidStateError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if the associated access handle is already closed, or if the modification of the file's binary data completely fails.
- [QuotaExceededError](https://developer.mozilla.org/en-US/docs/Web/API/QuotaExceededError)
  - : Thrown if the increased data capacity exceeds the browser's [storage quota](Web-API-Storage_API-Storage_quotas_and_eviction_criteria--63c478bdb4.md).
- [TypeError](../web-javascript/Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md)
  - : Thrown if the underlying file system does not support writing the file from the specified file offset.

## Examples

The following asynchronous event handler function is contained inside a Web Worker. On receiving a message from the main thread it:

- Creates a synchronous file access handle.
- Gets the size of the file and creates an [ArrayBuffer](../web-javascript/Web-JavaScript-Reference-Global_Objects-ArrayBuffer--ec22024866.md) to contain it.
- Reads the file contents into the buffer.
- Encodes the message and writes it to the end of the file.
- Persists the changes to disk and closes the access handle.

```js
onmessage = async (e) => {
  // Retrieve message sent to work from main script
  const message = e.data;

  // Get handle to draft file
  const root = await navigator.storage.getDirectory();
  const draftHandle = await root.getFileHandle("draft.txt", { create: true });
  // Get sync access handle
  const accessHandle = await draftHandle.createSyncAccessHandle();

  // Get size of the file.
  const fileSize = accessHandle.getSize();
  // Read file content to a buffer.
  const buffer = new DataView(new ArrayBuffer(fileSize));
  const readBuffer = accessHandle.read(buffer, { at: 0 });

  // Write the message to the end of the file.
  const encoder = new TextEncoder();
  const encodedMessage = encoder.encode(message);
  const writeBuffer = accessHandle.write(encodedMessage, { at: readBuffer });

  // Persist changes to disk.
  accessHandle.flush();

  // Always close FileSystemSyncAccessHandle if done.
  accessHandle.close();
};
```

> [!NOTE]
> In earlier versions of the spec, [close()](Web-API-FileSystemSyncAccessHandle-close--05cde03a42.md), [flush()](Web-API-FileSystemSyncAccessHandle-flush--48602e0ce8.md), [getSize()](Web-API-FileSystemSyncAccessHandle-getSize--33789df27f.md), and [truncate()](Web-API-FileSystemSyncAccessHandle-truncate--f4944bf08b.md) were wrongly specified as asynchronous methods, and older versions of some browsers implement them in this way. However, all current browsers that support these methods implement them as synchronous methods.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/FileSystemSyncAccessHandle/write)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/FileSystemSyncAccessHandle/write)

## See also

- [File System API](Web-API-File_System_API--ad68eb0532.md)
- [The File System Access API: simplifying access to local files](https://developer.chrome.com/docs/capabilities/web-apis/file-system-access)
