---
title: MDN — MouseEvent
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/MouseEvent
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 1f7cffd3b4305a57e4581b4225d1114210607f52f1ac2cf4ec947194d402b79a
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 554
---

# MDN — MouseEvent

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Coordinate systems](Web-API-CSSOM_view_API-Coordinate_systems--2f5008cfdd.md) · [DragEvent](Web-API-DragEvent--80a300d580.md) · [Element: click event](Web-API-Element-click_event--d744aafd10.md) · [Element: mousedown event](Web-API-Element-mousedown_event--83f9e3e2e2.md) · [Element: mousemove event](Web-API-Element-mousemove_event--91b7a9afc4.md) · [Element: pointermove event](Web-API-Element-pointermove_event--ffd02d57ee.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/MouseEvent) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/mouseevent/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/mouseevent/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.MouseEvent`

## Reference text

The **`MouseEvent`** interface represents events that occur due to the user interacting with a pointing device (such as a mouse).
Common events using this interface include [click](Web-API-Element-click_event--d744aafd10.md), [dblclick](https://developer.mozilla.org/en-US/docs/Web/API/Element/dblclick_event), [mouseup](https://developer.mozilla.org/en-US/docs/Web/API/Element/mouseup_event), [mousedown](Web-API-Element-mousedown_event--83f9e3e2e2.md).

`MouseEvent` derives from [UIEvent](Web-API-UIEvent--e4c2b9104f.md), which in turn derives from [Event](Web-API-Event--dafe6b375e.md).
Though the [MouseEvent.initMouseEvent()](https://developer.mozilla.org/en-US/docs/Web/API/MouseEvent/initMouseEvent) method is kept for backward compatibility, creating of a `MouseEvent` object should be done using the [MouseEvent()](Web-API-MouseEvent-MouseEvent--67ec2a0c99.md) constructor.

Several more specific events are based on `MouseEvent`, including [WheelEvent](Web-API-WheelEvent--3e0ea6b3b0.md), [DragEvent](Web-API-DragEvent--80a300d580.md), and [PointerEvent](Web-API-PointerEvent--df12ce172a.md).

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/MouseEvent)

## Constructor

- [MouseEvent()](Web-API-MouseEvent-MouseEvent--67ec2a0c99.md)
  - : Creates a `MouseEvent` object.

## Static properties

- [MouseEvent.WEBKIT_FORCE_AT_MOUSE_DOWN](https://developer.mozilla.org/en-US/docs/Web/API/MouseEvent/WEBKIT_FORCE_AT_MOUSE_DOWN_static) [Upstream template: non-standard_inline] *[read-only]*
  - : Minimum force necessary for a normal click.
- [MouseEvent.WEBKIT_FORCE_AT_FORCE_MOUSE_DOWN](https://developer.mozilla.org/en-US/docs/Web/API/MouseEvent/WEBKIT_FORCE_AT_FORCE_MOUSE_DOWN_static) [Upstream template: non-standard_inline] *[read-only]*
  - : Minimum force necessary for a force click.

## Instance properties

_This interface also inherits properties of its parents, [UIEvent](Web-API-UIEvent--e4c2b9104f.md) and [Event](Web-API-Event--dafe6b375e.md)._

- [MouseEvent.altKey](https://developer.mozilla.org/en-US/docs/Web/API/MouseEvent/altKey) *[read-only]*
  - : Returns `true` if the <kbd>alt</kbd> key was down when the mouse event was fired.
- [MouseEvent.button](Web-API-MouseEvent-button--9b712db148.md) *[read-only]*
  - : The button number that was pressed or released (if applicable) when the mouse event was fired.
- [MouseEvent.buttons](Web-API-MouseEvent-buttons--54ea81b8f4.md) *[read-only]*
  - : The buttons being pressed (if any) when the mouse event was fired.
- [MouseEvent.clientX](https://developer.mozilla.org/en-US/docs/Web/API/MouseEvent/clientX) *[read-only]*
  - : The X coordinate of the mouse pointer in [viewport coordinates](Web-API-CSSOM_view_API-Coordinate_systems--2f5008cfdd.md).
- [MouseEvent.clientY](https://developer.mozilla.org/en-US/docs/Web/API/MouseEvent/clientY) *[read-only]*
  - : The Y coordinate of the mouse pointer in [viewport coordinates](Web-API-CSSOM_view_API-Coordinate_systems--2f5008cfdd.md).
- [MouseEvent.ctrlKey](https://developer.mozilla.org/en-US/docs/Web/API/MouseEvent/ctrlKey) *[read-only]*
  - : Returns `true` if the <kbd>control</kbd> key was down when the mouse event was fired.
- [MouseEvent.layerX](https://developer.mozilla.org/en-US/docs/Web/API/MouseEvent/layerX) *[read-only]*
  - : Returns the horizontal coordinate of the event relative to the current layer.
- [MouseEvent.layerY](https://developer.mozilla.org/en-US/docs/Web/API/MouseEvent/layerY) *[read-only]*
  - : Returns the vertical coordinate of the event relative to the current layer.
- [MouseEvent.metaKey](https://developer.mozilla.org/en-US/docs/Web/API/MouseEvent/metaKey) *[read-only]*
  - : Returns `true` if the <kbd>meta</kbd> key was down when the mouse event was fired.
- [MouseEvent.movementX](Web-API-MouseEvent-movementX--bd326c8b8e.md) *[read-only]*
  - : The X coordinate of the mouse pointer relative to the position of the last move event of the same type (a [mousemove](Web-API-Element-mousemove_event--91b7a9afc4.md), [pointermove](Web-API-Element-pointermove_event--ffd02d57ee.md), or [pointerrawupdate](Web-API-Element-pointerrawupdate_event--8e84f868f8.md)).
- [MouseEvent.movementY](Web-API-MouseEvent-movementY--37a6d35dd3.md) *[read-only]*
  - : The Y coordinate of the mouse pointer relative to the position of the last move event of the same type (a [mousemove](Web-API-Element-mousemove_event--91b7a9afc4.md), [pointermove](Web-API-Element-pointermove_event--ffd02d57ee.md), or [pointerrawupdate](Web-API-Element-pointerrawupdate_event--8e84f868f8.md)).
- [MouseEvent.offsetX](https://developer.mozilla.org/en-US/docs/Web/API/MouseEvent/offsetX) *[read-only]*
  - : The X coordinate of the mouse pointer relative to the position of the padding edge of the target node.
- [MouseEvent.offsetY](https://developer.mozilla.org/en-US/docs/Web/API/MouseEvent/offsetY) *[read-only]*
  - : The Y coordinate of the mouse pointer relative to the position of the padding edge of the target node.
- [MouseEvent.pageX](Web-API-MouseEvent-pageX--151893a832.md) *[read-only]*
  - : The X coordinate of the mouse pointer relative to the whole document.
- [MouseEvent.pageY](https://developer.mozilla.org/en-US/docs/Web/API/MouseEvent/pageY) *[read-only]*
  - : The Y coordinate of the mouse pointer relative to the whole document.
- [MouseEvent.relatedTarget](Web-API-MouseEvent-relatedTarget--c5edce2a27.md) *[read-only]*
  - : The secondary target for the event, if there is one.
- [MouseEvent.screenX](Web-API-MouseEvent-screenX--ea97d91402.md) *[read-only]*
  - : The X coordinate of the mouse pointer in [screen coordinates](Web-API-CSSOM_view_API-Coordinate_systems--2f5008cfdd.md).
- [MouseEvent.screenY](https://developer.mozilla.org/en-US/docs/Web/API/MouseEvent/screenY) *[read-only]*
  - : The Y coordinate of the mouse pointer in [screen coordinates](Web-API-CSSOM_view_API-Coordinate_systems--2f5008cfdd.md).
- [MouseEvent.shiftKey](https://developer.mozilla.org/en-US/docs/Web/API/MouseEvent/shiftKey) *[read-only]*
  - : Returns `true` if the <kbd>shift</kbd> key was down when the mouse event was fired.
- [MouseEvent.mozInputSource](https://developer.mozilla.org/en-US/docs/Web/API/MouseEvent/mozInputSource) [Upstream template: non-standard_inline()] *[read-only]*
  - : The type of device that generated the event (one of the `MOZ_SOURCE_*` constants).
    This lets you, for example, determine whether a mouse event was generated by an actual mouse or by a touch event (which might affect the degree of accuracy with which you interpret the coordinates associated with the event).
- [MouseEvent.webkitForce](https://developer.mozilla.org/en-US/docs/Web/API/MouseEvent/webkitForce) [Upstream template: non-standard_inline()] *[read-only]*
  - : The amount of pressure applied when clicking.
- [MouseEvent.x](https://developer.mozilla.org/en-US/docs/Web/API/MouseEvent/x) *[read-only]*
  - : Alias for [MouseEvent.clientX](https://developer.mozilla.org/en-US/docs/Web/API/MouseEvent/clientX).
- [MouseEvent.y](https://developer.mozilla.org/en-US/docs/Web/API/MouseEvent/y) *[read-only]*
  - : Alias for [MouseEvent.clientY](https://developer.mozilla.org/en-US/docs/Web/API/MouseEvent/clientY).

## Instance methods

_This interface also inherits methods of its parents, [UIEvent](Web-API-UIEvent--e4c2b9104f.md) and [Event](Web-API-Event--dafe6b375e.md)._

- [MouseEvent.getModifierState()](https://developer.mozilla.org/en-US/docs/Web/API/MouseEvent/getModifierState)
  - : Returns the current state of the specified modifier key. See [KeyboardEvent.getModifierState()](Web-API-KeyboardEvent-getModifierState--2272adee15.md) for details.
- [MouseEvent.initMouseEvent()](https://developer.mozilla.org/en-US/docs/Web/API/MouseEvent/initMouseEvent) *[deprecated]*
  - : Initializes the value of a `MouseEvent` created. If the event has already been dispatched, this method does nothing.

## Example

This example demonstrates simulating a click (programmatically generating a click event) on a checkbox using DOM methods.
Event state (canceled or not) is then determined with the return value of method [EventTarget.dispatchEvent()](Web-API-EventTarget-dispatchEvent--82a8fc5a77.md).

### HTML

```html
<p>
  <label><input type="checkbox" id="checkbox" /> Checked</label>
</p>
<p>
  <button id="button">Click me to send a MouseEvent to the checkbox</button>
</p>
```

### JavaScript

```js
function simulateClick() {
  // Get the element to send a click event
  const cb = document.getElementById("checkbox");

  // Create a synthetic click MouseEvent
  let evt = new MouseEvent("click", {
    bubbles: true,
    cancelable: true,
    view: window,
  });

  // Send the event to the checkbox element
  cb.dispatchEvent(evt);
}
document.getElementById("button").addEventListener("click", simulateClick);
```

### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/MouseEvent)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/MouseEvent)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/MouseEvent)

## See also

- Its direct parent, [UIEvent](Web-API-UIEvent--e4c2b9104f.md)
- [PointerEvent](Web-API-PointerEvent--df12ce172a.md): For advanced pointer events, including multi-touch
