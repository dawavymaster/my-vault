---
title: 'MDN — MouseEvent: movementX property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/MouseEvent/movementX
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 6de705eab9bbdde334097c2c5b7a4fd47a6201d58ba3498947529d59f5171a4b
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 172
---

# MDN — MouseEvent: movementX property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Element: mousemove event](Web-API-Element-mousemove_event--91b7a9afc4.md) · [Element: pointermove event](Web-API-Element-pointermove_event--ffd02d57ee.md) · [Element: pointerrawupdate event](Web-API-Element-pointerrawupdate_event--8e84f868f8.md) · [MouseEvent](Web-API-MouseEvent--5b838f2f0a.md) · [MouseEvent: movementY property](Web-API-MouseEvent-movementY--37a6d35dd3.md) · [MouseEvent: screenX property](Web-API-MouseEvent-screenX--ea97d91402.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/MouseEvent/movementX) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/mouseevent/movementx/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/mouseevent/movementx/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.MouseEvent.movementX`

## Reference text

The **`movementX`** read-only property of the [MouseEvent](Web-API-MouseEvent--5b838f2f0a.md) interface provides the difference in the X coordinate of the mouse (or pointer) between the given move event and the previous move event of the same type.

In other words, the value of the property is computed like this: `currentEvent.movementX = currentEvent.screenX - previousEvent.screenX`.
The value is zero for all events other than [mousemove](Web-API-Element-mousemove_event--91b7a9afc4.md), [pointermove](Web-API-Element-pointermove_event--ffd02d57ee.md), and [pointerrawupdate](Web-API-Element-pointerrawupdate_event--8e84f868f8.md).

> [!WARNING]
> Browsers [use different units for `movementX` and `screenX`](https://github.com/w3c/pointerlock/issues/42) than what the specification defines.
> Depending on the browser and operating system, the `movementX` units may be a physical pixel, a logical pixel, or a CSS pixel. You may want to avoid the movement properties, and instead calculate the delta between the current client values ([screenX](Web-API-MouseEvent-screenX--ea97d91402.md), [screenY](https://developer.mozilla.org/en-US/docs/Web/API/MouseEvent/screenY)) and the previous client values.

## Value

A number.
Always zero on any [MouseEvent](Web-API-MouseEvent--5b838f2f0a.md) other than `mousemove`, and any [PointerEvent](Web-API-PointerEvent--df12ce172a.md) other than `pointermove` or `pointerrawupdate`.

## Examples

### Log mouse movement for `mousemove` events

This example logs the amount of mouse movement using `movementX` and [movementY](Web-API-MouseEvent-movementY--37a6d35dd3.md).

#### HTML

```html
<p id="log">Move your mouse around.</p>
```

#### JavaScript

```js
const log = document.getElementById("log");

function logMovement(event) {
  log.insertAdjacentHTML(
    "afterbegin",
    `movement: ${event.movementX}, ${event.movementY}<br>`,
  );
  while (log.childNodes.length > 128) log.lastChild.remove();
}

document.addEventListener("mousemove", logMovement);
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/MouseEvent/movementX)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/MouseEvent/movementX)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/MouseEvent/movementX)

## See also

- [MouseEvent.movementY](Web-API-MouseEvent-movementY--37a6d35dd3.md)
- [MouseEvent](Web-API-MouseEvent--5b838f2f0a.md)
- [Pointer Lock](Web-API-Pointer_Lock_API--79ab3e5907.md)
