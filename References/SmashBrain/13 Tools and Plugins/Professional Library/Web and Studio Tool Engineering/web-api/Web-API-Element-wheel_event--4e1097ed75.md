---
title: 'MDN — Element: wheel event'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Element/wheel_event
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 22c128c055989cb223ba5d2b3a6cab82fba5bc16c86749b9db6527e2c51b82aa
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 305
---

# MDN — Element: wheel event

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Element: scrollLeft property](Web-API-Element-scrollLeft--90816433f1.md) · [Element: scrollTop property](Web-API-Element-scrollTop--36fc8b47d3.md) · [Element: scroll event](Web-API-Element-scroll_event--e0fdf572f6.md) · [Event](Web-API-Event--dafe6b375e.md) · [EventTarget: addEventListener() method](Web-API-EventTarget-addEventListener--62919e8c7d.md) · [MouseEvent](Web-API-MouseEvent--5b838f2f0a.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Element/wheel_event) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/element/wheel_event/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/element/wheel_event/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-event`
- browser-compat: `api.Element.wheel_event`

## Reference text

The **`wheel`** event fires when the user rotates a wheel button on a pointing device (typically a mouse). It is also fired for related devices that simulate wheel actions, such as trackpads and mouse balls.

This event replaces the non-standard deprecated [mousewheel](https://developer.mozilla.org/en-US/docs/Web/API/Element/mousewheel_event) event.

Don't confuse the `wheel` event with the [scroll](Web-API-Element-scroll_event--e0fdf572f6.md) event:

- A `wheel` event doesn't necessarily dispatch a `scroll` event. For example, the element may be unscrollable at all. Zooming actions using the wheel or trackpad also fire `wheel` events (with [ctrlKey](https://developer.mozilla.org/en-US/docs/Web/API/MouseEvent/ctrlKey) set to true).
- A `scroll` event isn't necessarily triggered by a `wheel` event. Elements can also be scrolled by using the keyboard, dragging a scrollbar, or using JavaScript.
- Even when the `wheel` event does trigger scrolling, the `delta*` values in the `wheel` event don't necessarily reflect the content's scrolling direction.

Therefore, do not rely on the `wheel` event's `delta*` properties to get the scrolling direction. Instead, detect value changes of [scrollLeft](Web-API-Element-scrollLeft--90816433f1.md) and [scrollTop](Web-API-Element-scrollTop--36fc8b47d3.md) of the target in the `scroll` event.

The `wheel` event is cancelable. In some browsers, only the first `wheel` event in a sequence is cancelable, and later events are non-cancelable. If the event is canceled, no scrolling or zooming is performed. This may cause performance issues as the browser has to wait for every wheel event to be processed before actually scrolling the content. You can avoid this by setting `passive: true` when calling [addEventListener()](Web-API-EventTarget-addEventListener--62919e8c7d.md), which may cause the browser to generate non-cancelable `wheel` events.

## Syntax

Use the event name in methods like [addEventListener()](Web-API-EventTarget-addEventListener--62919e8c7d.md), or set an event handler property.

```js-nolint
addEventListener("wheel", (event) => { })

onwheel = (event) => { }
```

## Event type

A [WheelEvent](Web-API-WheelEvent--3e0ea6b3b0.md). Inherits from [MouseEvent](Web-API-MouseEvent--5b838f2f0a.md), [UIEvent](Web-API-UIEvent--e4c2b9104f.md) and [Event](Web-API-Event--dafe6b375e.md).

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Element/wheel_event)

## Examples

### Scaling an element via the wheel

This example shows how to scale an element using the mouse (or other pointing device) wheel.

```html
<div>Scale me with your mouse wheel.</div>
```

```css
body {
  min-height: 100vh;
  margin: 0;
  display: flex;
  align-items: center;
  justify-content: center;
}

div {
  width: 105px;
  height: 105px;
  background: #ccddff;
  padding: 5px;
}
```

```js
let scale = 1;
const el = document.querySelector("div");

function zoom(event) {
  event.preventDefault();

  scale += event.deltaY * -0.01;

  // Restrict scale
  scale = Math.min(Math.max(0.125, scale), 4);

  // Apply scale transform
  el.style.transform = `scale(${scale})`;
}

el.onwheel = zoom;
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Element/wheel_event)

### addEventListener equivalent

The event handler can also be set up using the [addEventListener()](Web-API-EventTarget-addEventListener--62919e8c7d.md) method:

```js
el.addEventListener("wheel", zoom, { passive: false });
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Element/wheel_event)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Element/wheel_event)

## See also

- [WheelEvent](Web-API-WheelEvent--3e0ea6b3b0.md)
