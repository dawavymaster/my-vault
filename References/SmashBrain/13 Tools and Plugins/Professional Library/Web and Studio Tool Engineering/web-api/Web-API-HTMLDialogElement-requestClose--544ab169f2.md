---
title: 'MDN — HTMLDialogElement: requestClose() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/HTMLDialogElement/requestClose
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 483bad58a7018a1588a89677f0cddd36d562318727f4bc0cec5f9645915a2082
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 159
---

# MDN — HTMLDialogElement: requestClose() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Event: preventDefault() method](Web-API-Event-preventDefault--09dc14c50e.md) · [HTMLDialogElement](Web-API-HTMLDialogElement--b27fec6919.md) · [HTMLDialogElement: cancel event](Web-API-HTMLDialogElement-cancel_event--2e81d4d981.md) · [HTMLDialogElement: returnValue property](Web-API-HTMLDialogElement-returnValue--254eabb8b0.md) · [HTMLDialogElement: showModal() method](Web-API-HTMLDialogElement-showModal--120b4d756c.md) · [`<dialog>` HTML dialog element](../web-html/Web-HTML-Reference-Elements-dialog--decf8a60a2.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/HTMLDialogElement/requestClose) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmldialogelement/requestclose/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmldialogelement/requestclose/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.HTMLDialogElement.requestClose`

## Reference text

The **`requestClose()`** method of the [HTMLDialogElement](Web-API-HTMLDialogElement--b27fec6919.md) interface requests to close the [dialog](../web-html/Web-HTML-Reference-Elements-dialog--decf8a60a2.md).
An optional string may be passed as an argument, updating the [returnValue](Web-API-HTMLDialogElement-returnValue--254eabb8b0.md) of the dialog.

This method differs from [close()](https://developer.mozilla.org/en-US/docs/Web/API/HTMLDialogElement/close) in that it fires a [cancel](Web-API-HTMLDialogElement-cancel_event--2e81d4d981.md) event before firing the [close](https://developer.mozilla.org/en-US/docs/Web/API/HTMLDialogElement/close_event) event.
Authors can call [Event.preventDefault()](Web-API-Event-preventDefault--09dc14c50e.md) in the handler for the [cancel](Web-API-HTMLDialogElement-cancel_event--2e81d4d981.md) event to prevent the dialog from closing.

This method exposes the same behavior as the dialog's internal close watcher.

## Syntax

```js-nolint
requestClose()
requestClose(returnValue)
```

### Parameters

- `returnValue` *[optional]*
  - : A string representing an updated value for the [HTMLDialogElement.returnValue](Web-API-HTMLDialogElement-returnValue--254eabb8b0.md) of the dialog.

### Return value

None ([undefined](../web-javascript/Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md)).

## Examples

### Using `requestClose()`

The following example shows a button that, when clicked, opens a [dialog](../web-html/Web-HTML-Reference-Elements-dialog--decf8a60a2.md) using the [showModal()](Web-API-HTMLDialogElement-showModal--120b4d756c.md) method.
From there you can click the either _Close_ button to call the `requestClose()` method and close the dialog.

The _Close_ button closes the dialog without a [returnValue](Web-API-HTMLDialogElement-returnValue--254eabb8b0.md), while the _Close w/ return value_ button closes the dialog with a [returnValue](Web-API-HTMLDialogElement-returnValue--254eabb8b0.md).

Preventing the dialog from closing is demonstrated with a checkbox.

#### HTML

```html
<dialog id="dialog">
  <div>
    <label><input type="checkbox" id="prevent-close" /> Cancel close</label>
  </div>
  <button type="button" id="close">Close</button>
  <button type="button" id="close-w-value">Close w/ return value</button>
</dialog>

<button id="open">Open dialog</button>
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
const closeButton = document.getElementById("close");
const closeWithValueButton = document.getElementById("close-w-value");
const preventCloseInput = document.getElementById("prevent-close");

// Open button opens a modal dialog
openButton.addEventListener("click", () => {
  // Reset the return value
  dialog.returnValue = "";
  // Show the dialog
  dialog.showModal();
});

// Close button closes the dialog box
closeButton.addEventListener("click", () => {
  dialog.requestClose();
});

// Close button closes the dialog box with a return value
closeWithValueButton.addEventListener("click", () => {
  dialog.requestClose("some value");
});

// Fired when requestClose() is called
// Prevent the dialog from closing by calling event.preventDefault()
dialog.addEventListener("cancel", (event) => {
  if (preventCloseInput.checked) {
    log("Dialog close canceled");
    event.preventDefault();
  }
});

// cancel event is not prevented, dialog will close
dialog.addEventListener("close", () => {
  log(`Dialog closed. Return value: "${dialog.returnValue}"`);
});
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLDialogElement/requestClose)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLDialogElement/requestClose)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLDialogElement/requestClose)

## See also

- HTML [dialog](../web-html/Web-HTML-Reference-Elements-dialog--decf8a60a2.md) element
- The [cancel](Web-API-HTMLDialogElement-cancel_event--2e81d4d981.md) event
