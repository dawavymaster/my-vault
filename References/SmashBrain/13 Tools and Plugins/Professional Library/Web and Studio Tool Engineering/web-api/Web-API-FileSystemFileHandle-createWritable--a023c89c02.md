---
title: 'MDN — FileSystemFileHandle: createWritable() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/FileSystemFileHandle/createWritable
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: e86e36e8929a12c6bc7f746b1b16a59021a459fa9bdcce07c6698fb6a738bf1a
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 842
---

# MDN — FileSystemFileHandle: createWritable() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [FileSystemFileHandle](Web-API-FileSystemFileHandle--611ab8691f.md) · [FileSystemWritableFileStream](Web-API-FileSystemWritableFileStream--ef40082da2.md) · [FileSystemWritableFileStream: write() method](Web-API-FileSystemWritableFileStream-write--4521f6a0d3.md) · [File System API](Web-API-File_System_API--ad68eb0532.md) · [Window: showSaveFilePicker() method](Web-API-Window-showSaveFilePicker--13d41b3719.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/FileSystemFileHandle/createWritable) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/filesystemfilehandle/createwritable/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/filesystemfilehandle/createwritable/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.FileSystemFileHandle.createWritable`

## Reference text

*[secure context required]**[worker availability: see upstream page]*

The **`createWritable()`** method of the [FileSystemFileHandle](Web-API-FileSystemFileHandle--611ab8691f.md) interface creates a [FileSystemWritableFileStream](Web-API-FileSystemWritableFileStream--ef40082da2.md) that can be used to write to a file.
The method returns a [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) which resolves to this created stream.

Any changes made through the stream won't be reflected in the file represented by the file handle until the stream has been closed.
This is typically implemented by writing data to a temporary file, and only replacing the file represented by file handle with the temporary file when the writable file stream is closed.

## Syntax

```js-nolint
createWritable()
createWritable(options)
```

### Parameters

- `options` *[optional]*
  - : An object with the following properties:
    - `keepExistingData` *[optional]*
      - : A [Boolean](../web-javascript/Web-JavaScript-Reference-Global_Objects-Boolean--250afa1143.md). Default `false`.
        When set to `true` if the file exists, the existing file is first copied to the temporary file.
        Otherwise the temporary file starts out empty.
    - `mode` *[optional]* [Upstream template: non-standard_inline]
      - : A string specifying the locking mode for the writable file stream. The default value is `"siloed"`.
        Possible values are:
        - `"exclusive"`
          - : Only one `FileSystemWritableFileStream` writer can be opened. Attempting to open subsequent writers before the first writer is closed results in a `NoModificationAllowedError` exception being thrown.
        - `"siloed"`
          - : Multiple `FileSystemWritableFileStream` writers can be opened at the same time, each with its own swap file, for example when using the same app in multiple tabs. The last writer opened has its data written, as the data gets flushed when each writer is closed.

### Return value

A [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) which resolves to a [FileSystemWritableFileStream](Web-API-FileSystemWritableFileStream--ef40082da2.md) object.

### Exceptions

- `NotAllowedError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if the [PermissionStatus.state](https://developer.mozilla.org/en-US/docs/Web/API/PermissionStatus/state) for the handle is not `'granted'` in `readwrite` mode.
- `NotFoundError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if current entry is not found.
- `NoModificationAllowedError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if the browser is not able to acquire a lock on the file associated with the file handle. This could be because `mode` is set to `exclusive` and an attempt is made to open multiple writers simultaneously.
- `AbortError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if implementation-defined malware scans and safe-browsing checks fails.

## Examples

### Basic usage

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

### Expanded usage with options

Our [`createWritable()` mode test](https://mdn.github.io/dom-examples/file-system-api/createwritable-mode/) example (see the [source code](https://github.com/mdn/dom-examples/tree/main/file-system-api/createwritable-mode)) provides a [button](../web-html/Web-HTML-Reference-Elements-button--7f37a65258.md) to select a file to write to, a text [input](../web-html/Web-HTML-Reference-Elements-input--468e218f3a.md) field into which you can enter some text to write to the file, and a second `<button>` to write the text to the file.

In the demo above, try selecting a text file on your file system (or entering a new file name), entering some text into the input field, and writing the text to the file. Open the file on your file system to check whether the write was successful.

Also, try opening the page in two browser tabs simultaneously. Select a file to write to in the first tab, and then immediately try selecting the same file to write to in the second tab. You should get an error message because we set `mode: "exclusive"` in the `createWritable()` call.

Below we'll explore the code.

#### HTML

The two [button](../web-html/Web-HTML-Reference-Elements-button--7f37a65258.md) elements and text [input](../web-html/Web-HTML-Reference-Elements-input--468e218f3a.md) field look like this:

```html
<ol>
  <li>
    Select a file to write to: <button class="select">Select file</button>
  </li>
  <li>
    <label for="file-text">Enter text to write to the file:</label>
    <input type="text" id="file-text" name="file-text" disabled />
  </li>
  <li>
    Write your text to the file:
    <button class="write" disabled>Write text</button>
  </li>
</ol>
```

The text input field and the write text button are set to be disabled initially via the [`disabled`](../web-html/Web-HTML-Reference-Attributes-disabled--91db9ec82b.md) attribute — they shouldn't be used until the user has selected a file to write to.

```css hidden
li {
  margin-bottom: 10px;
}
```

#### JavaScript

We start by grabbing references to the select file button, the write text button, and the text input field. We also declare a global variable `writableStream`, which will store a reference to the writeable stream for writing the text to the file, once created. We initially set it to `null`.

```js
const selectBtn = document.querySelector(".select");
const writeBtn = document.querySelector(".write");
const fileText = document.querySelector("#file-text");

let writableStream = null;
```

Next, we create an async function called `selectFile()`, which we'll invoke when the select button is pressed. This uses the [Window.showSaveFilePicker()](Web-API-Window-showSaveFilePicker--13d41b3719.md) method to show the user a file picker dialog and create a file handle to the file they choose. On that handle, we invoke the `createWritable()` method to create a stream to write the text to the selected file. If the call fails, we log an error to the console.

We pass `createWritable()` an options object containing the following options:

- `keepExistingData: true`: If the selected file already exists, and data contained within it is copied to the temporary file before writing commences.
- `mode: "exclusive"`: States that only one writer can be open on the file handle simultaneously. If a second user loads the example and tries to select a file, they will get an error.

Last of all, we enable the input field and the write text button, as they are needed for the next step, and disable the select file button (this is not currently needed).

```js
async function selectFile() {
  // Create a new handle
  const handle = await window.showSaveFilePicker();

  // Create a FileSystemWritableFileStream to write to
  try {
    writableStream = await handle.createWritable({
      keepExistingData: true,
      mode: "exclusive",
    });
  } catch (e) {
    if (e.name === "NoModificationAllowedError") {
      console.log(
        `You can't access that file right now; someone else is trying to modify it. Try again later.`,
      );
    } else {
      console.log(e.message);
    }
  }

  // Enable text field and write button, disable select button
  fileText.disabled = false;
  writeBtn.disabled = false;
  selectBtn.disabled = true;
}
```

Our next function, `writeFile()`, writes the text entered into the input field to the chosen file using [FileSystemWritableFileStream.write()](Web-API-FileSystemWritableFileStream-write--4521f6a0d3.md), then empties the input field. We then close the writable stream using [WritableStream.close()](Web-API-WritableStream-close--c02b5e7074.md), and reset the demo so it can be run again — the `disabled` states of the controls are toggled back to their original states, and the `writableStream` variable is set back to `null`.

```js
async function writeFile() {
  // Write text to our file and empty out the text field
  await writableStream.write(fileText.value);
  fileText.value = "";

  // Close the file and write the contents to disk.
  await writableStream.close();

  // Disable text field and write button, enable select button
  fileText.disabled = true;
  writeBtn.disabled = true;
  selectBtn.disabled = false;

  // Set writableStream back to null
  writableStream = null;
}
```

To get the demo running, we set event listeners on the buttons so that the relevant function is run when each one is clicked.

```js
selectBtn.addEventListener("click", selectFile);
writeBtn.addEventListener("click", writeFile);
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/FileSystemFileHandle/createWritable)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/FileSystemFileHandle/createWritable)

## See also

- [File System API](Web-API-File_System_API--ad68eb0532.md)
- [The File System Access API: simplifying access to local files](https://developer.chrome.com/docs/capabilities/web-apis/file-system-access)
