---
title: 'MDN — FileSystemFileHandle: createSyncAccessHandle() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/FileSystemFileHandle/createSyncAccessHandle
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: fffe255078bff2c6c3808a35c6741e5fd7280644e480fd145af0256bbf178431
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 846
---

# MDN — FileSystemFileHandle: createSyncAccessHandle() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [FileSystemDirectoryHandle: getFileHandle() method](Web-API-FileSystemDirectoryHandle-getFileHandle--0ac507714c.md) · [FileSystemFileHandle](Web-API-FileSystemFileHandle--611ab8691f.md) · [FileSystemSyncAccessHandle](Web-API-FileSystemSyncAccessHandle--3abf7f3c97.md) · [FileSystemSyncAccessHandle: close() method](Web-API-FileSystemSyncAccessHandle-close--05cde03a42.md) · [FileSystemSyncAccessHandle: getSize() method](Web-API-FileSystemSyncAccessHandle-getSize--33789df27f.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/FileSystemFileHandle/createSyncAccessHandle) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/filesystemfilehandle/createsyncaccesshandle/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/filesystemfilehandle/createsyncaccesshandle/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.FileSystemFileHandle.createSyncAccessHandle`

## Reference text

*[secure context required]**[worker availability: see upstream page]*

The **`createSyncAccessHandle()`** method of the
[FileSystemFileHandle](Web-API-FileSystemFileHandle--611ab8691f.md) interface returns a [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) which resolves to a [FileSystemSyncAccessHandle](Web-API-FileSystemSyncAccessHandle--3abf7f3c97.md) object
that can be used to synchronously read from and write to a file. The synchronous nature of this method brings performance advantages,
but it is only usable inside dedicated [Web Workers](Web-API-Web_Workers_API--375311b38e.md) for files within the [origin private file system](Web-API-File_System_API-Origin_private_file_system--9a145aba11.md).

Creating a [FileSystemSyncAccessHandle](Web-API-FileSystemSyncAccessHandle--3abf7f3c97.md) takes an exclusive lock on the file associated with the file handle. This prevents the creation of further [FileSystemSyncAccessHandle](Web-API-FileSystemSyncAccessHandle--3abf7f3c97.md)s or [FileSystemWritableFileStream](Web-API-FileSystemWritableFileStream--ef40082da2.md)s for the file until the existing access handle is closed.

## Syntax

```js-nolint
createSyncAccessHandle()
createSyncAccessHandle(options)
```

### Parameters

- `options` *[optional]*
  - : An object with the following properties:
    - `mode` *[optional]* [Upstream template: non-standard_inline]
      - : A string specifying the locking mode for the access handle. The default value is `"readwrite"`.
        Possible values are:
        - `"read-only"`
          - : Multiple `FileSystemSyncAccessHandle` objects can be opened simultaneously on a file (for example when using the same app in multiple tabs), provided they are all opened in `"read-only"` mode. Once opened, read-like methods can be called on the handles — [read()](Web-API-FileSystemSyncAccessHandle-read--3194bdc656.md), [getSize()](Web-API-FileSystemSyncAccessHandle-getSize--33789df27f.md), and [close()](Web-API-FileSystemSyncAccessHandle-close--05cde03a42.md).
        - `"readwrite"`
          - : Only one `FileSystemSyncAccessHandle` object can be opened on a file. Attempting to open subsequent handles before the first handle is closed results in a `NoModificationAllowedError` exception being thrown. Once opened, any available method can be called on the handle.
        - `"readwrite-unsafe"`
          - : Multiple `FileSystemSyncAccessHandle` objects can be opened simultaneously on a file, provided they are all opened in `"readwrite-unsafe"` mode. Once opened, any available method can be called on the handles.

### Return value

A [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) which resolves to a [FileSystemSyncAccessHandle](Web-API-FileSystemSyncAccessHandle--3abf7f3c97.md) object.

### Exceptions

- `NotAllowedError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if the [PermissionStatus.state](https://developer.mozilla.org/en-US/docs/Web/API/PermissionStatus/state) for the handle is not `granted` in `readwrite` mode.
- `InvalidStateError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if the [FileSystemSyncAccessHandle](Web-API-FileSystemSyncAccessHandle--3abf7f3c97.md) object does not represent a file in the [origin private file system](Web-API-File_System_API-Origin_private_file_system--9a145aba11.md).
- `NotFoundError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if current entry is not found.
- `NoModificationAllowedError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if the browser is not able to acquire a lock on the file associated with the file handle. This could be because `mode` is set to `readwrite` and an attempt is made to open multiple handles simultaneously.

## Examples

### Basic usage

The following asynchronous event handler function is contained inside a Web Worker. The snippet inside it creates a synchronous file access handle.

```js
onmessage = async (e) => {
  // Retrieve message sent to work from main script
  const message = e.data;

  // Get handle to draft file
  const root = await navigator.storage.getDirectory();
  const draftHandle = await root.getFileHandle("draft.txt", { create: true });
  // Get sync access handle
  const accessHandle = await draftHandle.createSyncAccessHandle();

  // …

  // Always close FileSystemSyncAccessHandle if done.
  accessHandle.close();
};
```

### Complete example with `mode` option

Our [`createSyncAccessHandle()` mode test](https://mdn.github.io/dom-examples/file-system-api/createsyncaccesshandle-mode/) example (see the [source code](https://github.com/mdn/dom-examples/tree/main/file-system-api/createsyncaccesshandle-mode)) provides an [input](../web-html/Web-HTML-Reference-Elements-input--468e218f3a.md) field to enter text into, and two buttons — one to write entered text to the end of a file in the origin private file system, and one to empty the file when it becomes too full.

Try exploring the demo above, with the browser developer console open so you can see what is happening. If you try opening the demo in multiple browser tabs, you will find that multiple handles can be opened at once to write to the file at the same time. This is because `mode: "readwrite-unsafe"` is set on the `createSyncAccessHandle()` calls.

Below we'll explore the code.

#### HTML

The two [button](../web-html/Web-HTML-Reference-Elements-button--7f37a65258.md) elements and text [input](../web-html/Web-HTML-Reference-Elements-input--468e218f3a.md) field look like this:

```html
<ol>
  <li>
    <label for="file-text">Enter text to write to the file:</label>
    <input type="text" id="file-text" name="file-text" />
  </li>
  <li>
    Write your text to the file: <button class="write">Write text</button>
  </li>
  <li>
    Empty the file if it gets too full:
    <button class="empty">Empty file</button>
  </li>
</ol>
```

#### Main JavaScript

The main thread JavaScript inside the HTML file is shown below. We grab references to the write text button, empty file button, and text input field, then we create a new web worker using the [Worker()](Web-API-Worker-Worker--4ec6c69720.md) constructor. We then define two functions and set them as event handlers on the buttons:

- `writeToOPFS()` is run when the write text button is clicked. This function posts the entered value of the text field to the worker inside an object using the [Worker.postMessage()](Web-API-Worker-postMessage--ae9f29577b.md) method, then empties the text field, ready for the next addition. Note how the passed object also includes a `command: "write"` property to specify that we want to trigger a write action with this message.
- `emptyOPFS()` is run when the empty file button is clicked. This posts an object containing a `command: "empty"` property to the worker specifying that the file is to be emptied.

```js
const writeBtn = document.querySelector(".write");
const emptyBtn = document.querySelector(".empty");
const fileText = document.querySelector("#file-text");

const opfsWorker = new Worker("worker.js");

function writeToOPFS() {
  opfsWorker.postMessage({
    command: "write",
    content: fileText.value,
  });
  console.log("Main script: Text posted to worker");
  fileText.value = "";
}

function emptyOPFS() {
  opfsWorker.postMessage({
    command: "empty",
  });
}

writeBtn.addEventListener("click", writeToOPFS);
emptyBtn.addEventListener("click", emptyOPFS);
```

#### Worker JavaScript

The worker JavaScript is shown below.

First, we run a function called `initOPFS()` that gets a reference to the OPFS root using [StorageManager.getDirectory()](Web-API-StorageManager-getDirectory--4f117b2515.md), creates a file and returns its handle using [FileSystemDirectoryHandle.getFileHandle()](Web-API-FileSystemDirectoryHandle-getFileHandle--0ac507714c.md), and then returns a [FileSystemSyncAccessHandle](Web-API-FileSystemSyncAccessHandle--3abf7f3c97.md) using `createSyncAccessHandle()`. This call includes the `mode: "readwrite-unsafe"` property, allowing multiple handles to access the same file simultaneously.

```js
let accessHandle;

async function initOPFS() {
  const opfsRoot = await navigator.storage.getDirectory();
  const fileHandle = await opfsRoot.getFileHandle("file.txt", { create: true });
  accessHandle = await fileHandle.createSyncAccessHandle({
    mode: "readwrite-unsafe",
  });
}

initOPFS();
```

Inside the worker's [message event](https://developer.mozilla.org/en-US/docs/Web/API/Worker/message_event) handler function, we first get the size of the file using [getSize()](Web-API-FileSystemSyncAccessHandle-getSize--33789df27f.md). We then check to see whether the data sent in the message includes a `command` property value of `"empty"`. If so, we empty the file using [truncate()](Web-API-FileSystemSyncAccessHandle-truncate--f4944bf08b.md) with a value of `0`, and update the file size contained in the `size` variable.

If the message data is something else, we:

- Create a new [TextEncoder](https://developer.mozilla.org/en-US/docs/Web/API/TextEncoder) and [TextDecoder](Web-API-TextDecoder--9deba5742e.md) to handle encoding and decoding the text content later on.
- Encode the message data and write the result to the end of the file using [write()](Web-API-FileSystemSyncAccessHandle-write--e9ffb8bfb2.md), then update the file size contained in the `size` variable.
- Create a [DataView](../web-javascript/Web-JavaScript-Reference-Global_Objects-DataView--bbd870b5aa.md) to contain the file contents, and read the content into it using [read()](Web-API-FileSystemSyncAccessHandle-read--3194bdc656.md).
- Decode the `DataView` contents and log it to the console.

```js
onmessage = function (e) {
  console.log("Worker: Message received from main script");

  // Get the current size of the file
  let size = accessHandle.getSize();

  if (e.data.command === "empty") {
    // Truncate the file to 0 bytes
    accessHandle.truncate(0);

    // Get the current size of the file
    size = accessHandle.getSize();
  } else {
    const textEncoder = new TextEncoder();
    const textDecoder = new TextDecoder();

    // Encode content to write to the file
    const content = textEncoder.encode(e.data.content);
    // Write the content at the end of the file
    accessHandle.write(content, { at: size });

    // Get the current size of the file
    size = accessHandle.getSize();

    // Prepare a data view of the length of the file
    const dataView = new DataView(new ArrayBuffer(size));

    // Read the entire file into the data view
    accessHandle.read(dataView, { at: 0 });

    // Log the current file contents to the console
    console.log(`File contents: ${textDecoder.decode(dataView)}`);

    // Flush the changes
    accessHandle.flush();
  }

  // Log the size of the file to the console
  console.log(`Size: ${size}`);
};
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/FileSystemFileHandle/createSyncAccessHandle)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/FileSystemFileHandle/createSyncAccessHandle)

## See also

- [File System API](Web-API-File_System_API--ad68eb0532.md)
- [The File System Access API: simplifying access to local files](https://developer.chrome.com/docs/capabilities/web-apis/file-system-access)
