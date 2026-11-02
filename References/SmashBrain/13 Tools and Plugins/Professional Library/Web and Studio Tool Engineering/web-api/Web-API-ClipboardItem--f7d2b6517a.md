---
title: MDN — ClipboardItem
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/ClipboardItem
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: e21540796161cf264cb173da4381b1a73fd35e57ce26080cfcd25d2b5ef68855
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 506
---

# MDN — ClipboardItem

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Blob](Web-API-Blob--ebae84163e.md) · [Clipboard: read() method](Web-API-Clipboard-read--ccc6b05809.md) · [Clipboard: readText() method](Web-API-Clipboard-readText--9610ab128f.md) · [Clipboard: write() method](Web-API-Clipboard-write--e170f25d91.md) · [ClipboardItem: ClipboardItem() constructor](Web-API-ClipboardItem-ClipboardItem--8118251204.md) · [ClipboardItem: supports() static method](Web-API-ClipboardItem-supports_static--d401220f2b.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/ClipboardItem) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/clipboarditem/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/clipboarditem/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.ClipboardItem`

## Reference text

*[secure context required]*

The **`ClipboardItem`** interface of the [Clipboard API](Web-API-Clipboard_API--12be9dc917.md) represents a single item of data copied to, or read from, the clipboard, used with [Clipboard.write()](Web-API-Clipboard-write--e170f25d91.md) and [Clipboard.read()](Web-API-Clipboard-read--ccc6b05809.md) respectively.

> [!NOTE]
> The `read()` and `write()` methods can be used to work with text strings and arbitrary data items represented by [Blob](Web-API-Blob--ebae84163e.md) instances. However, if you are solely working with text, it is more convenient to use the [Clipboard.readText()](Web-API-Clipboard-readText--9610ab128f.md) and [Clipboard.writeText()](https://developer.mozilla.org/en-US/docs/Web/API/Clipboard/writeText) methods.

## Constructor

- [ClipboardItem()](Web-API-ClipboardItem-ClipboardItem--8118251204.md)
  - : Creates a new **`ClipboardItem`** object, with one or more [MIME types](https://developer.mozilla.org/en-US/docs/Glossary/MIME%20type) as keys and their corresponding data as values.

## Instance properties

- [types](https://developer.mozilla.org/en-US/docs/Web/API/ClipboardItem/types) *[read-only]*
  - : Returns an [Array](../web-javascript/Web-JavaScript-Reference-Global_Objects-Array--7d63b9ddc6.md) of [MIME types](https://developer.mozilla.org/en-US/docs/Glossary/MIME%20type), one for each representation of the data in the `ClipboardItem`.
- [presentationStyle](https://developer.mozilla.org/en-US/docs/Web/API/ClipboardItem/presentationStyle) *[read-only]*
  - : Returns one of the following: `"unspecified"`, `"inline"` or `"attachment"`.

## Static methods

- [ClipboardItem.supports()](Web-API-ClipboardItem-supports_static--d401220f2b.md)
  - : Checks whether a given [MIME type](https://developer.mozilla.org/en-US/docs/Glossary/MIME%20type) is supported by the clipboard. This enables a website to detect whether a MIME type is supported before attempting to write data.

## Instance methods

- [getType()](https://developer.mozilla.org/en-US/docs/Web/API/ClipboardItem/getType)
  - : Returns a [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that resolves with a [Blob](Web-API-Blob--ebae84163e.md) of the requested [MIME type](https://developer.mozilla.org/en-US/docs/Glossary/MIME%20type), or an error if the MIME type is not found.

## Description

A single `ClipboardItem` can hold several representations of that data at once, each identified by a different [MIME type](https://developer.mozilla.org/en-US/docs/Glossary/MIME%20type) — for example, some copied rich text might be stored as both `text/html` and `text/plain`.

When you construct a `ClipboardItem`, you provide these representations as MIME-type-keyed properties of a single object; see [ClipboardItem()](Web-API-ClipboardItem-ClipboardItem--8118251204.md) for details.

When you read a `ClipboardItem`, you can find its available formats in [types](https://developer.mozilla.org/en-US/docs/Web/API/ClipboardItem/types), and retrieve each one individually with [getType()](https://developer.mozilla.org/en-US/docs/Web/API/ClipboardItem/getType).

## Examples

### Writing text to the clipboard

In this example we first define two constants containing references to a [p](../web-html/Web-HTML-Reference-Elements-p--efd25df974.md) element containing some text and a [button](../web-html/Web-HTML-Reference-Elements-button--7f37a65258.md) element.

Next, we define a function called `copyToClipboard()`. This starts off by storing a `"text/plain"` MIME type in a constant, then creating an object called `clipboardItemData` that contains one property with a key equal to the MIME type and a value of the text we want to copy to the clipboard (the content of the `<p>` element, in this case). Because we are working with text, we can pass it in directly rather than having to create a [Blob](Web-API-Blob--ebae84163e.md).

We construct a new `ClipboardItem` object using the [ClipboardItem()](Web-API-ClipboardItem-ClipboardItem--8118251204.md) constructor, and pass it into the [Clipboard.write()](Web-API-Clipboard-write--e170f25d91.md) method to copy the text to the clipboard.

Finally, we add an event listener to the `<button>` so that it runs the function when pressed.

```js
const textSource = document.querySelector("p");
const copyBtn = document.querySelector("button");

async function copyToClipboard() {
  const type = "text/plain";
  const clipboardItemData = {
    [type]: textSource.textContent,
  };
  const clipboardItem = new ClipboardItem(clipboardItemData);
  await navigator.clipboard.write([clipboardItem]);
}

copyBtn.addEventListener("click", copyToClipboard);
```

### Writing an image to the clipboard

Here we use [supports()](Web-API-ClipboardItem-supports_static--d401220f2b.md) to check whether the `image/svg+xml` MIME data type is supported.
If it is, we fetch an SVG image with the [Fetch API](Web-API-Fetch_API--d5bc7c93f8.md), and then read it into a [Blob](Web-API-Blob--ebae84163e.md), which we can use to create a `ClipboardItem` that is written to the clipboard.

```js
async function writeClipImg() {
  try {
    if (ClipboardItem.supports("image/svg+xml")) {
      const imgURL = "/my-image.svg";
      const data = await fetch(imgURL);
      const blob = await data.blob();
      await navigator.clipboard.write([
        new ClipboardItem({
          [blob.type]: blob,
        }),
      ]);
      console.log("Fetched image copied.");
    } else {
      console.log("SVG images are not supported by the clipboard.");
    }
  } catch (err) {
    console.error(err.name, err.message);
  }
}
```

### Reading from the clipboard

Here we're returning all items on the clipboard via the [clipboard.read()](Web-API-Clipboard-read--ccc6b05809.md) method.
We then use the [ClipboardItem.types](https://developer.mozilla.org/en-US/docs/Web/API/ClipboardItem/types) property to set the [getType()](https://developer.mozilla.org/en-US/docs/Web/API/ClipboardItem/getType) parameter and return the corresponding blob object.

Each `clipboardItem` here may itself list several MIME types in `types`, since a single clipboard entry can carry multiple format representations at once.

```js
async function getClipboardContents() {
  try {
    const clipboardItems = await navigator.clipboard.read();

    for (const clipboardItem of clipboardItems) {
      const formats = {};
      for (const type of clipboardItem.types) {
        formats[type] = await clipboardItem.getType(type);
      }
      console.log(formats); // e.g. { "text/html": Blob, "text/plain": Blob }
    }
  } catch (err) {
    console.error(err.name, err.message);
  }
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/ClipboardItem)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/ClipboardItem)

## See also

- [Clipboard.read()](Web-API-Clipboard-read--ccc6b05809.md)
- [Clipboard.write()](Web-API-Clipboard-write--e170f25d91.md)
- [ClipboardChangeEvent](https://developer.mozilla.org/en-US/docs/Web/API/ClipboardChangeEvent)
- [Clipboard API](Web-API-Clipboard_API--12be9dc917.md)
- [Image support for Async Clipboard article](https://web.dev/articles/async-clipboard)
