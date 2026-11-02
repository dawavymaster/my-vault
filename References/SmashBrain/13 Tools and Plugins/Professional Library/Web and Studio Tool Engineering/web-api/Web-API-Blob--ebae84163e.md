---
title: MDN — Blob
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Blob
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 6ee5367e264c8278a9c6c1e20145a6e065a9d276520edb949ded45329253c380
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 537
---

# MDN — Blob

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Blob: Blob() constructor](Web-API-Blob-Blob--34c1986954.md) · [Blob: slice() method](Web-API-Blob-slice--43881a2112.md) · [Blob: stream() method](Web-API-Blob-stream--dd1752446d.md) · [Blob: type property](Web-API-Blob-type--050c82230b.md) · [File](Web-API-File--8e419181af.md) · [FileReader](Web-API-FileReader--1e09fbd27a.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Blob) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/blob/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/blob/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.Blob`

## Reference text

*[worker availability: see upstream page]*

The **`Blob`** interface represents a blob, which is a file-like object of immutable, raw data; they can be read as text or binary data, or converted into a [ReadableStream](Web-API-ReadableStream--7dbce3b88a.md) so its methods can be used for processing the data.

Blobs can represent data that isn't necessarily in a JavaScript-native format. The [File](Web-API-File--8e419181af.md) interface is based on `Blob`, inheriting blob functionality and expanding it to support files on the user's system.

## Using blobs

To construct a `Blob` from other non-blob objects and data, use the [Blob()](Web-API-Blob-Blob--34c1986954.md) constructor. To create a blob that contains a subset of another blob's data, use the [slice()](Web-API-Blob-slice--43881a2112.md) method. To obtain a `Blob` object for a file on the user's file system, see the [File](Web-API-File--8e419181af.md) documentation.

The APIs accepting `Blob` objects are also listed in the [File](Web-API-File--8e419181af.md) documentation.

## Constructor

- [Blob()](Web-API-Blob-Blob--34c1986954.md)
  - : Returns a newly created `Blob` object which contains a concatenation of all of the data in the array passed into the constructor.

## Instance properties

- [Blob.size](https://developer.mozilla.org/en-US/docs/Web/API/Blob/size) *[read-only]*
  - : The size, in bytes, of the data contained in the `Blob` object.
- [Blob.type](Web-API-Blob-type--050c82230b.md) *[read-only]*
  - : A string indicating the MIME type of the data contained in the `Blob`. If the type is unknown, this string is empty.

## Instance methods

- [Blob.arrayBuffer()](https://developer.mozilla.org/en-US/docs/Web/API/Blob/arrayBuffer)
  - : Returns a promise that resolves with an [ArrayBuffer](../web-javascript/Web-JavaScript-Reference-Global_Objects-ArrayBuffer--ec22024866.md) containing the entire contents of the `Blob` as binary data.
- [Blob.bytes()](https://developer.mozilla.org/en-US/docs/Web/API/Blob/bytes)
  - : Returns a promise that resolves with a [Uint8Array](../web-javascript/Web-JavaScript-Reference-Global_Objects-Uint8Array--6959d0332a.md) containing the contents of the `Blob`.
- [Blob.slice()](Web-API-Blob-slice--43881a2112.md)
  - : Returns a new `Blob` object containing the data in the specified range of bytes of the blob on which it's called.
- [Blob.stream()](Web-API-Blob-stream--dd1752446d.md)
  - : Returns a [ReadableStream](Web-API-ReadableStream--7dbce3b88a.md) that can be used to read the contents of the `Blob` as chunks of raw bytes.
- [Blob.text()](https://developer.mozilla.org/en-US/docs/Web/API/Blob/text)
  - : Returns a promise that resolves with a string containing the entire contents of the `Blob` interpreted as UTF-8 text.
- [Blob.textStream()](https://developer.mozilla.org/en-US/docs/Web/API/Blob/textStream) *[experimental]*
  - : Returns a [ReadableStream](Web-API-ReadableStream--7dbce3b88a.md) that can be used to read the contents of the `Blob` in chunks of UTF-8.

## Examples

### Creating a blob

The [Blob()](Web-API-Blob-Blob--34c1986954.md) constructor can create blobs from other objects. For example, to construct a blob from a JSON string:

```js
const obj = { hello: "world" };
const blob = new Blob([JSON.stringify(obj, null, 2)], {
  type: "application/json",
});
```

### Creating a URL representing the contents of a typed array

The following example creates a JavaScript [typed array](../web-javascript/Web-JavaScript-Guide-Typed_arrays--20c9e7189c.md) and creates a new `Blob` containing the typed array's data. It then calls [URL.createObjectURL()](Web-API-URL-createObjectURL_static--a6930fe5f6.md) to convert the blob into a [URL](https://developer.mozilla.org/en-US/docs/Glossary/URL).

```html live-sample___url-from-array
<p>
  This example creates a typed array containing the ASCII codes for the space
  character through the letter Z, then converts it to an object URL. A link to
  open that object URL is created. Click the link to see the decoded object URL.
</p>
```

The main piece of this code for example purposes is the `typedArrayToURL()` function, which creates a `Blob` from the given typed array and returns an object URL for it. Having converted the data into an object URL, it can be used in a number of ways, including as the value of the [img](../web-html/Web-HTML-Reference-Elements-img--54b84efd38.md) element's [`src`](../web-html/Web-HTML-Reference-Elements-img--54b84efd38.md) attribute (assuming the data contains an image, of course).

```js live-sample___url-from-array
function showViewLiveResultButton() {
  if (window.self !== window.top) {
    // Ensure that if our document is in a frame, we get the user
    // to first open it in its own tab or window. Otherwise, this
    // example won't work.
    const p = document.querySelector("p");
    p.textContent = "";
    const button = document.createElement("button");
    button.textContent = "View live result of the example code above";
    p.append(button);
    button.addEventListener("click", () => window.open(location.href));
    return true;
  }
  return false;
}

if (!showViewLiveResultButton()) {
  function typedArrayToURL(typedArray, mimeType) {
    return URL.createObjectURL(
      new Blob([typedArray.buffer], { type: mimeType }),
    );
  }
  const bytes = new Uint8Array(59);

  for (let i = 0; i < 59; i++) {
    bytes[i] = 32 + i;
  }

  const url = typedArrayToURL(bytes, "text/plain");
  const link = document.createElement("a");

  link.href = url;
  link.innerText = "Open the array URL";
  document.body.appendChild(link);
}
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Blob)

### Extracting data from a blob

One way to read content from a `Blob` is to use a [FileReader](Web-API-FileReader--1e09fbd27a.md). The following code reads the content of a `Blob` as a typed array:

```js
const reader = new FileReader();
reader.addEventListener("loadend", () => {
  // reader.result contains the contents of blob as a typed array
});
reader.readAsArrayBuffer(blob);
```

Another way to read content from a `Blob` is to use a [Response](Web-API-Response--3be930f95e.md). The following code reads the content of a `Blob` as text:

```js
const text = await new Response(blob).text();
```

Or by using [Blob.text()](https://developer.mozilla.org/en-US/docs/Web/API/Blob/text):

```js
const text = await blob.text();
```

By using other methods of `FileReader`, it is possible to read the contents of a Blob as a string or a data URL.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Blob)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Blob)

## See also

- [FileReader](Web-API-FileReader--1e09fbd27a.md)
- [File](Web-API-File--8e419181af.md)
- [URL.createObjectURL()](Web-API-URL-createObjectURL_static--a6930fe5f6.md)
- [Using files from web applications](Web-API-File_API-Using_files_from_web_applications--86739960b7.md)
