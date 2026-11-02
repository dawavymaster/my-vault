---
title: 'MDN — HTMLDialogElement: open property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/HTMLDialogElement/open
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: d121619bdd55b28b28c0258ecb2142feebad461320cbaec7ef6388acd2daeba5
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 255
---

# MDN — HTMLDialogElement: open property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [HTMLDialogElement](Web-API-HTMLDialogElement--b27fec6919.md) · [HTMLDialogElement: requestClose() method](Web-API-HTMLDialogElement-requestClose--544ab169f2.md) · [HTMLDialogElement: showModal() method](Web-API-HTMLDialogElement-showModal--120b4d756c.md) · [`<dialog>` HTML dialog element](../web-html/Web-HTML-Reference-Elements-dialog--decf8a60a2.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/HTMLDialogElement/open) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmldialogelement/open/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmldialogelement/open/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.HTMLDialogElement.open`

## Reference text

The **`open`** property of the
[HTMLDialogElement](Web-API-HTMLDialogElement--b27fec6919.md) interface is a boolean value reflecting the
[`open`](../web-html/Web-HTML-Reference-Elements-dialog--decf8a60a2.md) HTML attribute, indicating whether the [dialog](../web-html/Web-HTML-Reference-Elements-dialog--decf8a60a2.md) is
available for interaction.

## Value

A boolean value representing the state of the [`open`](../web-html/Web-HTML-Reference-Elements-dialog--decf8a60a2.md) HTML attribute. A value of `true` means that the dialog is showing, while `false` means it's not showing.

> [!WARNING]
> While the `open` property is technically not read-only and can be set directly, doing so is strongly discouraged by [the HTML specification](https://html.spec.whatwg.org/multipage/interactive-elements.html#note-dialog-remove-open-attribute), as it can break normal dialog interactions in unexpected ways.
> For example, the [`close`](https://developer.mozilla.org/en-US/docs/Web/API/HTMLDialogElement/close_event) event won't fire when programmatically setting `open` to `false`, and subsequent calls to the [`close()`](https://developer.mozilla.org/en-US/docs/Web/API/HTMLDialogElement/close) and [`requestClose()`](Web-API-HTMLDialogElement-requestClose--544ab169f2.md) methods will have no effect.
> Instead, it's better to use methods such as [`show()`](https://developer.mozilla.org/en-US/docs/Web/API/HTMLDialogElement/show), [`showModal()`](Web-API-HTMLDialogElement-showModal--120b4d756c.md), `close()`, and `requestClose()` to change the value of the `open` attribute.

## Examples

### Opening a dialog

The following example shows a simple button that, when clicked, opens a [dialog](../web-html/Web-HTML-Reference-Elements-dialog--decf8a60a2.md) containing a form via the `showModal()` method.
From there you can click the _Cancel_ button to close the dialog (via the [HTMLDialogElement.close()](https://developer.mozilla.org/en-US/docs/Web/API/HTMLDialogElement/close) method), or submit the form via the submit button.

The code logs the value of `open` when the dialog state changes.

#### HTML

```html
<!-- Simple pop-up dialog box -->
<dialog id="dialog">
  <form method="dialog">
    <button type="submit">Close</button>
  </form>
</dialog>

<button id="open">Open Dialog</button>
```

```html hidden
<pre id="log"></pre>
```

```css hidden
#log {
  height: 170px;
  overflow: scroll;
  padding: 0.5rem;
  border: 1px solid black;
}
```

#### JavaScript

```js hidden
const logElement = document.getElementById("log");
function log(text) {
  logElement.innerText = `${logElement.innerText}${text}\n`;
  logElement.scrollTop = logElement.scrollHeight;
}
```

```js
const dialog = document.getElementById("dialog");
const openButton = document.getElementById("open");

function openCheck(dialog) {
  log(dialog.open ? "Dialog: open" : "Dialog: closed");
}

openButton.addEventListener("click", () => {
  dialog.showModal();
  openCheck(dialog);
});

dialog.addEventListener("close", () => {
  openCheck(dialog);
});
```

### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLDialogElement/open)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLDialogElement/open)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLDialogElement/open)

## See also

- HTML [dialog](../web-html/Web-HTML-Reference-Elements-dialog--decf8a60a2.md) element
