---
title: 'MDN — Response: bytes() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Response/bytes
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: ec444d0df6274cebf435c9946eeb6fe08ef469772c50be863b88aa7205b0bc00
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 367
---

# MDN — Response: bytes() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [Using the Fetch API](Web-API-Fetch_API-Using_Fetch--4d07fe6327.md) · [HTMLElement: change event](Web-API-HTMLElement-change_event--3e16bb6ca6.md) · [Response](Web-API-Response--3be930f95e.md) · [Service Worker API](Web-API-Service_Worker_API--dd1581f80f.md) · [`<select>` HTML select element](../web-html/Web-HTML-Reference-Elements-select--5496a62684.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Response/bytes) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/response/bytes/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/response/bytes/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.Response.bytes`

## Reference text

*[worker availability: see upstream page]*

The **`bytes()`** method of the [Response](Web-API-Response--3be930f95e.md) interface takes a [Response](Web-API-Response--3be930f95e.md) stream and reads it to completion.
It returns a promise that resolves with a [Uint8Array](../web-javascript/Web-JavaScript-Reference-Global_Objects-Uint8Array--6959d0332a.md).

## Syntax

```js-nolint
bytes()
```

### Parameters

None.

### Return value

A promise that resolves with a [Uint8Array](../web-javascript/Web-JavaScript-Reference-Global_Objects-Uint8Array--6959d0332a.md).

### Exceptions

- `AbortError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : The request was [aborted](Web-API-Fetch_API-Using_Fetch--4d07fe6327.md).
- [TypeError](../web-javascript/Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md)
  - : Thrown for one of the following reasons:
    - The response body is [disturbed or locked](Web-API-Fetch_API-Using_Fetch--4d07fe6327.md).
    - There was an error decoding the body content (for example, because the [Content-Encoding](../web-http/Web-HTTP-Reference-Headers-Content-Encoding--943fa9c90b.md) header is incorrect).
- [RangeError](../web-javascript/Web-JavaScript-Reference-Global_Objects-RangeError--e552f82174.md)
  - : Thrown if there is a problem creating the associated `ArrayBuffer` (for example, if the data size is too large).

## Examples

### Fetching and decoding a file

The code below shows how you might fetch a text file, return the body as a [Uint8Array](../web-javascript/Web-JavaScript-Reference-Global_Objects-Uint8Array--6959d0332a.md), and then decode this into a string.

```js
const response = await fetch("https://www.example.com/textfile.txt");
const textFile = await response.bytes();
const string = new TextDecoder().decode(textFile);
console.log(string);
```

### Getting an image file signature

This example demonstrates how you can use `bytes()` to read the signature bytes of a number of image files, and identify the type.

#### HTML

First we define a [select](../web-html/Web-HTML-Reference-Elements-select--5496a62684.md) element for choosing the file type, with corresponding values that indicate the specific file on WikiMedia commons to fetch.

```html
<label for="file-select">Choose a file:</label>

<select name="Files" id="file-select">
  <option value="">--Select an image type--</option>
  <option
    value="https://upload.wikimedia.org/wikipedia/commons/7/70/Example.png">
    PNG
  </option>
  <option
    value="https://upload.wikimedia.org/wikipedia/commons/a/a9/Example.jpg">
    JPG
  </option>
  <option
    value="https://upload.wikimedia.org/wikipedia/commons/8/8f/Example.gif">
    GIF89a
  </option>
</select>
```

```html hidden
<pre id="log"></pre>
```

```css hidden
#log {
  height: 100px;
  overflow: scroll;
  padding: 0.5rem;
  border: 1px solid black;
}
```

#### JavaScript

```js hidden
const logElement = document.querySelector("#log");
function log(text) {
  logElement.innerText = `${logElement.innerText}${text}\n`;
  logElement.scrollTop = logElement.scrollHeight;
}
```

The code first checks if the `bytes()` method is supported.
If the method is supported it adds an event handler for the [`change` event](Web-API-HTMLElement-change_event--3e16bb6ca6.md) on the `<select>` element.
When the value changes, it passes the value of the selection (a URL for an image file) to the `checkSignature()` method defined below.
If the method is not supported it logs this information.

```js
if ("bytes" in Response.prototype) {
  const selectFileElement = document.getElementById("file-select");
  selectFileElement.addEventListener("change", async (event) => {
    try {
      await checkSignature(event.target.value);
    } catch (e) {
      log(e);
    }
  });
} else {
  log("Response.bytes() not supported");
}
```

The `checkSignature()` method is defined below.
This fetches a file at the given `url`, and uses `response.bytes()` to get its contents as a byte array.
The initial bytes are then compared to the initial signature bytes of a number of common file types.
The file name and the file type are then logged.

```js
async function checkSignature(url) {
  if (url === "") return;
  log(`File: ${url}`);
  const response = await fetch(url);
  const image = await response.bytes();

  // File signatures from: https://en.wikipedia.org/wiki/List_of_file_signatures
  const jpgSignature = [0xff, 0xd8, 0xff, 0xe0];
  const pngSignature = [0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a];
  const gif89aSignature = [0x47, 0x49, 0x46, 0x38, 0x39, 0x61];

  if (
    image
      .slice(0, jpgSignature.length)
      .every((byte, index) => byte === jpgSignature[index])
  ) {
    log(`JPG signature: FF D8 FF E0`);
  } else if (
    image
      .slice(0, pngSignature.length)
      .every((byte, index) => byte === pngSignature[index])
  ) {
    log(`PNG signature: 89 50 4E 47 0D 0A 1A 0A`);
  } else if (
    image
      .slice(0, gif89aSignature.length)
      .every((byte, index) => byte === gif89aSignature[index])
  ) {
    log(`GIF (GIF89a) signature: 47 49 46 38 39 61`);
  } else {
    log("Unknown format");
  }
}
```

#### Result

Choose an image type using the selection list.
The log should then display the file name, along with the file type that was determined from the file's signature.

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Response/bytes)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Response/bytes)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Response/bytes)

## See also

- [ServiceWorker API](Web-API-Service_Worker_API--dd1581f80f.md)
- [HTTP access control (CORS)](../web-http/Web-HTTP-Guides-CORS--171fb169f5.md)
- [HTTP](../web-http/Web-HTTP--b32a60486b.md)
