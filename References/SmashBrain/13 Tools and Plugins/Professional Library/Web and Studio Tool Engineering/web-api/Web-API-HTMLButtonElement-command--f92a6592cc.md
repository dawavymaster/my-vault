---
title: 'MDN — HTMLButtonElement: command property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/HTMLButtonElement/command
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 14b06473ef733efb37e5da179a7f1c85340e61430279ba7d3759c9fed63d2122
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 188
---

# MDN — HTMLButtonElement: command property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CommandEvent](Web-API-CommandEvent--6976465f81.md) · [HTMLButtonElement](Web-API-HTMLButtonElement--784a9da456.md) · [`<button>` HTML button element](../web-html/Web-HTML-Reference-Elements-button--7f37a65258.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/HTMLButtonElement/command) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmlbuttonelement/command/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmlbuttonelement/command/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.HTMLButtonElement.command`

## Reference text

The **`command`** property of the [HTMLButtonElement](Web-API-HTMLButtonElement--784a9da456.md) interface gets and sets the action to be performed on an element being controlled by this button. For this to have an effect, [`commandfor`](../web-html/Web-HTML-Reference-Elements-button--7f37a65258.md) must be set.

It reflects the [`command`](../web-html/Web-HTML-Reference-Elements-button--7f37a65258.md) HTML attribute.

## Value

A string. See the [`command`](../web-html/Web-HTML-Reference-Elements-button--7f37a65258.md) attribute for valid values.

## Examples

### Basic example

```html
<button id="toggleBtn" commandfor="mypopover" command="toggle-popover">
  Toggle popover
</button>

<div popover id="mypopover">
  <button commandfor="mypopover" command="hide-popover">Hide popover</button>
</div>
```

```js
const popover = document.getElementById("mypopover");
const toggleBtn = document.getElementById("toggleBtn");

toggleBtn.command = "show-popover";
```

### Using custom values for commands

In this example, three buttons have been created using [custom values](../web-html/Web-HTML-Reference-Elements-button--7f37a65258.md) for `command`.
Each button targets the same image using the `commandfor` attribute.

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

An event listener is attached to the image using the [`command` event](Web-API-CommandEvent--6976465f81.md).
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

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLButtonElement/command)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLButtonElement/command)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLButtonElement/command)

## See also

- [Invoker Commands API](https://developer.mozilla.org/en-US/docs/Web/API/Invoker%20Commands%20API)
- [HTMLButtonElement.commandForElement](https://developer.mozilla.org/en-US/docs/Web/API/HTMLButtonElement/commandForElement)
- [CommandEvent](Web-API-CommandEvent--6976465f81.md)
- [`<button>` `command` attribute](../web-html/Web-HTML-Reference-Elements-button--7f37a65258.md)
