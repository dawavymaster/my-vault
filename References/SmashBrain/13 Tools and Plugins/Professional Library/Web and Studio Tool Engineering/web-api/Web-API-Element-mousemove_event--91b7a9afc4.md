---
title: 'MDN — Element: mousemove event'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Element/mousemove_event
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: c8ccd31c810b086c934c971d95986d64b28ac77acd6eb42c7e6f21f89ea3db40
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 284
---

# MDN — Element: mousemove event

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Introduction to events](../learn_web_development/Learn_web_development-Core-Scripting-Events--1d17d0248d.md) · [Canvas API](Web-API-Canvas_API--69725bfffc.md) · [Element: click event](Web-API-Element-click_event--d744aafd10.md) · [Element: contextmenu event](Web-API-Element-contextmenu_event--ab532fbd05.md) · [Element: mousedown event](Web-API-Element-mousedown_event--83f9e3e2e2.md) · [Element: mouseenter event](Web-API-Element-mouseenter_event--810d951d8f.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Element/mousemove_event) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/element/mousemove_event/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/element/mousemove_event/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-event`
- browser-compat: `api.Element.mousemove_event`

## Reference text

The `mousemove` event is fired at an element when a pointing device (usually a mouse) is moved while the cursor's hotspot is inside it.

These events happen whether or not any mouse buttons are pressed. They can fire at a very high rate, depends on how fast the user moves the mouse, how fast the machine is, what other tasks and processes are happening, etc.

## Syntax

Use the event name in methods like [addEventListener()](Web-API-EventTarget-addEventListener--62919e8c7d.md), or set an event handler property.

```js-nolint
addEventListener("mousemove", (event) => { })

onmousemove = (event) => { }
```

## Event type

A [MouseEvent](Web-API-MouseEvent--5b838f2f0a.md). Inherits from [UIEvent](Web-API-UIEvent--e4c2b9104f.md) and [Event](Web-API-Event--dafe6b375e.md).

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Element/mousemove_event)

## Examples

The following example uses the [mousedown](Web-API-Element-mousedown_event--83f9e3e2e2.md), `mousemove`, and [mouseup](https://developer.mozilla.org/en-US/docs/Web/API/Element/mouseup_event) events to allow the user to draw on an HTML [canvas](Web-API-Canvas_API--69725bfffc.md). Its functionality is simple: the thickness of the line is set to 1, and the color is always black.

When the page loads, constants `myPics` and `context` are created to store a reference to the canvas and the 2d context we will use to draw.

Drawing begins when the `mousedown` event fires. First we store the x and y coordinates of the mouse pointer in the variables `x` and `y`, and then set `isDrawing` to true.

As the mouse moves over the page, the `mousemove` event fires. If `isDrawing` is true, the event handler calls the `drawLine` function to draw a line from the stored `x` and `y` values to the current location.

When the `drawLine()` function returns, we adjust the coordinates and then save them in `x` and `y`.

The `mouseup` event draws the final line segment, sets `x` and `y` to `0`, and stops further drawing by setting `isDrawing` to `false`.

### HTML

```html
<h1>Drawing with mouse events</h1>
<canvas id="myPics" width="560" height="360"></canvas>
```

### CSS

```css
canvas {
  border: 1px solid black;
  width: 560px;
  height: 360px;
}
```

### JavaScript

```js
// When true, moving the mouse draws on the canvas
let isDrawing = false;
let x = 0;
let y = 0;

const myPics = document.getElementById("myPics");
const context = myPics.getContext("2d");

// event.offsetX, event.offsetY gives the (x,y) offset from the edge of the canvas.

// Add the event listeners for mousedown, mousemove, and mouseup
myPics.addEventListener("mousedown", (e) => {
  x = e.offsetX;
  y = e.offsetY;
  isDrawing = true;
});

myPics.addEventListener("mousemove", (e) => {
  if (isDrawing) {
    drawLine(context, x, y, e.offsetX, e.offsetY);
    x = e.offsetX;
    y = e.offsetY;
  }
});

window.addEventListener("mouseup", (e) => {
  if (isDrawing) {
    drawLine(context, x, y, e.offsetX, e.offsetY);
    x = 0;
    y = 0;
    isDrawing = false;
  }
});

function drawLine(context, x1, y1, x2, y2) {
  context.beginPath();
  context.strokeStyle = "black";
  context.lineWidth = 1;
  context.moveTo(x1, y1);
  context.lineTo(x2, y2);
  context.stroke();
  context.closePath();
}
```

### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Element/mousemove_event)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Element/mousemove_event)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Element/mousemove_event)

## See also

- [Learn: Introduction to events](../learn_web_development/Learn_web_development-Core-Scripting-Events--1d17d0248d.md)
- [mousedown](Web-API-Element-mousedown_event--83f9e3e2e2.md)
- [mouseup](https://developer.mozilla.org/en-US/docs/Web/API/Element/mouseup_event)
- [click](Web-API-Element-click_event--d744aafd10.md)
- [dblclick](https://developer.mozilla.org/en-US/docs/Web/API/Element/dblclick_event)
- [mouseover](https://developer.mozilla.org/en-US/docs/Web/API/Element/mouseover_event)
- [mouseout](Web-API-Element-mouseout_event--32527dfa98.md)
- [mouseenter](Web-API-Element-mouseenter_event--810d951d8f.md)
- [mouseleave](Web-API-Element-mouseleave_event--1ecb9a2bd3.md)
- [contextmenu](Web-API-Element-contextmenu_event--ab532fbd05.md)
- [pointermove](Web-API-Element-pointermove_event--ffd02d57ee.md)
