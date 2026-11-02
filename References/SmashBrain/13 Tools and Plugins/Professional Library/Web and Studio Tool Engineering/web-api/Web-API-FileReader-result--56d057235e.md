---
title: 'MDN — FileReader: result property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/FileReader/result
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: cafe057245e28af4ac611a469f81e880c6570293b0608605cacce6975b799d34
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 283
---

# MDN — FileReader: result property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [FileReader](Web-API-FileReader--1e09fbd27a.md) · [`<input type="file">` HTML attribute value](../web-html/Web-HTML-Reference-Elements-input-file--04f6cdd7d6.md) · [ArrayBuffer](../web-javascript/Web-JavaScript-Reference-Global_Objects-ArrayBuffer--ec22024866.md) · [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/FileReader/result) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/filereader/result/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/filereader/result/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.FileReader.result`

## Reference text

*[worker availability: see upstream page]*

The **`result`** read-only property of the [FileReader](Web-API-FileReader--1e09fbd27a.md) interface returns the
file's contents. This property is only valid after the read operation is complete, and
the format of the data depends on which of the methods was used to initiate the read
operation.

## Value

An appropriate string or [ArrayBuffer](../web-javascript/Web-JavaScript-Reference-Global_Objects-ArrayBuffer--ec22024866.md) based on which of the reading methods
was used to initiate the read operation. The value is `null` if the reading
is not yet complete or was unsuccessful.

The result types are described below.

<table class="no-markdown">
  <thead>
    <tr>
      <th scope="col">Method</th>
      <th scope="col">Description</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>
        [readAsArrayBuffer()](https://developer.mozilla.org/en-US/docs/Web/API/FileReader/readAsArrayBuffer)
      </td>
      <td>
        The <code>result</code> is a JavaScript
        [ArrayBuffer](../web-javascript/Web-JavaScript-Reference-Global_Objects-ArrayBuffer--ec22024866.md)
        containing binary data.
      </td>
    </tr>
    <tr>
      <td>
        [readAsBinaryString()](https://developer.mozilla.org/en-US/docs/Web/API/FileReader/readAsBinaryString)
      </td>
      <td>
        The <code>result</code> contains the raw binary data from the file in a
        string.
      </td>
    </tr>
    <tr>
      <td>
        [readAsDataURL()](https://developer.mozilla.org/en-US/docs/Web/API/FileReader/readAsDataURL)
      </td>
      <td>
        The <code>result</code> is a string with a <code>data:</code> URL
        representing the file's data.
      </td>
    </tr>
    <tr>
      <td>
        [readAsText()](https://developer.mozilla.org/en-US/docs/Web/API/FileReader/readAsText)
      </td>
      <td>The <code>result</code> is text in a string.</td>
    </tr>
  </tbody>
</table>

## Examples

This example presents a function `reader()` which reads a file from a [file input](../web-html/Web-HTML-Reference-Elements-input-file--04f6cdd7d6.md). It works by creating a [FileReader](Web-API-FileReader--1e09fbd27a.md) object and creating a listener for [load](https://developer.mozilla.org/en-US/docs/Web/API/FileReader/load_event) events, such that when then file is read, the `result` is obtained and passed to the callback function provided to `reader()`.

The content is handled as raw text data.

```js
// Given this HTMLInputElement of type="file":
// <input id="image" type="file" accept="image/*">

function reader(file, callback) {
  const fr = new FileReader();
  fr.onload = () => callback(null, fr.result);
  fr.onerror = (err) => callback(err);
  fr.readAsDataURL(file);
}

document.querySelector("#image").addEventListener("change", (evt) => {
  // No files, do nothing.
  if (!evt.target.files) {
    return;
  }
  reader(evt.target.files[0], (err, res) => {
    console.log(res); // Base64 `data:image/...` String result.
  });
});
```

Given the asynchronous nature of [FileReader](Web-API-FileReader--1e09fbd27a.md), you could use a Promise-based approach. Here's an example for a [file input](../web-html/Web-HTML-Reference-Elements-input-file--04f6cdd7d6.md) with attribute `multiple` that returns a [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md).

```js
// Given this HTMLInputElement:
// <input id="images" type="file" accept="image/*" multiple>

const reader = (file) =>
  new Promise((resolve, reject) => {
    const fr = new FileReader();
    fr.onload = () => resolve(fr);
    fr.onerror = (err) => reject(err);
    fr.readAsDataURL(file);
  });

async function logImagesData(fileList) {
  let fileResults = [];
  const frPromises = fileList.map(reader);

  try {
    fileResults = await Promise.all(frPromises);
  } catch (err) {
    // In this specific case, Promise.all() might be preferred
    // over Promise.allSettled(), since it isn't trivial to modify
    // a FileList to a subset of files of what the user initially
    // selected. Therefore, let's just stash the entire operation.
    console.error(err);
    return;
  }

  fileResults.forEach((fr) => {
    console.log(fr.result); // Base64 `data:image/...` String result.
  });
}

// HTMLInputElement type="file" Event handler:
document.querySelector("#images").addEventListener("change", (evt) => {
  // If no files, do nothing.
  if (!evt.target.files) {
    return;
  }
  logImagesData([...evt.target.files]);
});
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/FileReader/result)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/FileReader/result)

## See also

- [FileReader](Web-API-FileReader--1e09fbd27a.md)
