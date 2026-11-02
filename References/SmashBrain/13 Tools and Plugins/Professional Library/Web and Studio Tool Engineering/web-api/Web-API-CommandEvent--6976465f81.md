---
title: MDN — CommandEvent
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/CommandEvent
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: eecb9e5bf243d556b9c5f3cfa6c6931239a7a538c7432910ead8b029ac7bca86
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 176
---

# MDN — CommandEvent

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Event](Web-API-Event--dafe6b375e.md) · [HTMLButtonElement](Web-API-HTMLButtonElement--784a9da456.md) · [HTMLButtonElement: command property](Web-API-HTMLButtonElement-command--f92a6592cc.md) · [`<button>` HTML button element](../web-html/Web-HTML-Reference-Elements-button--7f37a65258.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/CommandEvent) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/commandevent/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/commandevent/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.CommandEvent`

## Reference text

The **`CommandEvent`** interface represents an event notifying the user when a [button](Web-API-HTMLButtonElement--784a9da456.md) element with valid [commandForElement](https://developer.mozilla.org/en-US/docs/Web/API/HTMLButtonElement/commandForElement) and [command](Web-API-HTMLButtonElement-command--f92a6592cc.md) attributes is about to invoke an interactive element.

This is the event object for the `HTMLElement` [command](https://developer.mozilla.org/en-US/docs/Web/API/HTMLElement/command_event) event, which represents an action from an Invoker Control when it is invoked (for example when it is clicked or pressed).

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/CommandEvent)

## Constructor

- [CommandEvent()](https://developer.mozilla.org/en-US/docs/Web/API/CommandEvent/CommandEvent)
  - : Creates a `CommandEvent` object.

## Instance properties

_This interface inherits properties from its parent, [Event](Web-API-Event--dafe6b375e.md)._

- [CommandEvent.source](https://developer.mozilla.org/en-US/docs/Web/API/CommandEvent/source) *[read-only]*
  - : An [HTMLButtonElement](Web-API-HTMLButtonElement--784a9da456.md) representing the button that caused this invocation.
- [CommandEvent.command](https://developer.mozilla.org/en-US/docs/Web/API/CommandEvent/command) *[read-only]*
  - : A string representing the [command](Web-API-HTMLButtonElement-command--f92a6592cc.md) value of the source button.

## Examples

### Basic example

```html
<button commandfor="mypopover" command="show-popover">Show popover</button>

<div popover id="mypopover" role="[declare appropriate ARIA role]">
  <!-- popover content here -->
  <button commandfor="mypopover" command="hide-popover">Hide popover</button>
</div>
```

```js
const popover = document.getElementById("mypopover");

// …

popover.addEventListener("command", (event) => {
  if (event.command === "show-popover") {
    console.log("Popover is about to be shown");
  }
});
```

### Using custom values for commands

In this example three buttons have been created with [`commands` with custom values](../web-html/Web-HTML-Reference-Elements-button--7f37a65258.md).

```html
<div class="controls">
  <button commandfor="the-image" command="--rotate-left">Rotate Left</button>
  <button commandfor="the-image" command="--reset">Reset</button>
  <button commandfor="the-image" command="--rotate-right">Rotate Right</button>
</div>

<img
  id="the-image"
  src="/shared-assets/images/examples/dino.svg"
  alt="dinosaur head rotated 0 degrees" />
```

```css hidden
.controls {
  margin-block-end: 20px;
}
```

An event listener is attached to the image using the [`command` event](https://developer.mozilla.org/en-US/docs/Web/API/HTMLElement/command_event).
When one of the buttons is clicked, the listener runs code based on the custom `command` value assigned to the button, rotating the image and also updating its `alt` text to indicate the new angle of the image.

```js
const image = document.getElementById("the-image");

image.addEventListener("command", (event) => {
  let rotate = parseInt(event.target.style.rotate || "0", 10);
  if (event.command === "--reset") {
    rotate = 0;
    event.target.style.rotate = `${rotate}deg`;
  } else if (event.command === "--rotate-left") {
    rotate = rotate === -270 ? 0 : rotate - 90;
    event.target.style.rotate = `${rotate}deg`;
  } else if (event.command === "--rotate-right") {
    rotate = rotate === 270 ? 0 : rotate + 90;
    event.target.style.rotate = `${rotate}deg`;
  }
  event.target.alt = `dinosaur head rotated ${rotate} degrees`;
});
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/CommandEvent)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/CommandEvent)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/CommandEvent)

## See also

- [Invoker Commands API](https://developer.mozilla.org/en-US/docs/Web/API/Invoker%20Commands%20API)
- [HTMLButtonElement.command](Web-API-HTMLButtonElement-command--f92a6592cc.md)
- [HTMLButtonElement.commandForElement](https://developer.mozilla.org/en-US/docs/Web/API/HTMLButtonElement/commandForElement)
