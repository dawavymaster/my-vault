---
title: MDN — FileSystemFileHandle
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/FileSystemFileHandle
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: afa05dadb6f316901977ce586740e0b165c8e356b9a8c36e374bad028d8ece6b
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 342
---

# MDN — FileSystemFileHandle

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [File](Web-API-File--8e419181af.md) · [FileSystemFileHandle: createSyncAccessHandle() method](Web-API-FileSystemFileHandle-createSyncAccessHandle--580a95dfe8.md) · [FileSystemFileHandle: createWritable() method](Web-API-FileSystemFileHandle-createWritable--a023c89c02.md) · [FileSystemHandle](Web-API-FileSystemHandle--ee6f5c7480.md) · [FileSystemHandle: queryPermission() method](Web-API-FileSystemHandle-queryPermission--fee05c06b3.md) · [FileSystemSyncAccessHandle](Web-API-FileSystemSyncAccessHandle--3abf7f3c97.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/FileSystemFileHandle) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/filesystemfilehandle/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/filesystemfilehandle/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.FileSystemFileHandle`

## Reference text

*[secure context required]**[worker availability: see upstream page]*

The **`FileSystemFileHandle`** interface of the [File System API](https://developer.mozilla.org/en-US/docs/Web/API/File%20System%20API) represents a handle to a file system entry. The interface is accessed through the [window.showOpenFilePicker()](Web-API-Window-showOpenFilePicker--aee5f28d69.md) method.

Note that read and write operations depend on file-access permissions that do not persist after a page refresh if no other tabs for that origin remain open. The [queryPermission](Web-API-FileSystemHandle-queryPermission--fee05c06b3.md) method of the [FileSystemHandle](Web-API-FileSystemHandle--ee6f5c7480.md) interface can be used to verify permission state before accessing a file.

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/FileSystemFileHandle)

## Instance properties

_Inherits properties from its parent, [FileSystemHandle](Web-API-FileSystemHandle--ee6f5c7480.md)._

## Instance methods

_Inherits methods from its parent, [FileSystemHandle](Web-API-FileSystemHandle--ee6f5c7480.md)._

- [getFile()](https://developer.mozilla.org/en-US/docs/Web/API/FileSystemFileHandle/getFile)
  - : Returns a [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) which resolves to a [File](Web-API-File--8e419181af.md) object
    representing the state on disk of the entry represented by the handle.
- [createSyncAccessHandle()](Web-API-FileSystemFileHandle-createSyncAccessHandle--580a95dfe8.md)
  - : Returns a [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) which resolves to a [FileSystemSyncAccessHandle](Web-API-FileSystemSyncAccessHandle--3abf7f3c97.md) object
    that can be used to synchronously read from and write to a file. The synchronous nature of this method brings performance advantages,
    but it is only usable inside dedicated [Web Workers](Web-API-Web_Workers_API--375311b38e.md).
- [createWritable()](Web-API-FileSystemFileHandle-createWritable--a023c89c02.md)
  - : Returns a [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) which resolves to a newly created [FileSystemWritableFileStream](Web-API-FileSystemWritableFileStream--ef40082da2.md)
    object that can be used to write to a file.

## Examples

### Reading a File

The following asynchronous function presents a file picker and once a file is chosen, uses the `getFile()` method to retrieve the contents.

```js
async function getTheFile() {
  const pickerOpts = {
    types: [
      {
        description: "Images",
        accept: {
          "image/*": [".png", ".gif", ".jpeg", ".jpg"],
        },
      },
    ],
    excludeAcceptAllOption: true,
    multiple: false,
  };

  // open file picker
  const [fileHandle] = await window.showOpenFilePicker(pickerOpts);
  // get file contents
  const fileData = await fileHandle.getFile();
  return fileData;
}
```

### Writing a File

The following asynchronous function writes the given contents to the file handle, and thus to disk.

```js
async function writeFile(fileHandle, contents) {
  // Create a FileSystemWritableFileStream to write to.
  const writable = await fileHandle.createWritable();

  // Write the contents of the file to the stream.
  await writable.write(contents);

  // Close the file and write the contents to disk.
  await writable.close();
}
```

### Synchronously reading and writing a file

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

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/FileSystemFileHandle)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/FileSystemFileHandle)

## See also

- [File System API](Web-API-File_System_API--ad68eb0532.md)
- [The File System Access API: simplifying access to local files](https://developer.chrome.com/docs/capabilities/web-apis/file-system-access)
