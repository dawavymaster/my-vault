---
title: MDN — Using Pointer Events
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Pointer_events/Using_Pointer_Events
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: eb9ae2247ccc2a6d76d0bf9acc885845781a4b90df56a971ed8ac5b7b718317e
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 360
---

# MDN — Using Pointer Events

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Element: pointercancel event](Web-API-Element-pointercancel_event--a6a629fcce.md) · [Element: pointerdown event](Web-API-Element-pointerdown_event--c56a6068bc.md) · [Element: pointermove event](Web-API-Element-pointermove_event--ffd02d57ee.md) · [PointerEvent](Web-API-PointerEvent--df12ce172a.md) · [Pointer events](Web-API-Pointer_events--0fa76f2be1.md) · [Touch events](Web-API-Touch_events--71ec322369.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Pointer_events/Using_Pointer_Events) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/pointer_events/using_pointer_events/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/pointer_events/using_pointer_events/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `guide`
- browser-compat: `api.PointerEvent`

## Reference text

[MDN DefaultAPISidebar — Pointer Events](https://developer.mozilla.org/en-US/docs/Web/API/Pointer_events/Using_Pointer_Events)

This guide demonstrates how to use [pointer events](Web-API-Pointer_events--0fa76f2be1.md) and the HTML [canvas](../web-html/Web-HTML-Reference-Elements-canvas--3d38fc63ee.md) element to build a multi-touch enabled drawing application. This example is based on the one in the [touch events overview](Web-API-Touch_events--71ec322369.md), except it uses the [pointer events](Web-API-PointerEvent--df12ce172a.md) input event model. Another difference is that because pointer events are pointer device agnostic, the application accepts coordinate-based inputs from a mouse, a pen, or a fingertip using the same code.

This application will only work on a browser that supports pointer events.

## Definitions

- Surface
  - : A touch-sensitive surface. This may be a trackpad, a touch screen, or even a virtual mapping of a user's desk surface (or mousepad) with the physical screen.
- Touch point
  - : A point of contact with the surface. This may be a finger (or elbow, ear, nose, whatever, but typically a finger), stylus, mouse, or any other method for specifying a single point on the surface.

## Examples

> [!NOTE]
> The text below uses the term "finger" when describing the contact with the surface, but it could, of course, also be a stylus, mouse, or other method of pointing at a location.

### Drawing application

#### HTML

The HTML consists of a single [canvas](../web-html/Web-HTML-Reference-Elements-canvas--3d38fc63ee.md) element. Curves will be drawn in response to the user's touch gestures. A button is also included to clear the canvas.

```html
<canvas id="canvas" width="600" height="600">
  Your browser does not support the canvas element.
</canvas>
<button id="clear">Clear canvas</button>
```

#### CSS

The [touch-action](../web-css/Web-CSS-Reference-Properties-touch-action--c1846504ee.md) property is set to `none` to prevent the browser from applying its default touch behavior to the application.

```css
#canvas {
  border: solid black 1px;
  touch-action: none;
  display: block;
}
```

#### JavaScript

We will keep track of all ongoing touches and draw lines for each of them. The `colors` are used to distinguish between different fingers.

```js
const canvas = document.getElementById("canvas");
const ctx = canvas.getContext("2d");

// Mapping from the pointerId to the current finger position
const ongoingTouches = new Map();
const colors = ["red", "green", "blue"];
```

The `handleStart` function listens to the [pointerdown](Web-API-Element-pointerdown_event--c56a6068bc.md) event and draws a circle at the start of the touch.

```js
function handleStart(event) {
  const touch = {
    pageX: event.pageX,
    pageY: event.pageY,
    color: colors[ongoingTouches.size % colors.length],
  };
  ongoingTouches.set(event.pointerId, touch);

  ctx.beginPath();
  ctx.arc(touch.pageX, touch.pageY, 4, 0, 2 * Math.PI, false);
  ctx.fillStyle = touch.color;
  ctx.fill();
}

canvas.addEventListener("pointerdown", handleStart);
```

The `handleEnd` function listens to the [pointerup](https://developer.mozilla.org/en-US/docs/Web/API/Element/pointerup_event) event and draws a square at the end of the touch.

```js
function handleEnd(event) {
  const touch = ongoingTouches.get(event.pointerId);

  if (!touch) {
    console.error(`End: Could not find touch ${event.pointerId}`);
    return;
  }

  ctx.lineWidth = 4;
  ctx.fillStyle = touch.color;
  ctx.beginPath();
  ctx.moveTo(touch.pageX, touch.pageY);
  ctx.lineTo(event.pageX, event.pageY);
  ctx.fillRect(event.pageX - 4, event.pageY - 4, 8, 8);
  ongoingTouches.delete(event.pointerId);
}

canvas.addEventListener("pointerup", handleEnd);
```

The `handleCancel` function listens to the [pointercancel](Web-API-Element-pointercancel_event--a6a629fcce.md) event and stops tracking the touch.

```js
function handleCancel(event) {
  const touch = ongoingTouches.get(event.pointerId);

  if (!touch) {
    console.error(`Cancel: Could not find touch ${event.pointerId}`);
    return;
  }

  ongoingTouches.delete(event.pointerId);
}

canvas.addEventListener("pointercancel", handleCancel);
```

The `handleMove` function listens to the [pointermove](Web-API-Element-pointermove_event--ffd02d57ee.md) event and draws a line between the start and end of the touch.

```js
function handleMove(event) {
  const touch = ongoingTouches.get(event.pointerId);

  // Event was not started
  if (!touch) {
    return;
  }

  ctx.beginPath();
  ctx.moveTo(touch.pageX, touch.pageY);
  ctx.lineTo(event.pageX, event.pageY);
  ctx.lineWidth = 4;
  ctx.strokeStyle = touch.color;
  ctx.stroke();

  const newTouch = {
    pageX: event.pageX,
    pageY: event.pageY,
    color: touch.color,
  };

  ongoingTouches.set(event.pointerId, newTouch);
}

canvas.addEventListener("pointermove", handleMove);
```

Finally, add clearing functionality.

```js
document.getElementById("clear").addEventListener("click", () => {
  ctx.clearRect(0, 0, canvas.width, canvas.height);
});
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Pointer_events/Using_Pointer_Events)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Pointer_events/Using_Pointer_Events)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Pointer_events/Using_Pointer_Events)

## See also

- [Pointer events](Web-API-Pointer_events--0fa76f2be1.md)
- [Touch events](Web-API-Touch_events--71ec322369.md)
