---
title: MDN — FileReader
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/FileReader
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 68fec27bd640c21d73c6366ea20e43f395f91cd9be72997621f56221d47cfca6
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 475
---

# MDN — FileReader

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Blob](Web-API-Blob--ebae84163e.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [DataTransfer](Web-API-DataTransfer--cceb46f6c4.md) · [EventTarget: addEventListener() method](Web-API-EventTarget-addEventListener--62919e8c7d.md) · [EventTarget: removeEventListener() method](Web-API-EventTarget-removeEventListener--92c435a228.md) · [File](Web-API-File--8e419181af.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/FileReader) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/filereader/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/filereader/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.FileReader`

## Reference text

*[worker availability: see upstream page]*

The **`FileReader`** interface lets web applications asynchronously read the contents of files (or raw data buffers) stored on the user's computer, using [File](Web-API-File--8e419181af.md) or [Blob](Web-API-Blob--ebae84163e.md) objects to specify the file or data to read.

File objects may be obtained from a [FileList](Web-API-FileList--feb71d5c59.md) object returned as a result of a user selecting files using the `<input type="file">` element, or from a drag and drop operation's [DataTransfer](Web-API-DataTransfer--cceb46f6c4.md) object. `FileReader` can only access the contents of files that the user has explicitly selected; it cannot be used to read a file by pathname from the user's file system. To read files on the client's file system by pathname, use the [File System Access API](Web-API-File_System_API--ad68eb0532.md). To read server-side files, use [fetch()](Web-API-Window-fetch--920006feb5.md), with [CORS](../web-http/Web-HTTP-Guides-CORS--171fb169f5.md) permission if reading cross-origin.

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/FileReader)

## Constructor

- [FileReader()](https://developer.mozilla.org/en-US/docs/Web/API/FileReader/FileReader)
  - : Returns a new `FileReader` object.

See [Using files from web applications](Web-API-File_API-Using_files_from_web_applications--86739960b7.md) for details and examples.

## Instance properties

- [FileReader.error](https://developer.mozilla.org/en-US/docs/Web/API/FileReader/error) *[read-only]*
  - : A [DOMException](Web-API-DOMException--e2b088cb9e.md) representing the error that occurred while reading the file.
- [FileReader.readyState](https://developer.mozilla.org/en-US/docs/Web/API/FileReader/readyState) *[read-only]*
  - : A number indicating the state of the `FileReader`. This is one of the following:

    | Name      | Value | Description                                 |
    | --------- | ----- | ------------------------------------------- |
    | `EMPTY`   | `0`   | No data has been loaded yet.                |
    | `LOADING` | `1`   | Data is currently being loaded.             |
    | `DONE`    | `2`   | The entire read request has been completed. |

- [FileReader.result](Web-API-FileReader-result--56d057235e.md) *[read-only]*
  - : The file's contents. This property is only valid after the read operation is complete, and the format of the data depends on which of the methods was used to initiate the read operation.

## Instance methods

- [FileReader.abort()](https://developer.mozilla.org/en-US/docs/Web/API/FileReader/abort)
  - : Aborts the read operation. Upon return, the `readyState` will be `DONE`.
- [FileReader.readAsArrayBuffer()](https://developer.mozilla.org/en-US/docs/Web/API/FileReader/readAsArrayBuffer)
  - : Starts reading the contents of the specified [Blob](Web-API-Blob--ebae84163e.md), once finished, the `result` attribute contains an [ArrayBuffer](../web-javascript/Web-JavaScript-Reference-Global_Objects-ArrayBuffer--ec22024866.md) representing the file's data.
- [FileReader.readAsBinaryString()](https://developer.mozilla.org/en-US/docs/Web/API/FileReader/readAsBinaryString) *[deprecated]*
  - : Starts reading the contents of the specified [Blob](Web-API-Blob--ebae84163e.md), once finished, the `result` attribute contains the raw binary data from the file as a string.
- [FileReader.readAsDataURL()](https://developer.mozilla.org/en-US/docs/Web/API/FileReader/readAsDataURL)
  - : Starts reading the contents of the specified [Blob](Web-API-Blob--ebae84163e.md), once finished, the `result` attribute contains a `data:` URL representing the file's data.
- [FileReader.readAsText()](https://developer.mozilla.org/en-US/docs/Web/API/FileReader/readAsText)
  - : Starts reading the contents of the specified [Blob](Web-API-Blob--ebae84163e.md), once finished, the `result` attribute contains the contents of the file as a text string. An optional encoding name can be specified.

## Events

Listen to these events using [addEventListener()](Web-API-EventTarget-addEventListener--62919e8c7d.md) or by assigning an event listener to the `oneventname` property of this interface. Remove the event listeners with [removeEventListener()](Web-API-EventTarget-removeEventListener--92c435a228.md), once `FileReader` is no longer used, to avoid memory leaks.

- [abort](https://developer.mozilla.org/en-US/docs/Web/API/FileReader/abort_event)
  - : Fired when a read has been aborted, for example because the program called [FileReader.abort()](https://developer.mozilla.org/en-US/docs/Web/API/FileReader/abort).
- [error](https://developer.mozilla.org/en-US/docs/Web/API/FileReader/error_event)
  - : Fired when the read failed due to an error.
- [load](https://developer.mozilla.org/en-US/docs/Web/API/FileReader/load_event)
  - : Fired when a read has completed successfully.
- [loadend](https://developer.mozilla.org/en-US/docs/Web/API/FileReader/loadend_event)
  - : Fired when a read has completed, successfully or not.
- [loadstart](https://developer.mozilla.org/en-US/docs/Web/API/FileReader/loadstart_event)
  - : Fired when a read has started.
- [progress](https://developer.mozilla.org/en-US/docs/Web/API/FileReader/progress_event)
  - : Fired periodically as data is read.

## Examples

### Using FileReader

This example reads and displays the contents of a text file directly in the browser.

#### HTML

```html
<h1>File Reader</h1>
<input type="file" id="file-input" />
<div id="message"></div>
<pre id="file-content"></pre>
```

#### JavaScript

```js
const fileInput = document.getElementById("file-input");
const fileContentDisplay = document.getElementById("file-content");
const messageDisplay = document.getElementById("message");

fileInput.addEventListener("change", handleFileSelection);

function handleFileSelection(event) {
  const file = event.target.files[0];
  fileContentDisplay.textContent = ""; // Clear previous file content
  messageDisplay.textContent = ""; // Clear previous messages

  // Validate file existence and type
  if (!file) {
    showMessage("No file selected. Please choose a file.", "error");
    return;
  }

  if (!file.type.startsWith("text")) {
    showMessage("Unsupported file type. Please select a text file.", "error");
    return;
  }

  // Read the file
  const reader = new FileReader();
  reader.onload = () => {
    fileContentDisplay.textContent = reader.result;
  };
  reader.onerror = () => {
    showMessage("Error reading the file. Please try again.", "error");
  };
  reader.readAsText(file);
}

// Displays a message to the user
function showMessage(message, type) {
  messageDisplay.textContent = message;
  messageDisplay.style.color = type === "error" ? "red" : "green";
}
```

### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/FileReader)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/FileReader)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/FileReader)

## See also

- [Using files from web applications](Web-API-File_API-Using_files_from_web_applications--86739960b7.md)
- [File](Web-API-File--8e419181af.md)
- [Blob](Web-API-Blob--ebae84163e.md)
- [FileReaderSync](Web-API-FileReaderSync--bf8dab5f24.md)
