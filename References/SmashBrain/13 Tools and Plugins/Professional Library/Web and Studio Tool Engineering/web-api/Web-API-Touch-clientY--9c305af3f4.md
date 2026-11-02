---
title: 'MDN — Touch: clientY property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Touch/clientY
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 9f7239de094b916cc19536c2b00d37e1999ac36dd497746bcf4b1f2d0a1b7d4e
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 165
---

# MDN — Touch: clientY property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Touch](Web-API-Touch--46f490316e.md) · [Touch: clientX property](Web-API-Touch-clientX--b42f73d190.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Touch/clientY) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/touch/clienty/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/touch/clienty/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.Touch.clientY`

## Reference text

The **`Touch.clientY`** read-only property returns the Y
coordinate of the touch point relative to the browser's viewport, not including any
scroll offset.

## Value

A `double` floating point value representing the Y coordinate of the touch point
relative to the viewport, not including any scroll offset.

## Examples

This example illustrates using the [Touch](Web-API-Touch--46f490316e.md) object's
[Touch.clientX](Web-API-Touch-clientX--b42f73d190.md) and `Touch.clientY` properties. The
[Touch.clientX](Web-API-Touch-clientX--b42f73d190.md) property is the horizontal coordinate of a touch point
relative to the browser's viewport excluding any scroll offset. The
`Touch.clientY` property is the vertical coordinate of the touch point
relative to the browser's viewport excluding any scroll offset.

In this example, we assume the user initiates a touch on an element with an id of
`source`, moves within the element or out of the element and then releases
contact with the surface. When the [touchend](https://developer.mozilla.org/en-US/docs/Web/API/Element/touchend_event)
event handler is invoked, the changes in the [Touch.clientX](Web-API-Touch-clientX--b42f73d190.md) and
`Touch.clientY` coordinates, from the starting touch point to the ending
touch point, are calculated.

```js
// Register touchstart and touchend listeners for element 'source'
const src = document.getElementById("source");
let clientX;
let clientY;

src.addEventListener("touchstart", (e) => {
  // Cache the client X/Y coordinates
  clientX = e.touches[0].clientX;
  clientY = e.touches[0].clientY;
});

src.addEventListener("touchend", (e) => {
  let deltaX;
  let deltaY;

  // Compute the change in X and Y coordinates.
  // The first touch point in the changedTouches
  // list is the touch point that was just removed from the surface.
  deltaX = e.changedTouches[0].clientX - clientX;
  deltaY = e.changedTouches[0].clientY - clientY;

  // Process the data…
});
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Touch/clientY)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Touch/clientY)
