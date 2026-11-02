---
title: 'MDN — ClipboardItem: ClipboardItem() constructor'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/ClipboardItem/ClipboardItem
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 64f9e968a7a2b69c68c0a0cb013c6952a39f6058623763503aba2e4c599b8bed
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 357
---

# MDN — ClipboardItem: ClipboardItem() constructor

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Blob](Web-API-Blob--ebae84163e.md) · [Clipboard](Web-API-Clipboard--b0456f7876.md) · [Clipboard: read() method](Web-API-Clipboard-read--ccc6b05809.md) · [Clipboard: readText() method](Web-API-Clipboard-readText--9610ab128f.md) · [Clipboard: write() method](Web-API-Clipboard-write--e170f25d91.md) · [ClipboardItem](Web-API-ClipboardItem--f7d2b6517a.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/ClipboardItem/ClipboardItem) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/clipboarditem/clipboarditem/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/clipboarditem/clipboarditem/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-constructor`
- browser-compat: `api.ClipboardItem.ClipboardItem`

## Reference text

*[secure context required]*

The **`ClipboardItem()`** constructor creates a new [ClipboardItem](Web-API-ClipboardItem--f7d2b6517a.md) object, which represents data to be stored or retrieved via the [Clipboard API](Web-API-Clipboard_API--12be9dc917.md) [clipboard.write()](Web-API-Clipboard-write--e170f25d91.md) and [clipboard.read()](Web-API-Clipboard-read--ccc6b05809.md) methods, respectively.

> [!NOTE]
> The `read()` and `write()` methods can be used to work with text strings and arbitrary data items represented by [Blob](Web-API-Blob--ebae84163e.md) instances. However, if you are solely working with text, it is more convenient to use the [Clipboard.readText()](Web-API-Clipboard-readText--9610ab128f.md) and [Clipboard.writeText()](https://developer.mozilla.org/en-US/docs/Web/API/Clipboard/writeText) methods.

> [!NOTE]
> Image format support varies by browser. See the [browser compatibility table](Web-API-Clipboard--b0456f7876.md) for the `Clipboard` interface.

## Syntax

```js-nolint
new ClipboardItem(data)
new ClipboardItem(data, options)
```

### Parameters

- `data`
  - : An [Object](../web-javascript/Web-JavaScript-Reference-Global_Objects-Object--55db2b39ff.md) with one or more properties, each representing a different format of the same clipboard entry.
    The key of each property is a [MIME type](https://developer.mozilla.org/en-US/docs/Glossary/MIME%20type), such as `"text/plain"` or `"text/html"`, and its value is the data for that format.

    Each value can be represented as one of the following:
    - a [Blob](Web-API-Blob--ebae84163e.md)
    - a string
    - a [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that resolves to either a `Blob` or string.
- `options` *[optional]*
  - : An object with the following properties:
    - `presentationStyle` *[optional]*
      - : One of the three strings: `unspecified`, `inline` or `attachment`.
        The default is `unspecified`.

        `inline` signifies to apps that receive the paste that the `ClipboardItem` should be inserted inline at the point of paste. `attachment` signifies to apps that receive the paste that the `ClipboardItem` should be added as an attachment. `unspecified` doesn't signify any information to apps that receive the paste.

## Examples

The following example requests a PNG image using [fetch()](Web-API-Window-fetch--920006feb5.md) and uses it, via the [Response.blob()](Web-API-Response-blob--ed4032fdfe.md) method, to create a new [ClipboardItem](Web-API-ClipboardItem--f7d2b6517a.md).
This item is then written to the clipboard, using the [Clipboard.write()](Web-API-Clipboard-write--e170f25d91.md) method.

For an example that writes and reads back several MIME-type representations in one `ClipboardItem`, see [Reading multiple formats from the clipboard](Web-API-Clipboard-read--ccc6b05809.md).

> [!NOTE]
> [Clipboard.write()](Web-API-Clipboard-write--e170f25d91.md) takes an array of `ClipboardItem` objects, but if the underlying OS doesn't support writing multiple items, only the first item will be written.
> Some browser versions throw an exception if more than one item is passed in the array (see [Browser compatibility](Web-API-Clipboard-write--e170f25d91.md) in `Clipboard.write()`).

```js
async function writeClipImg() {
  try {
    if (ClipboardItem.supports("image/png")) {
      const imgURL = "/my-image.png";
      const data = await fetch(imgURL);
      const blob = await data.blob();
      await navigator.clipboard.write([
        new ClipboardItem({
          [blob.type]: blob,
        }),
      ]);
      console.log("Fetched image copied.");
    } else {
      console.log("image png is not supported");
    }
  } catch (err) {
    console.error(err.name, err.message);
  }
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/ClipboardItem/ClipboardItem)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/ClipboardItem/ClipboardItem)

## See also

- [Clipboard API](Web-API-Clipboard_API--12be9dc917.md)
- [Image support for Async Clipboard article](https://web.dev/articles/async-clipboard)
