---
title: 'MDN — HTMLDialogElement: closedBy property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/HTMLDialogElement/closedBy
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: a77942ad750af1232b4819db8260a29d8cc0f069d8d7aeb2b86939e2a6f8bd58
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 158
---

# MDN — HTMLDialogElement: closedBy property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [HTMLDialogElement](Web-API-HTMLDialogElement--b27fec6919.md) · [`<dialog>` HTML dialog element](../web-html/Web-HTML-Reference-Elements-dialog--decf8a60a2.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/HTMLDialogElement/closedBy) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmldialogelement/closedby/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmldialogelement/closedby/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.HTMLDialogElement.closedBy`

## Reference text

The **`closedBy`** property of the
[HTMLDialogElement](Web-API-HTMLDialogElement--b27fec6919.md) interface indicates the types of user actions that can be used to close the associated [dialog](../web-html/Web-HTML-Reference-Elements-dialog--decf8a60a2.md) element. It sets or returns the dialog's [`closedby`](../web-html/Web-HTML-Reference-Elements-dialog--decf8a60a2.md) attribute value.

## Value

A string; possible values are:

- `any`
  - : The dialog can be dismissed with a light dismiss user action, a platform-specific user action, or a developer-specified mechanism.
- `closerequest`
  - : The dialog can be dismissed with a platform-specific user action or a developer-specified mechanism.
- `none`
  - : The dialog can only be dismissed with a developer-specified mechanism.

### Default behavior

If the `closedby` attribute is absent or invalid, it falls back to the **Auto** state. In the **Auto** state:

- when the `<dialog>` is opened with `showModal()`, it behaves as if: `closedby="closerequest"`
- when the `<dialog>` is opened by any other means, it behaves as if: `closedby="none"`

## Examples

### Basic `closedBy` usage

```html
<dialog closedby="any">
  <p>
    Closable using the <kbd>Esc</kbd> key, or by clicking outside the dialog
    ("light dismiss").
  </p>
</dialog>
```

```html hidden
<pre id="log"></pre>
<button id="open">Open modal</button>
```

```js hidden
const logElement = document.getElementById("log");
function log(text) {
  logElement.innerText = `${logElement.innerText}${text}\n`;
  logElement.scrollTop = logElement.scrollHeight;
}
const button = document.getElementById("open");
button.addEventListener("click", () => {
  const dialog = document.querySelector("dialog");
  dialog.showModal();
});
```

```js
const dialog = document.querySelector("dialog");
log(`closedBy: ${dialog.closedBy}`);
```

### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLDialogElement/closedBy)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLDialogElement/closedBy)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLDialogElement/closedBy)

## See also

- HTML [dialog](../web-html/Web-HTML-Reference-Elements-dialog--decf8a60a2.md) element
