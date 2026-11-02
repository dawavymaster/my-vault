---
title: MDN — Invoker Commands API
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Invoker_Commands_API
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: a5290bdf2d49c5a063e97090494855f21b2ddd2784d8eab4b0022dedf9fbffaa
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 322
---

# MDN — Invoker Commands API

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CommandEvent](Web-API-CommandEvent--6976465f81.md) · [HTMLButtonElement: command property](Web-API-HTMLButtonElement-command--f92a6592cc.md) · [`<button>` HTML button element](../web-html/Web-HTML-Reference-Elements-button--7f37a65258.md) · [`<dialog>` HTML dialog element](../web-html/Web-HTML-Reference-Elements-dialog--decf8a60a2.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Invoker_Commands_API) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/invoker_commands_api/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/invoker_commands_api/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-overview`
- browser-compat: `['api.CommandEvent', 'api.HTMLButtonElement.commandForElement', 'api.HTMLButtonElement.command']`

## Reference text

[MDN DefaultAPISidebar — Invoker Commands API](https://developer.mozilla.org/en-US/docs/Web/API/Invoker_Commands_API)

The **Invoker Commands API** provides a way to declaratively assign behaviors to buttons, allowing control of interactive elements when the button is enacted (clicked or invoked via a keypress, such as the spacebar or return key).

## Concepts and usage

A common pattern on the web is to have [button](../web-html/Web-HTML-Reference-Elements-button--7f37a65258.md) elements control various aspects of the page, such as opening and closing [popovers](https://developer.mozilla.org/en-US/docs/Web/API/Popover%20API) or [dialog](../web-html/Web-HTML-Reference-Elements-dialog--decf8a60a2.md) elements, formatting text, and more.

Historically creating these kinds of controls has required JavaScript event listeners added to the button which can then call the APIs on the element they control. The [commandForElement](https://developer.mozilla.org/en-US/docs/Web/API/HTMLButtonElement/commandForElement) and [command](Web-API-HTMLButtonElement-command--f92a6592cc.md) properties provide a way to do this declaratively for a limited set of actions. This can be advantageous for built-in commands as the user does not have to wait for JavaScript to download and execute to make these buttons interactive.

## HTML attributes

- [`commandfor`](../web-html/Web-HTML-Reference-Elements-button--7f37a65258.md)
  - : Turns a [button](../web-html/Web-HTML-Reference-Elements-button--7f37a65258.md) element into a command invoker, controlling the given interactive element; takes the ID of the element to control as its value.
- [`command`](../web-html/Web-HTML-Reference-Elements-button--7f37a65258.md)
  - : Specifies the action to be performed on an element being controlled by a control `<button>`, specified via the `commandfor` attribute.

## Interfaces

- [CommandEvent](Web-API-CommandEvent--6976465f81.md)
  - : Represents an event notifying the user that a command has been issued. It is the event object for the [command](https://developer.mozilla.org/en-US/docs/Web/API/HTMLElement/command_event) event. The event fires on element referenced by [commandForElement](https://developer.mozilla.org/en-US/docs/Web/API/HTMLButtonElement/commandForElement).

## Extensions to other interfaces

### Instance properties

- [HTMLButtonElement.commandForElement](https://developer.mozilla.org/en-US/docs/Web/API/HTMLButtonElement/commandForElement)
  - : Gets and sets the element being controlled by the button. The JavaScript equivalent of the [`commandfor`](../web-html/Web-HTML-Reference-Elements-button--7f37a65258.md) HTML attribute.
- [HTMLButtonElement.command](Web-API-HTMLButtonElement-command--f92a6592cc.md)
  - : Gets and sets the action to be performed on the element being controlled by the button. Reflects the value of the [`command`](../web-html/Web-HTML-Reference-Elements-button--7f37a65258.md) HTML attribute.

### Events

- [command](https://developer.mozilla.org/en-US/docs/Web/API/HTMLElement/command_event) event
  - : Fired on the element referenced by the button.

## Examples

### Creating declarative popovers

```html
<button commandfor="mypopover" command="toggle-popover">
  Toggle the popover
</button>
<div id="mypopover" popover>
  <button commandfor="mypopover" command="hide-popover">Close</button>
  Popover content
</div>
```

### Creating declarative dialogs

```html
<button commandfor="mydialog" command="show-modal">Show modal dialog</button>
<dialog id="mydialog">
  <button commandfor="mydialog" command="close">Close</button>
  Dialog Content
</dialog>
```

### Creating custom commands

```html
<button commandfor="my-img" command="--rotate-left">Rotate left</button>
<button commandfor="my-img" command="--rotate-right">Rotate right</button>
<img id="my-img" src="photo.jpg" alt="[add appropriate alt text here]" />
```

```js
const myImg = document.getElementById("my-img");

myImg.addEventListener("command", (event) => {
  if (event.command === "--rotate-left") {
    myImg.style.rotate = "-90deg";
  } else if (event.command === "--rotate-right") {
    myImg.style.rotate = "90deg";
  }
});
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Invoker_Commands_API)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Invoker_Commands_API)

## See also

- [command](Web-API-HTMLButtonElement-command--f92a6592cc.md) property
- [commandForElement](https://developer.mozilla.org/en-US/docs/Web/API/HTMLButtonElement/commandForElement) property
- [CommandEvent](Web-API-CommandEvent--6976465f81.md) interface
