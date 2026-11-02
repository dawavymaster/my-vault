---
title: 'MDN — MouseEvent: screenX property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/MouseEvent/screenX
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 2e2569c72d9f1d65d6278e4b5088d09ca0638edb3c52f4ed4115e14fbd38c696
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 150
---

# MDN — MouseEvent: screenX property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Coordinate systems](Web-API-CSSOM_view_API-Coordinate_systems--2f5008cfdd.md) · [Element: mousemove event](Web-API-Element-mousemove_event--91b7a9afc4.md) · [MouseEvent](Web-API-MouseEvent--5b838f2f0a.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/MouseEvent/screenX) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/mouseevent/screenx/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/mouseevent/screenx/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.MouseEvent.screenX`

## Reference text

The **`screenX`** read-only property of the [MouseEvent](Web-API-MouseEvent--5b838f2f0a.md) interface provides the horizontal coordinate (offset) of the mouse pointer in [screen coordinates](Web-API-CSSOM_view_API-Coordinate_systems--2f5008cfdd.md).

> [!NOTE]
> In a multiscreen environment, screens aligned horizontally will be treated as a single device, and so the range of the `screenX` value will increase to the combined width of the screens.

## Value

A `double` floating point value in pixels.

Early versions of the spec defined this as an integer referring to the number of pixels.

## Examples

This example displays your mouse's coordinates whenever you trigger the [mousemove](Web-API-Element-mousemove_event--91b7a9afc4.md) event.

### HTML

```html
<p>Move your mouse to see its position.</p>
<p id="screen-log"></p>
```

### JavaScript

```js
let screenLog = document.querySelector("#screen-log");
document.addEventListener("mousemove", logKey);

function logKey(e) {
  screenLog.innerText = `
    Screen X/Y: ${e.screenX}, ${e.screenY}
    Client X/Y: ${e.clientX}, ${e.clientY}`;
}
```

### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/MouseEvent/screenX)

### Routing an event

When you trap events on the window, document, or other roomy elements, you can get the coordinates of that event (e.g., a click) and route it properly, as the following example demonstrates:

```js
function checkClickMap(e) {
  if (e.screenX < 50) doRedButton();
  if (50 <= e.screenX && e.screenX < 100) doYellowButton();
  if (e.screenX >= 100) doRedButton();
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/MouseEvent/screenX)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/MouseEvent/screenX)

## See also

- [MouseEvent](Web-API-MouseEvent--5b838f2f0a.md)
- [screenY](https://developer.mozilla.org/en-US/docs/Web/API/MouseEvent/screenY)
- [clientX](https://developer.mozilla.org/en-US/docs/Web/API/MouseEvent/clientX) / [clientY](https://developer.mozilla.org/en-US/docs/Web/API/MouseEvent/clientY)
- [Coordinate systems](Web-API-CSSOM_view_API-Coordinate_systems--2f5008cfdd.md)
