---
title: MDN — Coordinate systems
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/CSSOM_view_API/Coordinate_systems
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: c6a9c6e74a23488ce67747b14adea315c6c4a779d38b8c4d1292006c394eea45
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 1074
---

# MDN — Coordinate systems

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Viewport](../glossary/Glossary-Viewport--80a2af57d9.md) · [Document](Web-API-Document--50ea3a2869.md) · [Element: mouseenter event](Web-API-Element-mouseenter_event--810d951d8f.md) · [Element: mouseleave event](Web-API-Element-mouseleave_event--1ecb9a2bd3.md) · [Element: mousemove event](Web-API-Element-mousemove_event--91b7a9afc4.md) · [EventTarget: addEventListener() method](Web-API-EventTarget-addEventListener--62919e8c7d.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/CSSOM_view_API/Coordinate_systems) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/cssom_view_api/coordinate_systems/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/cssom_view_api/coordinate_systems/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `guide`

## Reference text

[MDN DefaultAPISidebar — CSSOM view API](https://developer.mozilla.org/en-US/docs/Web/API/CSSOM_view_API/Coordinate_systems)

When specifying the location of a pixel in a graphics context (just like when specifying coordinate systems in [algebra](https://en.wikipedia.org/wiki/Algebra)), its position is defined relative to a fixed point in the context. This fixed point is called the [origin](https://en.wikipedia.org/wiki/Origin_(mathematics)). The position is specified as the number of pixels offset from the origin along each dimension of the context.

This guide describes the standard coordinate systems used by the CSS object model. These are generally only different in terms of where their origin is located.

## Dimensions

In the coordinate systems used by web technologies, the horizontal offset is called the _x-coordinate_, where a negative value indicates a position to the left of the origin and a positive value is to the right of the origin. The _y-coordinate_ specifies the vertical offset, with a negative value being above the origin and a positive value being below the origin.

On the web, the default origin is the _top_-left corner of a given context (with positive y-coordinate values being below the origin). Note that this is unlike most mathematical models, where the origin is at the _bottom_-left corner, with positive y-coordinate values being above the origin.

When using the third dimension to layer objects from front to back, we use the **z-axis**. The z-axis runs from the viewer to the screen's surface. The CSS [z-index](../web-css/Web-CSS-Reference-Properties-z-index--251e9b18fb.md) property value affects where positioned elements sit on this axis, giving the effect of moving away from or toward the viewer.

> [!NOTE]
> It's possible to change the definitions and orientations of these coordinate systems using CSS properties such as [transform](../web-css/Web-CSS-Reference-Properties-transform--5b65cb0acf.md). However, we'll only talk about the standard coordinate system for now.

## Standard CSSOM coordinate systems

There are four standard coordinate systems used by the CSS object model.
To help visualize the main systems, the following diagram shows a monitor with a browser window that contains content scrolled outside of the [viewport](../glossary/Glossary-Viewport--80a2af57d9.md).
Page content that is scrolled outside of the viewport is shown as semi-transparent above the browser window to indicate where the origin for "page" coordinates would be.
The origin of the "client", "page", and "viewport" coordinates systems are highlighted.

[Source image: A large screen with a smaller browser window rendering a web page's bottom half; the top half is shown as scrolled outside the browser viewport. The top-left corners of the screen, page, and viewport are all labeled with coordinates of 0,0.](https://developer.mozilla.org/en-US/docs/Web/API/CSSOM_view_API/Coordinate_systems/css-coords.svg)

### Offset

Coordinates specified using the "offset" model use the top-left corner of the element being examined, or on which an event has occurred.

For example, when a [mouse event](Web-API-MouseEvent--5b838f2f0a.md) occurs, the position of the mouse as specified in the event's [offsetX](https://developer.mozilla.org/en-US/docs/Web/API/MouseEvent/offsetX) and [offsetY](https://developer.mozilla.org/en-US/docs/Web/API/MouseEvent/offsetY) properties are given relative to the top-left corner of the node to which the event has been delivered. The origin is inset by the _padding edge_, the edge between the padding area and the border area.

### Viewport

The "viewport" (or "client") coordinate system uses as its origin the top-left corner of the viewport or browsing context in which the event occurred. This is the entire viewing area in which the document is presented.

On a desktop computer, for example, the [MouseEvent.clientX](https://developer.mozilla.org/en-US/docs/Web/API/MouseEvent/clientX) and [MouseEvent.clientY](https://developer.mozilla.org/en-US/docs/Web/API/MouseEvent/clientY) properties indicate the position of the mouse cursor at the moment the event occurred, relative to the top-left corner of the [window](Web-API-Window--0813be973f.md).
When using a stylus or a pointer, the [Touch.clientX](Web-API-Touch-clientX--b42f73d190.md) and [Touch.clientY](Web-API-Touch-clientY--9c305af3f4.md) coordinates in a [touch event](Web-API-TouchEvent--a7e0440887.md) are relative to the same origin.

The top-left corner of the window is always `(0, 0)`, regardless of the content of the document or any scrolling that may have been done. In other words, scrolling the document will change the viewport coordinates of a given position within the document.

### Page

The "page" coordinate system gives the position of a pixel relative to the top-left corner of the entire rendered [Document](Web-API-Document--50ea3a2869.md).
That means that a point in an element within the document will have the same coordinates after the user scrolls horizontally or vertically in the document unless the element moves via layout changes.

Mouse events' [pageX](Web-API-MouseEvent-pageX--151893a832.md) and [pageY](https://developer.mozilla.org/en-US/docs/Web/API/MouseEvent/pageY) properties provide the position of the mouse at the time the event was generated, given relative to the top-left corner of the document.
[Touch.pageX](Web-API-Touch-pageX--d872e21cce.md) and [Touch.pageY](Web-API-Touch-pageY--d1024dee68.md) coordinates in a [touch event](Web-API-TouchEvent--a7e0440887.md) are relative to the same origin.

### Screen

Finally, we come to the "screen" model where the origin is the top-left corner of the user's screen space.
Each point in this coordinate system represents a single logical pixel, and so values increment and decrement by integer values along each axis.
The position of a given point within a document will change if the containing window is moved, for example, or if the user's screen geometry changes (by changing display resolution or by adding or removing monitors to their system).

The [MouseEvent.screenX](Web-API-MouseEvent-screenX--ea97d91402.md) and [MouseEvent.screenY](https://developer.mozilla.org/en-US/docs/Web/API/MouseEvent/screenY) properties give the coordinates of a mouse event's position relative to the screen's origin.
[Touch.screenX](https://developer.mozilla.org/en-US/docs/Web/API/Touch/screenX) and [Touch.screenY](https://developer.mozilla.org/en-US/docs/Web/API/Touch/screenY) coordinates in a [touch event](Web-API-TouchEvent--a7e0440887.md) are relative to the same origin.

## Example

Let's take a look at an example that logs mouse coordinates in an element.
Whenever the mouse enters, moves around inside, or exits the inner box, the events are handled by logging the current mouse coordinates in each of the four available systems.

### JavaScript

For the JavaScript, the code sets up the event handlers on the inner box by calling [addEventListener()](Web-API-EventTarget-addEventListener--62919e8c7d.md) for each of the types [mouseenter](Web-API-Element-mouseenter_event--810d951d8f.md), [mousemove](Web-API-Element-mousemove_event--91b7a9afc4.md), and [mouseleave](Web-API-Element-mouseleave_event--1ecb9a2bd3.md).
For each of the events, we're calling the `setCoords()` function which sets the inner text of the `<p>` element with the coordinates for each system.

```js
const log = document.querySelector(".log");
const inner = document.querySelector(".inner");

function setCoords(e) {
  log.innerText = `
    Offset X/Y: ${e.offsetX}, ${e.offsetY}
    Viewport X/Y: ${e.clientX}, ${e.clientY}
    Page X/Y: ${e.pageX}, ${e.pageY}
    Screen X/Y: ${e.screenX}, ${e.screenY}`;
}

inner.addEventListener("mousemove", setCoords);
inner.addEventListener("mouseenter", setCoords);
inner.addEventListener("mouseleave", setCoords);
```

### HTML

The HTML contains a `<p>` with the `"log"` class, which displays the data from the mouse events.

```html
<div class="outer">
  <div class="inner">
    <p class="log">Mouse over this section to view coordinates</p>
  </div>
</div>
```

### CSS

The class `"outer"` for the containing box is intentionally too wide to view the effects of mouse coordinates when the content is scrolled.
The `"inner"` paragraph is where mouse events are tracked and logged.

```css
.outer {
  width: 1000px;
}

.inner {
  font-family: monospace;
  position: relative;
  width: 500px;
  height: 150px;
  top: 25px;
  left: 100px;
  background-color: darkblue;
  color: white;
  cursor: crosshair;
  user-select: none;
}

.log {
  position: relative;
  width: 100%;
  text-align: center;
}
```

### Result

Here you can see the results in action. As you mouse in and around the blue box, watch the values of the mouse's X and Y coordinates change in the various coordinate systems.

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/CSSOM_view_API/Coordinate_systems)

## See also

- [Viewport concepts](../web-css/Web-CSS-Guides-CSSOM_view-Viewport_concepts--56b832496b.md)
- [Using CSS transforms](../web-css/Web-CSS-Guides-Transforms-Using--ad5981b56f.md): how to alter a coordinate system
- Coordinates of a [MouseEvent](Web-API-MouseEvent--5b838f2f0a.md):
  - [MouseEvent.offsetX](https://developer.mozilla.org/en-US/docs/Web/API/MouseEvent/offsetX) and [MouseEvent.offsetY](https://developer.mozilla.org/en-US/docs/Web/API/MouseEvent/offsetY)
  - [MouseEvent.clientX](https://developer.mozilla.org/en-US/docs/Web/API/MouseEvent/clientX) and [MouseEvent.clientY](https://developer.mozilla.org/en-US/docs/Web/API/MouseEvent/clientY)
  - [MouseEvent.pageX](Web-API-MouseEvent-pageX--151893a832.md) and [MouseEvent.pageY](https://developer.mozilla.org/en-US/docs/Web/API/MouseEvent/pageY)
  - [MouseEvent.screenX](Web-API-MouseEvent-screenX--ea97d91402.md) and [MouseEvent.screenY](https://developer.mozilla.org/en-US/docs/Web/API/MouseEvent/screenY)

- Coordinates of a [Touch](Web-API-Touch--46f490316e.md):
  - [Touch.clientX](Web-API-Touch-clientX--b42f73d190.md) and [Touch.clientY](Web-API-Touch-clientY--9c305af3f4.md)
  - [Touch.pageX](Web-API-Touch-pageX--d872e21cce.md) and [Touch.pageY](Web-API-Touch-pageY--d1024dee68.md)
  - [Touch.screenX](https://developer.mozilla.org/en-US/docs/Web/API/Touch/screenX) and [Touch.screenY](https://developer.mozilla.org/en-US/docs/Web/API/Touch/screenY)
