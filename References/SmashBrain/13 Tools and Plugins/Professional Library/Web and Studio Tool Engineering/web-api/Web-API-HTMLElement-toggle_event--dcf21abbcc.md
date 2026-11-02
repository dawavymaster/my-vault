---
title: 'MDN — HTMLElement: toggle event'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/HTMLElement/toggle_event
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 61628ec6f6772c4eff0e05cbb3bc3073faf825a118c0c476c79767d0c4be582f
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 279
---

# MDN — HTMLElement: toggle event

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Event](Web-API-Event--dafe6b375e.md) · [Event: cancelable property](Web-API-Event-cancelable--d4f5d465e5.md) · [EventTarget: addEventListener() method](Web-API-EventTarget-addEventListener--62919e8c7d.md) · [HTMLDialogElement](Web-API-HTMLDialogElement--b27fec6919.md) · [HTMLElement](Web-API-HTMLElement--e83df8ee38.md) · [HTMLElement: beforetoggle event](Web-API-HTMLElement-beforetoggle_event--4c603a107e.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/HTMLElement/toggle_event) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmlelement/toggle_event/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmlelement/toggle_event/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-event`
- browser-compat: `api.HTMLElement.toggle_event`

## Reference text

The **`toggle`** event of the [HTMLElement](Web-API-HTMLElement--e83df8ee38.md) interface fires on a [popover](Web-API-Popover_API--416c138a35.md) element, [dialog](../web-html/Web-HTML-Reference-Elements-dialog--decf8a60a2.md) element, or [details](../web-html/Web-HTML-Reference-Elements-details--dfab6d31e7.md) element just after it is shown or hidden.

- If the element is transitioning from hidden to showing, the [`event.oldState`](https://developer.mozilla.org/en-US/docs/Web/API/ToggleEvent/oldState) property will be set to `closed` and the [`event.newState`](https://developer.mozilla.org/en-US/docs/Web/API/ToggleEvent/newState) property will be set to `open`.
- If the element is transitioning from showing to hidden, then `event.oldState` will be `open` and `event.newState` will be `closed`.

This event is not [cancelable](Web-API-Event-cancelable--d4f5d465e5.md).

## Syntax

Use the event name in methods like [addEventListener()](Web-API-EventTarget-addEventListener--62919e8c7d.md), or set an event handler property.

```js-nolint
addEventListener("toggle", (event) => { })

ontoggle = (event) => { }
```

## Event type

A [ToggleEvent](Web-API-ToggleEvent--67b61de916.md). Inherits from [Event](Web-API-Event--dafe6b375e.md).

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLElement/toggle_event)

## Examples

The example code below demonstrates how the `toggle` event might be used for [popover](Web-API-Popover_API--416c138a35.md).
The same code is might be used for a [dialog](../web-html/Web-HTML-Reference-Elements-dialog--decf8a60a2.md) or [details](../web-html/Web-HTML-Reference-Elements-details--dfab6d31e7.md) elements in the same way.

### Basic example

This example shows how to listen for the `toggle` event and log the result.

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

The code adds an event listener for the `toggle` event and logs the state.

```js
const popover = document.getElementById("mypopover");

popover.addEventListener("toggle", (event) => {
  if (event.newState === "open") {
    log("Popover has been shown");
  } else {
    log("Popover has been hidden");
  }
});
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLElement/toggle_event)

### A note on toggle event coalescing

If multiple `toggle` events are fired before the event loop has a chance to cycle, only a single event will be fired.
This is referred to as "event coalescing".

For example:

```js
popover.addEventListener("toggle", () => {
  // …
});

popover.showPopover();
popover.hidePopover();
// `toggle` only fires once
```

### Other examples

- [Opening a modal dialog](Web-API-HTMLDialogElement--b27fec6919.md) example in `HTMLDialogElement`

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLElement/toggle_event)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLElement/toggle_event)

## See also

- [`popover`](../web-html/Web-HTML-Reference-Global_attributes-popover--bc11a15ac2.md) HTML global attribute
- [Popover API](Web-API-Popover_API--416c138a35.md)
- Related event: [`beforetoggle`](Web-API-HTMLElement-beforetoggle_event--4c603a107e.md)
