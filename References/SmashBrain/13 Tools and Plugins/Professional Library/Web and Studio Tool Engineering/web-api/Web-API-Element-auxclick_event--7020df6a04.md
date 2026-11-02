---
title: 'MDN — Element: auxclick event'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Element/auxclick_event
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 8727341afa2feabbaaf4bc7eeddb8cdebdd6f24dd492d41eec1692d161b50656
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 384
---

# MDN — Element: auxclick event

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Introduction to events](../learn_web_development/Learn_web_development-Core-Scripting-Events--1d17d0248d.md) · [Element](Web-API-Element--269bf6482f.md) · [Element: click event](Web-API-Element-click_event--d744aafd10.md) · [Element: contextmenu event](Web-API-Element-contextmenu_event--ab532fbd05.md) · [Element: mousedown event](Web-API-Element-mousedown_event--83f9e3e2e2.md) · [Element: pointerdown event](Web-API-Element-pointerdown_event--c56a6068bc.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Element/auxclick_event) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/element/auxclick_event/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/element/auxclick_event/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-event`
- browser-compat: `api.Element.auxclick_event`

## Reference text

The **`auxclick`** event is fired at an [Element](Web-API-Element--269bf6482f.md) when a non-primary pointing device button (any mouse button other than the primary—usually leftmost—button) has been pressed and released both within the same element.

`auxclick` is fired after the [mousedown](Web-API-Element-mousedown_event--83f9e3e2e2.md) and [mouseup](https://developer.mozilla.org/en-US/docs/Web/API/Element/mouseup_event) events have been fired, in that order.

## Syntax

Use the event name in methods like [addEventListener()](Web-API-EventTarget-addEventListener--62919e8c7d.md), or set an event handler property.

```js-nolint
addEventListener("auxclick", (event) => { })

onauxclick = (event) => { }
```

## Event type

A [PointerEvent](Web-API-PointerEvent--df12ce172a.md). Inherits from [MouseEvent](Web-API-MouseEvent--5b838f2f0a.md).

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Element/auxclick_event)

> [!NOTE]
> In earlier versions of the specification, the event type for this event was a [MouseEvent](Web-API-MouseEvent--5b838f2f0a.md). Check [browser compatibility](#browser_compatibility) for more information.

## Preventing default actions

For the vast majority of browsers that map middle click to opening a link in a new tab, including Firefox, it is possible to cancel this behavior by calling [preventDefault()](Web-API-Event-preventDefault--09dc14c50e.md) from within an `auxclick` event handler.

When listening for `auxclick` events originating on elements that do not support input or navigation, you will often want to explicitly prevent other default actions mapped to the down action of the middle mouse button. On Windows this is usually autoscroll, and on Linux this is usually clipboard paste. This can be done by preventing the default behavior of the [mousedown](Web-API-Element-mousedown_event--83f9e3e2e2.md) or [pointerdown](Web-API-Element-pointerdown_event--c56a6068bc.md) event.

Additionally, you may need to avoid opening a system context menu after a right click. Due to timing differences between operating systems, this too is not a preventable default behavior of `auxclick`. Instead, this can be done by preventing the default behavior of the [contextmenu](Web-API-Element-contextmenu_event--ab532fbd05.md) event.

## Examples

In this example we define functions for two event handlers — [onclick](Web-API-Element-click_event--d744aafd10.md) and `onauxclick`. The former changes the color of the button background, while the latter changes the button foreground (text) color. You also can see the two functions in action by trying the demo out with a multi-button mouse ([see it live on GitHub](https://mdn.github.io/dom-examples/auxclick/); also [see the source code](https://github.com/mdn/dom-examples/blob/main/auxclick/index.html)).

### JavaScript

```js
let button = document.querySelector("button");
let html = document.querySelector("html");

function random(number) {
  return Math.floor(Math.random() * number);
}

function randomColor() {
  return `rgb(${random(255)} ${random(255)} ${random(255)})`;
}

button.onclick = () => {
  button.style.backgroundColor = randomColor();
};

button.onauxclick = (e) => {
  e.preventDefault();
  button.style.color = randomColor();
};

button.oncontextmenu = (e) => {
  e.preventDefault();
};
```

Notice that in addition to capturing the `auxclick` event using `onauxclick`, the [contextmenu](Web-API-Element-contextmenu_event--ab532fbd05.md) event is also captured, and [preventDefault()](Web-API-Event-preventDefault--09dc14c50e.md) called on that event, in order to prevent the context menu from popping up after the color change is applied.

### HTML

```html
<button>Click me!</button>
```

```css hidden
html {
  height: 100%;
  overflow: hidden;
}

body {
  height: inherit;
  display: flex;
  justify-content: center;
  align-items: center;
  margin: 0;
}

button {
  border: 0;
  background-color: white;
  font-size: 8vw;
  display: block;
  width: 100%;
  height: 100%;
  letter-spacing: 0.5rem;
}
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Element/auxclick_event)

> [!NOTE]
> If you are using a three-button mouse, you'll notice that the `onauxclick` handler is run when any of the non-left mouse buttons are clicked (usually including any "special" buttons on gaming mice).

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Element/auxclick_event)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Element/auxclick_event)

## See also

- [Learn: Introduction to events](../learn_web_development/Learn_web_development-Core-Scripting-Events--1d17d0248d.md)
- [click](Web-API-Element-click_event--d744aafd10.md)
- [contextmenu](Web-API-Element-contextmenu_event--ab532fbd05.md)
- [dblclick](https://developer.mozilla.org/en-US/docs/Web/API/Element/dblclick_event)
- [mousedown](Web-API-Element-mousedown_event--83f9e3e2e2.md)
- [mouseup](https://developer.mozilla.org/en-US/docs/Web/API/Element/mouseup_event)
- [pointerdown](Web-API-Element-pointerdown_event--c56a6068bc.md)
- [pointerup](https://developer.mozilla.org/en-US/docs/Web/API/Element/pointerup_event)
