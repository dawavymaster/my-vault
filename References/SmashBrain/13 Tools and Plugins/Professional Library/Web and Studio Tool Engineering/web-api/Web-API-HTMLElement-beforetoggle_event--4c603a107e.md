---
title: 'MDN — HTMLElement: beforetoggle event'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/HTMLElement/beforetoggle_event
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 31ae09ab11c3bc6c19dffdb3d4ffce1c10b80683bc3530f80deb4a2a5fb72016
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 495
---

# MDN — HTMLElement: beforetoggle event

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Event](Web-API-Event--dafe6b375e.md) · [Event: cancelable property](Web-API-Event-cancelable--d4f5d465e5.md) · [Event: preventDefault() method](Web-API-Event-preventDefault--09dc14c50e.md) · [EventTarget: addEventListener() method](Web-API-EventTarget-addEventListener--62919e8c7d.md) · [HTMLDialogElement](Web-API-HTMLDialogElement--b27fec6919.md) · [HTMLElement](Web-API-HTMLElement--e83df8ee38.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/HTMLElement/beforetoggle_event) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmlelement/beforetoggle_event/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmlelement/beforetoggle_event/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-event`
- browser-compat: `api.HTMLElement.beforetoggle_event`

## Reference text

The **`beforetoggle`** event of the [HTMLElement](Web-API-HTMLElement--e83df8ee38.md) interface fires on a [popover](Web-API-Popover_API--416c138a35.md) or [dialog](../web-html/Web-HTML-Reference-Elements-dialog--decf8a60a2.md) element just before it is shown or hidden.

- If the element is transitioning from hidden to showing, the [`event.oldState`](https://developer.mozilla.org/en-US/docs/Web/API/ToggleEvent/oldState) property will be set to `closed` and the [`event.newState`](https://developer.mozilla.org/en-US/docs/Web/API/ToggleEvent/newState) property will be set to `open`.
- If the element is transitioning from showing to hidden, then `event.oldState` will be `open` and `event.newState` will be `closed`.

This event is [cancelable](Web-API-Event-cancelable--d4f5d465e5.md) when an element is toggled to open ("show") but not when the element is closing.

Among other things, this event can be used to:

- prevent an element from being shown.
- add or remove classes or properties from the element or associated elements, for example to control the animation behavior of a dialog as it is opened and closed.
- clear the state of the element before it is opened or after it is hidden, for example to reset a dialog form and return value to an empty state, or hide any nested manual popovers when reopening a popup.

## Syntax

Use the event name in methods like [addEventListener()](Web-API-EventTarget-addEventListener--62919e8c7d.md), or set an event handler property.

```js-nolint
addEventListener("beforetoggle", (event) => { })

onbeforetoggle = (event) => { }
```

## Event type

A [ToggleEvent](Web-API-ToggleEvent--67b61de916.md). Inherits from [Event](Web-API-Event--dafe6b375e.md).

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLElement/beforetoggle_event)

## Examples

The examples below demonstrate how the `beforetoggle` event might be used for a [popover](Web-API-Popover_API--416c138a35.md) element.
The same examples would work similarly on a [dialog](../web-html/Web-HTML-Reference-Elements-dialog--decf8a60a2.md) element.

### Basic example

This example shows how to listen for the `beforetoggle` event and log the result.

#### HTML

The HTML consists of a popover and a button for toggling it open and closed.

```html
<button popovertarget="mypopover">Toggle the popover</button>
<div id="mypopover" popover>Popover content</div>
```

```html hidden
<pre id="log"></pre>
```

```css hidden
#log {
  height: 150px;
  overflow: scroll;
  padding: 0.5rem;
  border: 1px solid black;
}
```

```js hidden
const logElement = document.querySelector("#log");
function log(text) {
  logElement.innerText = `${logElement.innerText}${text}\n`;
  logElement.scrollTop = logElement.scrollHeight;
}
```

#### JavaScript

The code adds an event listener for the `beforetoggle` event and logs the state.

```js
const popover = document.getElementById("mypopover");

popover.addEventListener("beforetoggle", (event) => {
  if (event.newState === "open") {
    log("Popover is about to be shown");
  } else {
    log("Popover is about to be hidden");
  }
});
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLElement/beforetoggle_event)

### Prevent a popover opening

The `beforetoggle` event is cancelable if fired when opening an element.

Below we show how a popover might first check if it is allowed to open, and if not, call [Event.preventDefault()](Web-API-Event-preventDefault--09dc14c50e.md) to cancel the event.
In this example we use a checkbox to set whether the popover can open or not: in a more "full featured" example this might depend on the application state, or the data in the popover being ready to display.

#### HTML

The HTML consists of a popover, a button for toggling it open and closed, and a checkbox for setting whether the popover can be opened.

```html
<button popovertarget="mypopover">Toggle the popover</button>
<label for="allow-popover">
  Allow opening <input type="checkbox" id="allow-popover" checked />
</label>
<div id="mypopover" popover>Popover content</div>
```

```html hidden
<pre id="log"></pre>
```

```css hidden
#log {
  height: 150px;
  overflow: scroll;
  padding: 0.5rem;
  border: 1px solid black;
}
```

```js hidden
const logElement = document.querySelector("#log");
function log(text) {
  logElement.innerText = `${logElement.innerText}${text}\n`;
  logElement.scrollTop = logElement.scrollHeight;
}
```

#### JavaScript

First we set up the code to simulate a state where we want to allow the popover to open.
This is represented by the variable `allowOpen`, which is toggled when the associated checkbox is toggled.

```js
const allowCheckbox = document.getElementById("allow-popover");

let allowOpen = true;

allowCheckbox.addEventListener("change", (event) => {
  allowOpen = allowCheckbox.checked;
});
```

The code adds an event listener for the `beforetoggle` event.
If `allowOpen` is false then `preventDefault()` is called, which stops the popup from opening.

```js
const popover = document.getElementById("mypopover");

popover.addEventListener("beforetoggle", (event) => {
  if (event.newState === "open") {
    if (allowOpen) {
      log("Popover is about to be shown");
    } else {
      log("Popover opening prevented");
      event.preventDefault();
    }
  } else {
    log("Popover is about to be hidden");
  }
});
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLElement/beforetoggle_event)

### Other examples

- [Opening a modal dialog](Web-API-HTMLDialogElement--b27fec6919.md) example in `HTMLDialogElement`

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLElement/beforetoggle_event)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLElement/beforetoggle_event)

## See also

- [`popover`](../web-html/Web-HTML-Reference-Global_attributes-popover--bc11a15ac2.md) HTML global attribute
- [Popover API](Web-API-Popover_API--416c138a35.md)
- Related event: [`toggle`](Web-API-HTMLElement-toggle_event--dcf21abbcc.md)
