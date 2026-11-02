---
title: 'MDN — ClipboardItem: supports() static method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/ClipboardItem/supports_static
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 34a56e1a0d71f0e12bc57f91eca9655fd975ee46d415273a084c37e8ece5a984
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 224
---

# MDN — ClipboardItem: supports() static method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Blob](Web-API-Blob--ebae84163e.md) · [Clipboard: write() method](Web-API-Clipboard-write--e170f25d91.md) · [ClipboardItem](Web-API-ClipboardItem--f7d2b6517a.md) · [Clipboard API](Web-API-Clipboard_API--12be9dc917.md) · [try...catch](../web-javascript/Web-JavaScript-Reference-Statements-try-catch--146f024942.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/ClipboardItem/supports_static) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/clipboarditem/supports_static/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/clipboarditem/supports_static/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-static-method`
- browser-compat: `api.ClipboardItem.supports_static`

## Reference text

*[secure context required]*

The **`supports()`** static method of the [ClipboardItem](Web-API-ClipboardItem--f7d2b6517a.md) interface returns `true` if the given [MIME type](https://developer.mozilla.org/en-US/docs/Glossary/MIME%20type) is supported by the clipboard, and `false` otherwise.

Note that the [Clipboard API](Web-API-Clipboard_API--12be9dc917.md) mandates support for plain text, HTML and PNG files.
The `supports()` method will always return `true` for these MIME types, so testing them is unnecessary.

## Syntax

```js-nolint
supports(type)
```

### Parameters

- `type`
  - : A string indicating the [MIME type](https://developer.mozilla.org/en-US/docs/Glossary/MIME%20type) to test.

    These MIME types are always supported:
    - `text/plain`
    - `text/html`
    - `image/png`

    These MIME types may be supported:
    - `image/svg+xml`
    - Custom MIME-type formats starting with `"web "`.
      The custom type (without the `"web "` prefix), must have the correct formatting for a MIME type.

### Return value

`true` if the given [MIME type](https://developer.mozilla.org/en-US/docs/Glossary/MIME%20type) is supported by the clipboard, `false` otherwise.

## Examples

### Writing an image to the clipboard

The following example fetches an SVG image, represents it as a [Blob](Web-API-Blob--ebae84163e.md), and then writes it to the clipboard.

We use `supports()` to check whether the `"image/svg+xml"` MIME type is supported by the clipboard before fetching the image and writing it using [clipboard.write()](Web-API-Clipboard-write--e170f25d91.md).
We also wrap the whole function body in a [`try...catch`](../web-javascript/Web-JavaScript-Reference-Statements-try-catch--146f024942.md) statement to catch any other errors, such as `ClipboardItem` itself not being supported.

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
      console.log("Fetched image copied to clipboard.");
    } else {
      console.log("SVG image not supported by clipboard");
    }
  } catch (err) {
    console.error(err.name, err.message);
  }
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/ClipboardItem/supports_static)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/ClipboardItem/supports_static)

## See also

- [Clipboard API](Web-API-Clipboard_API--12be9dc917.md)
- [Image support for Async Clipboard article](https://web.dev/articles/async-clipboard)
