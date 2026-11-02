---
title: MDN — File System API
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/File_System_API
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: ffbb16d6479b78a27529ce57247417e80526ce5b516e9154237931fe7c8270c1
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 1345
---

# MDN — File System API

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Blob](Web-API-Blob--ebae84163e.md) · [DataTransferItem: getAsFileSystemHandle() method](Web-API-DataTransferItem-getAsFileSystemHandle--225a374b57.md) · [FileSystemChangeRecord](Web-API-FileSystemChangeRecord--8083896d01.md) · [FileSystemDirectoryHandle](Web-API-FileSystemDirectoryHandle--8944f9ac6b.md) · [FileSystemFileHandle](Web-API-FileSystemFileHandle--611ab8691f.md) · [FileSystemFileHandle: createWritable() method](Web-API-FileSystemFileHandle-createWritable--a023c89c02.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/File_System_API) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/file_system_api/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/file_system_api/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-overview`
- browser-compat: `['api.FileSystemHandle', 'api.FileSystemFileHandle', 'api.FileSystemDirectoryHandle', 'api.FileSystemWritableFileStream', 'api.FileSystemSyncAccessHandle']`
- spec-urls: `['https://fs.spec.whatwg.org/', 'https://wicg.github.io/file-system-access/']`

## Reference text

*[secure context required]*[MDN DefaultAPISidebar — File System API](https://developer.mozilla.org/en-US/docs/Web/API/File_System_API)*[worker availability: see upstream page]*

The **File System API** — with extensions provided via the [**File System Access API**](https://wicg.github.io/file-system-access/) to access files on the device file system — allows read, write and file management capabilities.

See [Relationship to other file-related APIs](Web-API-File_API--615531f1f5.md) for a comparison between this API, the [File and Directory Entries API](Web-API-File_and_Directory_Entries_API--41e40f50c8.md), and the [File API](Web-API-File_API--615531f1f5.md).

## Concepts and Usage

This API allows interaction with files on a user's local device, or on a user-accessible network file system. Core functionality of this API includes reading files, writing or saving files, and access to directory structure.

Most of the interaction with files and directories is accomplished through handles. A parent [FileSystemHandle](Web-API-FileSystemHandle--ee6f5c7480.md) class helps define two child classes: [FileSystemFileHandle](Web-API-FileSystemFileHandle--611ab8691f.md) and [FileSystemDirectoryHandle](Web-API-FileSystemDirectoryHandle--8944f9ac6b.md), for files and directories respectively.

The handles represent a file or directory on the user's system. You can first gain access to them by showing the user a file or directory picker using methods such as [window.showOpenFilePicker()](Web-API-Window-showOpenFilePicker--aee5f28d69.md) and [window.showDirectoryPicker()](Web-API-Window-showDirectoryPicker--9cd5438ce0.md). Once these are called, the file picker presents itself and the user selects either a file or directory. Once this happens successfully, a handle is returned.

You can also gain access to file handles via:

- The [DataTransferItem.getAsFileSystemHandle()](Web-API-DataTransferItem-getAsFileSystemHandle--225a374b57.md) method of the [HTML Drag and Drop API](https://developer.mozilla.org/en-US/docs/Web/API/HTML%20Drag%20and%20Drop%20API).
- The [File Handling API](https://developer.chrome.com/docs/capabilities/web-apis/file-handling).

Each handle provides its own functionality and there are a few differences depending on which one you are using (see the [interfaces](#interfaces) section for specific details). You then can access file data, or information (including children) of the directory selected. This API opens up potential functionality the web has been lacking. Still, security has been of utmost concern when designing the API, and access to file/directory data is disallowed unless the user specifically permits it (note that this is not the case with the [Origin private file system](#origin_private_file_system), because it is not visible to the user).

> [!NOTE]
> The different exceptions that can be thrown when using the features of this API are listed on relevant pages as defined in the spec. However, the situation is made more complex by the interaction of the API and the underlying operating system. A proposal has been made to [list the error mappings in the spec](https://github.com/whatwg/fs/issues/57), which includes useful related information.

> [!NOTE]
> Objects based on [FileSystemHandle](Web-API-FileSystemHandle--ee6f5c7480.md) can also be serialized into an [IndexedDB](https://developer.mozilla.org/en-US/docs/Web/API/IndexedDB%20API) database instance, or transferred via [postMessage()](Web-API-Window-postMessage--9e3b12bb0e.md).

### Origin private file system

The origin private file system (OPFS) is a storage endpoint provided as part of the File System API, which is private to the origin of the page and not visible to the user like the regular file system. It provides access to a special kind of file that is highly optimized for performance and offers in-place write access to its content.

The following are some possible use cases:

- Apps with persistent uploader
  - When a file or directory is selected for upload, you can copy the file into a local sandbox and upload a chunk at a time.
  - The app can restart uploads after an interruption, such as the browser being closed or crashing, connectivity getting interrupted, or the computer getting shut down.

- Video game or other apps with lots of media assets
  - The app downloads one or several large tarballs and expands them locally into a directory structure.
  - The app pre-fetches assets in the background, so the user can go to the next task or game level without waiting for a download.

- Audio or photo editor with offline access or local cache (great for performance and speed)
  - The app can write to files in place (for example, overwriting just the ID3/EXIF tags and not the entire file).

- Offline video viewer
  - The app can download large files (>1GB) for later viewing.
  - The app can access partially downloaded files (so that you can watch the first chapter of your DVD, even if the app is still downloading the rest of the content or if the app didn't complete the download because you had to run to catch a train).

- Offline web mail client
  - The client downloads attachments and stores them locally.
  - The client caches attachments for later upload.

Read our [Origin private file system](Web-API-File_System_API-Origin_private_file_system--9a145aba11.md) for instructions on how to use it.

### Saving files

- In the case of the asynchronous handles, use the [FileSystemWritableFileStream](Web-API-FileSystemWritableFileStream--ef40082da2.md) interface. Once the data you'd like to save is in a format of [Blob](Web-API-Blob--ebae84163e.md), [String](../web-javascript/Web-JavaScript-Reference-Global_Objects-String--f51671f85b.md) object, string literal or [buffer](../web-javascript/Web-JavaScript-Reference-Global_Objects-ArrayBuffer--ec22024866.md), you can open a stream and save the data to a file. This can be the existing file or a new file.
- In the case of the synchronous [FileSystemSyncAccessHandle](Web-API-FileSystemSyncAccessHandle--3abf7f3c97.md), you write changes to a file using the [write()](Web-API-FileSystemSyncAccessHandle-write--e9ffb8bfb2.md) method. You can optionally also call [flush()](Web-API-FileSystemSyncAccessHandle-flush--48602e0ce8.md) if you need the changes committed to disk at a specific time (otherwise you can leave the underlying operating system to handle this when it sees fit, which should be OK in most cases).

## Interfaces

- [FileSystemChangeRecord](Web-API-FileSystemChangeRecord--8083896d01.md) *[experimental]*
  - : Contains details of a single change observed by a [FileSystemObserver](https://developer.mozilla.org/en-US/docs/Web/API/FileSystemObserver).
- [FileSystemHandle](Web-API-FileSystemHandle--ee6f5c7480.md)
  - : An object which represents a file or directory entry. Multiple handles can represent the same entry. For the most part you do not work with `FileSystemHandle` directly but rather its child interfaces [FileSystemFileHandle](Web-API-FileSystemFileHandle--611ab8691f.md) and [FileSystemDirectoryHandle](Web-API-FileSystemDirectoryHandle--8944f9ac6b.md).
- [FileSystemFileHandle](Web-API-FileSystemFileHandle--611ab8691f.md)
  - : Provides a handle to a file system entry.
- [FileSystemDirectoryHandle](Web-API-FileSystemDirectoryHandle--8944f9ac6b.md)
  - : Provides a handle to a file system directory.
- [FileSystemObserver](https://developer.mozilla.org/en-US/docs/Web/API/FileSystemObserver) *[experimental]*
  - : Provides a mechanism to observe changes to selected files or directories.
- [FileSystemSyncAccessHandle](Web-API-FileSystemSyncAccessHandle--3abf7f3c97.md)
  - : Provides a synchronous handle to a file system entry, which operates in-place on a single file on disk. The synchronous nature of the file reads and writes allows for higher performance for critical methods in contexts where asynchronous operations come with high overhead, e.g., [WebAssembly](../webassembly/WebAssembly--3cc64514d3.md). This class is only accessible inside dedicated [Web Workers](Web-API-Web_Workers_API--375311b38e.md) for files within the [origin private file system](#origin_private_file_system).
- [FileSystemWritableFileStream](Web-API-FileSystemWritableFileStream--ef40082da2.md)
  - : A [WritableStream](Web-API-WritableStream--fdacad6a88.md) object with additional convenience methods, which operates on a single file on disk.

### Extensions to other interfaces

- [Window.showDirectoryPicker()](Web-API-Window-showDirectoryPicker--9cd5438ce0.md)
  - : Displays a directory picker which allows the user to select a directory.
- [Window.showOpenFilePicker()](Web-API-Window-showOpenFilePicker--aee5f28d69.md)
  - : Shows a file picker that allows a user to select a file or multiple files.
- [Window.showSaveFilePicker()](Web-API-Window-showSaveFilePicker--13d41b3719.md)
  - : Shows a file picker that allows a user to save a file.
- [DataTransferItem.getAsFileSystemHandle()](Web-API-DataTransferItem-getAsFileSystemHandle--225a374b57.md)
  - : Returns a [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that fulfills with a [FileSystemFileHandle](Web-API-FileSystemFileHandle--611ab8691f.md) if the dragged item is a file, or fulfills with a [FileSystemDirectoryHandle](Web-API-FileSystemDirectoryHandle--8944f9ac6b.md) if the dragged item is a directory.
- [StorageManager.getDirectory()](Web-API-StorageManager-getDirectory--4f117b2515.md)
  - : Used to obtain a reference to a [FileSystemDirectoryHandle](Web-API-FileSystemDirectoryHandle--8944f9ac6b.md) object allowing access to a directory and its contents, stored in the [origin private file system](Web-API-File_System_API-Origin_private_file_system--9a145aba11.md). Returns a [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that fulfills with a [FileSystemDirectoryHandle](Web-API-FileSystemDirectoryHandle--8944f9ac6b.md) object.

## Examples

### Accessing files

The below code allows the user to choose a file from the file picker.

```js
async function getFile() {
  // Open file picker and destructure the result the first handle
  const [fileHandle] = await window.showOpenFilePicker();
  const file = await fileHandle.getFile();
  return file;
}
```

The following asynchronous function presents a file picker and once a file is chosen, uses the `getFile()` method to retrieve the contents.

```js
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

async function getTheFile() {
  // Open file picker and destructure the result the first handle
  const [fileHandle] = await window.showOpenFilePicker(pickerOpts);

  // get file contents
  const fileData = await fileHandle.getFile();
}
```

### Accessing directories

The following example returns a directory handle with the specified name. If the directory does not exist, it is created.

```js
const dirName = "directoryToGetName";

// assuming we have a directory handle: 'currentDirHandle'
const subDir = await currentDirHandle.getDirectoryHandle(dirName, {
  create: true,
});
```

The following asynchronous function uses `resolve()` to find the path to a chosen file, relative to a specified directory handle.

```js
async function returnPathDirectories(directoryHandle) {
  // Get a file handle by showing a file picker:
  const [handle] = await self.showOpenFilePicker();
  if (!handle) {
    // User canceled, or otherwise failed to open a file.
    return;
  }

  // Check if handle exists inside our directory handle
  const relativePaths = await directoryHandle.resolve(handle);

  if (relativePaths === null) {
    // Not inside directory handle
  } else {
    // relativePaths is an array of names, giving the relative path

    for (const name of relativePaths) {
      // log each entry
      console.log(name);
    }
  }
}
```

### Writing to files

The following asynchronous function opens the save file picker, which returns a [FileSystemFileHandle](Web-API-FileSystemFileHandle--611ab8691f.md) once a file is selected. A writable stream is then created using the [FileSystemFileHandle.createWritable()](Web-API-FileSystemFileHandle-createWritable--a023c89c02.md) method.

A user-defined [Blob](Web-API-Blob--ebae84163e.md) is then written to the stream which is subsequently closed.

```js
async function saveFile() {
  // create a new handle
  const newHandle = await window.showSaveFilePicker();

  // create a FileSystemWritableFileStream to write to
  const writableStream = await newHandle.createWritable();

  // write our file
  await writableStream.write(imgBlob);

  // close the file and write the contents to disk.
  await writableStream.close();
}
```

The following show different examples of options that can be passed into the `write()` method.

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

### Synchronously reading and writing files in OPFS

This example synchronously reads and writes a file to the [origin private file system](#origin_private_file_system).

The following asynchronous event handler function is contained inside a Web Worker. On receiving a message from the main thread it:

- Creates a synchronous file access handle.
- Gets the size of the file and creates an [ArrayBuffer](../web-javascript/Web-JavaScript-Reference-Global_Objects-ArrayBuffer--ec22024866.md) to contain it.
- Reads the file contents into the buffer.
- Encodes the message and writes it to the end of the file.
- Persists the changes to disk and closes the access handle.

```js
onmessage = async (e) => {
  // retrieve message sent to work from main script
  const message = e.data;

  // Get handle to draft file in OPFS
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
> In earlier versions of the spec, [close()](Web-API-FileSystemSyncAccessHandle-close--05cde03a42.md), [flush()](Web-API-FileSystemSyncAccessHandle-flush--48602e0ce8.md), [getSize()](Web-API-FileSystemSyncAccessHandle-getSize--33789df27f.md), and [truncate()](Web-API-FileSystemSyncAccessHandle-truncate--f4944bf08b.md) were unergonomically specified as asynchronous methods. This has now been [amended](https://github.com/whatwg/fs/issues/7), but some browsers still support the asynchronous versions.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/File_System_API)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/File_System_API)

## See also

- [The File System Access API: simplifying access to local files](https://developer.chrome.com/docs/capabilities/web-apis/file-system-access)
- [The origin private file system](https://web.dev/articles/origin-private-file-system)
