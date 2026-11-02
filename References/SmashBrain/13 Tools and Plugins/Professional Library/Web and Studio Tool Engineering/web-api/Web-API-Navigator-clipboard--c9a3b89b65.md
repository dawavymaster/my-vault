---
title: 'MDN — Navigator: clipboard property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Navigator/clipboard
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: a7af63aa91131bc62d0f9b57608ba1a68c40036355f0019a9926a7bc74b0d300
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 162
---

# MDN — Navigator: clipboard property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Clipboard](Web-API-Clipboard--b0456f7876.md) · [Clipboard: readText() method](Web-API-Clipboard-readText--9610ab128f.md) · [Clipboard API](Web-API-Clipboard_API--12be9dc917.md) · [Navigator](Web-API-Navigator--b2cd0cceb8.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Navigator/clipboard) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/navigator/clipboard/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/navigator/clipboard/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.Navigator.clipboard`

## Reference text

*[secure context required]*

The **`clipboard`** read-only property of the [Navigator](Web-API-Navigator--b2cd0cceb8.md) interface returns a [Clipboard](Web-API-Clipboard--b0456f7876.md) object used to read and write the clipboard's contents.

This is the entry point to the [Clipboard API](Web-API-Clipboard_API--12be9dc917.md), which can be used to implement cut, copy, and paste features within a web application.

## Value

The [Clipboard](Web-API-Clipboard--b0456f7876.md) object used to access the system clipboard.

## Examples

The following code uses `navigator.clipboard` to access the system clipboard in order to read text contents from the clipboard.

```js
navigator.clipboard
  .readText()
  .then(
    (clipText) => (document.querySelector(".clip-text").innerText = clipText),
  );
```

This snippet replaces the contents of the element whose class is `"clip-text"` with the text contents of the clipboard.
Perhaps this code is being used in a browser extension that displays the current clipboard contents, automatically updating periodically or when specific events fire.

If the clipboard is empty or doesn't contain text, the `"clip-text"` element's contents are cleared.
This happens because [readText()](Web-API-Clipboard-readText--9610ab128f.md) returns an empty string if the clipboard is empty or doesn't contain text.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Navigator/clipboard)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Navigator/clipboard)
