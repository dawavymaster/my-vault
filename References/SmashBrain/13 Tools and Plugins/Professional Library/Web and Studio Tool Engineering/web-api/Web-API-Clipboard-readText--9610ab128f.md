---
title: 'MDN — Clipboard: readText() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Clipboard/readText
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: d4bce8de0108bd0c20cb2b5c6d776d3ad4ca4de1bd80fc42699e8ebc3d2e205a
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 209
---

# MDN — Clipboard: readText() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Clipboard](Web-API-Clipboard--b0456f7876.md) · [Clipboard: read() method](Web-API-Clipboard-read--ccc6b05809.md) · [Clipboard: write() method](Web-API-Clipboard-write--e170f25d91.md) · [Clipboard API](Web-API-Clipboard_API--12be9dc917.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Clipboard/readText) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/clipboard/readtext/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/clipboard/readtext/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.Clipboard.readText`

## Reference text

*[secure context required]*

The **`readText()`** method of the [Clipboard](Web-API-Clipboard--b0456f7876.md) interface returns a [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) which fulfills with a copy of the textual contents of the system clipboard.

> [!NOTE]
> To read non-text contents from the clipboard, use the [read()](Web-API-Clipboard-read--ccc6b05809.md) method instead.
> You can write text to the clipboard using [writeText()](https://developer.mozilla.org/en-US/docs/Web/API/Clipboard/writeText).

## Syntax

```js-nolint
readText()
```

### Parameters

None.

### Return value

A [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that resolves with a string containing the textual contents of the clipboard.

Returns an empty string if the clipboard is empty, does not contain text, or does not include a textual representation among the objects representing the clipboard's contents.

### Exceptions

- `NotAllowedError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if the access to read the clipboard is not allowed.
- `NotFoundError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if the clipboard indicates that it contains data that can be represented as a text but is unable to provide a textual representation.

## Security considerations

Reading from the clipboard can only be done in a [secure context](../web-security/Web-Security-Defenses-Secure_Contexts--e2300c7b1e.md).

Additional security requirements are covered in the [Security consideration](Web-API-Clipboard_API--12be9dc917.md) section of the API overview topic.

## Examples

This example retrieves the textual contents of the clipboard and inserts the returned text into a selected element's contents.

```js
const destination = document.getElementById("outbox");
destinationImage.addEventListener("click", () => {
  navigator.clipboard
    .readText()
    .then((clipText) => (destination.innerText = clipText));
});
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Clipboard/readText)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Clipboard/readText)

## See also

- [Clipboard API](Web-API-Clipboard_API--12be9dc917.md)
- [Image support for Async Clipboard article](https://web.dev/articles/async-clipboard)
- [Clipboard.read()](Web-API-Clipboard-read--ccc6b05809.md)
- [Clipboard.writeText()](https://developer.mozilla.org/en-US/docs/Web/API/Clipboard/writeText)
- [Clipboard.write()](Web-API-Clipboard-write--e170f25d91.md)
