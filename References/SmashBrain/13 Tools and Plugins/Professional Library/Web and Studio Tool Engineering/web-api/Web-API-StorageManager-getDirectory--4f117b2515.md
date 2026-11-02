---
title: 'MDN — StorageManager: getDirectory() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/StorageManager/getDirectory
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: cb494415783f7f9052fe193a87f1cc0f1620b26597a48c43f3e7f079a134891d
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 229
---

# MDN — StorageManager: getDirectory() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [FileSystemDirectoryHandle](Web-API-FileSystemDirectoryHandle--8944f9ac6b.md) · [FileSystemDirectoryHandle: getFileHandle() method](Web-API-FileSystemDirectoryHandle-getFileHandle--0ac507714c.md) · [FileSystemFileHandle: createSyncAccessHandle() method](Web-API-FileSystemFileHandle-createSyncAccessHandle--580a95dfe8.md) · [FileSystemSyncAccessHandle: close() method](Web-API-FileSystemSyncAccessHandle-close--05cde03a42.md) · [FileSystemSyncAccessHandle: flush() method](Web-API-FileSystemSyncAccessHandle-flush--48602e0ce8.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/StorageManager/getDirectory) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/storagemanager/getdirectory/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/storagemanager/getdirectory/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.StorageManager.getDirectory`

## Reference text

*[secure context required]* *[worker availability: see upstream page]*

The **`getDirectory()`** method of the [StorageManager](https://developer.mozilla.org/en-US/docs/Web/API/StorageManager) interface is used to obtain a reference to a [FileSystemDirectoryHandle](Web-API-FileSystemDirectoryHandle--8944f9ac6b.md) object allowing access to a directory and its contents, stored in the [origin private file system](Web-API-File_System_API-Origin_private_file_system--9a145aba11.md) (OPFS).

## Syntax

```js-nolint
getDirectory()
```

### Parameters

None.

### Return value

A [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that fulfills with a [FileSystemDirectoryHandle](Web-API-FileSystemDirectoryHandle--8944f9ac6b.md) object.

### Exceptions

- `SecurityError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if the browser is not able to map the requested directory to the local OPFS, for example due to storage or memory constraints. Also thrown in some browsers if `getDirectory()` is called in private browsing mode.
- `UnknownError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown in some browsers if `getDirectory()` is called in private browsing mode.

## Examples

The following asynchronous event handler function is contained inside a Web Worker. On receiving a message from the main thread it:

1. Gets a [FileSystemDirectoryHandle](Web-API-FileSystemDirectoryHandle--8944f9ac6b.md) representing the root of the OPFS using `getDirectory()`, storing it in the `root` variable.
2. Gets a file handle using [FileSystemDirectoryHandle.getFileHandle()](Web-API-FileSystemDirectoryHandle-getFileHandle--0ac507714c.md).
3. Creates a synchronous file access handle using [FileSystemFileHandle.createSyncAccessHandle()](Web-API-FileSystemFileHandle-createSyncAccessHandle--580a95dfe8.md).
4. Gets the size of the file and creates an [ArrayBuffer](../web-javascript/Web-JavaScript-Reference-Global_Objects-ArrayBuffer--ec22024866.md) to contain it.
5. Reads and writes to the file.
6. Persists the changes to disk and closes the synchronous access handle.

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

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/StorageManager/getDirectory)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/StorageManager/getDirectory)

## See also

- [StorageManager](https://developer.mozilla.org/en-US/docs/Web/API/StorageManager)
- [Navigator.storage](https://developer.mozilla.org/en-US/docs/Web/API/Navigator/storage)
- [WorkerNavigator.storage](https://developer.mozilla.org/en-US/docs/Web/API/WorkerNavigator/storage)
- [FileSystemDirectoryHandle](Web-API-FileSystemDirectoryHandle--8944f9ac6b.md)
