---
title: MDN — Clipboard
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Clipboard
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 781a8e4a4c8aa635a794cc53f4deb3938711e39ceb95048a62c15a6255497f9c
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 257
---

# MDN — Clipboard

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Clipboard: clipboardchange event](Web-API-Clipboard-clipboardchange_event--7fde174ea8.md) · [Clipboard: read() method](Web-API-Clipboard-read--ccc6b05809.md) · [Clipboard: readText() method](Web-API-Clipboard-readText--9610ab128f.md) · [Clipboard: write() method](Web-API-Clipboard-write--e170f25d91.md) · [ClipboardItem](Web-API-ClipboardItem--f7d2b6517a.md) · [Clipboard API](Web-API-Clipboard_API--12be9dc917.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Clipboard) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/clipboard/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/clipboard/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.Clipboard`

## Reference text

*[secure context required]*

The **`Clipboard`** interface of the [Clipboard API](Web-API-Clipboard_API--12be9dc917.md) provides read and write access to the contents of the system clipboard.
This allows a web application to implement cut, copy, and paste features.

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Clipboard)

The system clipboard is exposed through the global [Navigator.clipboard](Web-API-Navigator-clipboard--c9a3b89b65.md) property.

All of the Clipboard API methods operate asynchronously; they return a [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) which is resolved once the clipboard access has been completed.
The promise is rejected if clipboard access is denied.

All the methods require a [secure context](../web-security/Web-Security-Defenses-Secure_Contexts--e2300c7b1e.md).
Additional requirements for using the API are discussed in the [Security consideration](Web-API-Clipboard_API--12be9dc917.md) section of the API overview topic.

## Instance methods

_`Clipboard` is based on the [EventTarget](Web-API-EventTarget--2559768534.md) interface, and includes its methods._

- [read()](Web-API-Clipboard-read--ccc6b05809.md)
  - : Reads the items on the system clipboard, returning a [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that is fulfilled when the operation completes.
    Each item is a [ClipboardItem](Web-API-ClipboardItem--f7d2b6517a.md) that can contain several representations of the copied data, such as versions in HTML and text.
- [readText()](Web-API-Clipboard-readText--9610ab128f.md)
  - : Requests text from the system clipboard, returning a [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that is fulfilled with a string containing the clipboard's text once it's available.
- [write()](Web-API-Clipboard-write--e170f25d91.md)
  - : Writes one or more [ClipboardItem](Web-API-ClipboardItem--f7d2b6517a.md) objects to the system clipboard, returning a [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that is fulfilled when the operation completes.
- [writeText()](https://developer.mozilla.org/en-US/docs/Web/API/Clipboard/writeText)
  - : Writes text to the system clipboard, returning a [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that is resolved once the text is fully copied into the clipboard.

## Events

- [clipboardchange](Web-API-Clipboard-clipboardchange_event--7fde174ea8.md) *[experimental]*
  - : Fired when the system clipboard contents are changed in any way, for example via a system copy command, or via an API method such as [Clipboard.writeText()](https://developer.mozilla.org/en-US/docs/Web/API/Clipboard/writeText).

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Clipboard)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Clipboard)

## See also

- [Document.execCommand()](https://developer.mozilla.org/en-US/docs/Web/API/Document/execCommand)
