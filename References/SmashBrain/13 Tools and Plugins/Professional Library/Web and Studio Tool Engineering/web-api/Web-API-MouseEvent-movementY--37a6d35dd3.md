---
title: 'MDN — MouseEvent: movementY property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/MouseEvent/movementY
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 32b68e5c1a274b9394603aa45edfb977ae4c63b594c606cdd17d5cd0a13ddc0b
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 172
---

# MDN — MouseEvent: movementY property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Element: mousemove event](Web-API-Element-mousemove_event--91b7a9afc4.md) · [Element: pointermove event](Web-API-Element-pointermove_event--ffd02d57ee.md) · [Element: pointerrawupdate event](Web-API-Element-pointerrawupdate_event--8e84f868f8.md) · [MouseEvent](Web-API-MouseEvent--5b838f2f0a.md) · [MouseEvent: movementX property](Web-API-MouseEvent-movementX--bd326c8b8e.md) · [MouseEvent: screenX property](Web-API-MouseEvent-screenX--ea97d91402.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/MouseEvent/movementY) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/mouseevent/movementy/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/mouseevent/movementy/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.MouseEvent.movementY`

## Reference text

The **`movementY`** read-only property of the [MouseEvent](Web-API-MouseEvent--5b838f2f0a.md) interface provides the difference in the Y coordinate of the mouse (or pointer) between the given move event and the previous move event of the same type.

In other words, the value of the property is computed like this: `currentEvent.movementY = currentEvent.screenY - previousEvent.screenY`.
The value is zero for all events other than [mousemove](Web-API-Element-mousemove_event--91b7a9afc4.md), [pointermove](Web-API-Element-pointermove_event--ffd02d57ee.md), and [pointerrawupdate](Web-API-Element-pointerrawupdate_event--8e84f868f8.md).

> [!WARNING]
> Browsers [use different units for `movementY` and `screenY`](https://github.com/w3c/pointerlock/issues/42) than what the specification defines.
> Depending on the browser and operating system, the `movementY` units may be a physical pixel, a logical pixel, or a CSS pixel.
> You may want to avoid the movement properties, and instead calculate the delta between the current client values ([screenX](Web-API-MouseEvent-screenX--ea97d91402.md), [screenY](https://developer.mozilla.org/en-US/docs/Web/API/MouseEvent/screenY)) and the previous client values.

## Value

A number.
Always zero on any [MouseEvent](Web-API-MouseEvent--5b838f2f0a.md) other than `mousemove`, and any [PointerEvent](Web-API-PointerEvent--df12ce172a.md) other than `pointermove` or `pointerrawupdate`.

## Examples

### Log mouse movement for `mousemove` events

This example logs the amount of mouse movement using [movementX](Web-API-MouseEvent-movementX--bd326c8b8e.md) and `movementY`.

#### HTML

```html
<p id="log">Move your mouse around inside this element.</p>
```

#### JavaScript

```js
const log = document.getElementById("log");

function logMovement(event) {
  log.innerText = `movement: ${event.movementX}, ${event.movementY}\n${log.innerText}`;
}

document.addEventListener("mousemove", logMovement);
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/MouseEvent/movementY)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/MouseEvent/movementY)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/MouseEvent/movementY)

## See also

- [MouseEvent.movementX](Web-API-MouseEvent-movementX--bd326c8b8e.md)
- [MouseEvent](Web-API-MouseEvent--5b838f2f0a.md)
- [Pointer Lock](Web-API-Pointer_Lock_API--79ab3e5907.md)
