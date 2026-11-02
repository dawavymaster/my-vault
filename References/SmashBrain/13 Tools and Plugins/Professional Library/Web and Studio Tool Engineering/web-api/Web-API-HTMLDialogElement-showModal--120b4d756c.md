---
title: 'MDN — HTMLDialogElement: showModal() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/HTMLDialogElement/showModal
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 1110a6a17594b7dfd96ea4c7f8fee9a5efb438c2922c6e1228dc401c6335a646
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 186
---

# MDN — HTMLDialogElement: showModal() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [HTMLDialogElement](Web-API-HTMLDialogElement--b27fec6919.md) · [`::backdrop` CSS pseudo-element](../web-css/Web-CSS-Reference-Selectors--backdrop--aedba70b25.md) · [`<dialog>` HTML dialog element](../web-html/Web-HTML-Reference-Elements-dialog--decf8a60a2.md) · [`inert` HTML global attribute](../web-html/Web-HTML-Reference-Global_attributes-inert--6c86944128.md) · [undefined](../web-javascript/Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/HTMLDialogElement/showModal) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmldialogelement/showmodal/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmldialogelement/showmodal/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.HTMLDialogElement.showModal`

## Reference text

The **`showModal()`** method of the [HTMLDialogElement](Web-API-HTMLDialogElement--b27fec6919.md) interface displays the dialog as a modal dialog, over the top of any other dialogs or elements that might be visible.

A modal dialog displays in the [top layer](https://developer.mozilla.org/en-US/docs/Glossary/top%20layer), along with a [::backdrop](../web-css/Web-CSS-Reference-Selectors--backdrop--aedba70b25.md) pseudo-element.
Elements inside the same document as the dialog, except the dialog and its descendants, become _inert_ (as if the [`inert`](../web-html/Web-HTML-Reference-Global_attributes-inert--6c86944128.md) attribute is specified).
Only the containing document becomes blocked; if the dialog is rendered inside an iframe, the rest of the page remains interactive.

## Syntax

```js-nolint
showModal()
```

### Parameters

None.

### Return value

None ([undefined](../web-javascript/Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md)).

### Exceptions

- `InvalidStateError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if the dialog is already open and non-modal (i.e., if the dialog has already been opened with [HTMLDialogElement.show()](https://developer.mozilla.org/en-US/docs/Web/API/HTMLDialogElement/show)).

## Examples

### Basic usage

The following example shows a simple button that, when clicked, opens a [dialog](../web-html/Web-HTML-Reference-Elements-dialog--decf8a60a2.md) using the `showModal()` method.

When the dialog is open, you cannot interact with the rest of the page, including clicking the _Click me_ button that would otherwise trigger an alert.

You can click the _Close dialog_ button to close the dialog (via the [HTMLDialogElement.close()](https://developer.mozilla.org/en-US/docs/Web/API/HTMLDialogElement/close) method).

#### HTML

```html
<dialog id="dialog">
  <button type="button" id="close">Close dialog</button>
</dialog>

<p><button id="open">Open dialog</button></p>
<p><button id="alert">Trigger alert</button></p>
```

#### JavaScript

```js
const dialog = document.getElementById("dialog");
const openButton = document.getElementById("open");
const closeButton = document.getElementById("close");
const alertButton = document.getElementById("alert");

// Open button opens a modal dialog
openButton.addEventListener("click", () => {
  dialog.showModal();
});

// Alert button triggers an alert
alertButton.addEventListener("click", () => {
  alert("you clicked me!");
});

// Close button closes the dialog box
closeButton.addEventListener("click", () => {
  dialog.close();
});
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLDialogElement/showModal)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLDialogElement/showModal)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLDialogElement/showModal)

## See also

- HTML [dialog](../web-html/Web-HTML-Reference-Elements-dialog--decf8a60a2.md) element
- [HTMLDialogElement.show()](https://developer.mozilla.org/en-US/docs/Web/API/HTMLDialogElement/show)
