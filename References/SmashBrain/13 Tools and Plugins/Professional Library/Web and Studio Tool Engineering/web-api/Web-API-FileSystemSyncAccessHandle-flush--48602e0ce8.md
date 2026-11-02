---
title: 'MDN — FileSystemSyncAccessHandle: flush() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/FileSystemSyncAccessHandle/flush
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 8d36d0b7c868e0dd5e2c364ef7e3e35bc3076b7301d302405c1088f7a2195364
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 216
---

# MDN — FileSystemSyncAccessHandle: flush() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [FileSystemSyncAccessHandle](Web-API-FileSystemSyncAccessHandle--3abf7f3c97.md) · [FileSystemSyncAccessHandle: close() method](Web-API-FileSystemSyncAccessHandle-close--05cde03a42.md) · [FileSystemSyncAccessHandle: getSize() method](Web-API-FileSystemSyncAccessHandle-getSize--33789df27f.md) · [FileSystemSyncAccessHandle: truncate() method](Web-API-FileSystemSyncAccessHandle-truncate--f4944bf08b.md) · [FileSystemSyncAccessHandle: write() method](Web-API-FileSystemSyncAccessHandle-write--e9ffb8bfb2.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/FileSystemSyncAccessHandle/flush) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/filesystemsyncaccesshandle/flush/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/filesystemsyncaccesshandle/flush/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.FileSystemSyncAccessHandle.flush`

## Reference text

*[secure context required]**[worker availability: see upstream page]*

The **`flush()`** method of the
[FileSystemSyncAccessHandle](Web-API-FileSystemSyncAccessHandle--3abf7f3c97.md) interface persists any changes made to the file associated with the handle via the [write()](Web-API-FileSystemSyncAccessHandle-write--e9ffb8bfb2.md) method to disk.

Bear in mind that you only need to call this method if you need the changes committed to disk at a specific time, otherwise you can leave the underlying operating system to handle this when it sees fit, which should be OK in most cases.

> [!NOTE]
> In earlier versions of the spec, [close()](Web-API-FileSystemSyncAccessHandle-close--05cde03a42.md), `flush()`, [getSize()](Web-API-FileSystemSyncAccessHandle-getSize--33789df27f.md), and [truncate()](Web-API-FileSystemSyncAccessHandle-truncate--f4944bf08b.md) were wrongly specified as asynchronous methods, and older versions of some browsers implement them in this way. However, all current browsers that support these methods implement them as synchronous methods.

## Syntax

```js-nolint
flush()
```

### Parameters

None.

### Return value

None ([undefined](../web-javascript/Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md)).

### Exceptions

- `InvalidStateError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if the associated access handle is already closed.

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

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/FileSystemSyncAccessHandle/flush)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/FileSystemSyncAccessHandle/flush)

## See also

- [File System API](Web-API-File_System_API--ad68eb0532.md)
- [The File System Access API: simplifying access to local files](https://developer.chrome.com/docs/capabilities/web-apis/file-system-access)
