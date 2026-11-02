---
title: 'MDN — HTMLDialogElement: cancel event'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/HTMLDialogElement/cancel_event
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 51957a39e23fac39d2d8884a6841f1a6739f5ad573fb02aa23255f3de3db4943
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 197
---

# MDN — HTMLDialogElement: cancel event

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Event](Web-API-Event--dafe6b375e.md) · [EventTarget: addEventListener() method](Web-API-EventTarget-addEventListener--62919e8c7d.md) · [HTMLDialogElement: requestClose() method](Web-API-HTMLDialogElement-requestClose--544ab169f2.md) · [HTMLDialogElement: showModal() method](Web-API-HTMLDialogElement-showModal--120b4d756c.md) · [`<dialog>` HTML dialog element](../web-html/Web-HTML-Reference-Elements-dialog--decf8a60a2.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/HTMLDialogElement/cancel_event) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmldialogelement/cancel_event/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmldialogelement/cancel_event/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-event`
- browser-compat: `api.HTMLDialogElement.cancel_event`

## Reference text

The **`cancel`** event fires on a [dialog](../web-html/Web-HTML-Reference-Elements-dialog--decf8a60a2.md) element when the user triggers a close request.

The `cancel` event handler can be used to override the default behavior on receiving a close request, and prevent the dialog from closing.
If the default behavior is not prevented, the dialog will close and fire a [close](https://developer.mozilla.org/en-US/docs/Web/API/HTMLDialogElement/close_event) event.

Close requests might be triggered by:

- Pressing the <kbd>Esc</kbd> key on desktop platforms
- Calling the [requestClose()](Web-API-HTMLDialogElement-requestClose--544ab169f2.md) method
- The back button on mobile platforms

This event is cancelable and does not bubble.

## Syntax

Use the event name in methods like [addEventListener()](Web-API-EventTarget-addEventListener--62919e8c7d.md), or set an event handler property.

```js-nolint
addEventListener("cancel", (event) => { })

oncancel = (event) => { }
```

## Event type

A generic [Event](Web-API-Event--dafe6b375e.md).

## Examples

### Canceling a dialog

The following example shows a button that, when clicked, opens a [dialog](../web-html/Web-HTML-Reference-Elements-dialog--decf8a60a2.md) using the [showModal()](Web-API-HTMLDialogElement-showModal--120b4d756c.md) method.

You can trigger the `cancel` event by either clicking the _Request Close_ button to close the dialog (via the [requestClose()](Web-API-HTMLDialogElement-requestClose--544ab169f2.md) method) or by pressing the <kbd>Esc</kbd> key.

Note that the `cancel` event handler logs the event and then returns, allowing the dialog to close (which in turn causes the `close` event to be emitted).
You can uncomment the line containing `event.preventDefault()` to cancel the event.

#### HTML

```html
<dialog id="dialog">
  <button type="button" id="request-close">Request Close</button>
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

#### JavaScript

```js hidden
const logElement = document.getElementById("log");
function log(text, clear = false) {
  if (clear) {
    logElement.innerText = "";
  }
  logElement.innerText = `${logElement.innerText}${text}\n`;
  logElement.scrollTop = logElement.scrollHeight;
}
```

```js
const dialog = document.getElementById("dialog");
const openButton = document.getElementById("open");
const requestCloseButton = document.getElementById("request-close");

// Open button opens a modal dialog
openButton.addEventListener("click", () => {
  log("open button click event fired", true);
  log("dialog showModal() called");
  dialog.showModal();
});

// Request close
requestCloseButton.addEventListener("click", () => {
  log("request close button click event fired");
  log("dialog requestClose() called");
  // Triggers the cancel event
  dialog.requestClose();
});

// Fired when requestClose() is called
// Prevent the dialog from closing by calling event.preventDefault()
dialog.addEventListener("cancel", (event) => {
  log("dialog cancel event fired");
  // Uncomment the next two lines to prevent the dialog from closing
  // log("dialog close canceled");
  // event.preventDefault();
});

dialog.addEventListener("close", (event) => {
  log("dialog close event fired");
});
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLDialogElement/cancel_event)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLDialogElement/cancel_event)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLDialogElement/cancel_event)

## See also

- HTML [dialog](../web-html/Web-HTML-Reference-Elements-dialog--decf8a60a2.md) element
