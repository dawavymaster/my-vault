---
title: 'MDN — Touch: clientX property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Touch/clientX
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: c73854ab686e760dd6d4bf425f1c8ea5f8b7249e31c0aeee758e39447ab6172f
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 163
---

# MDN — Touch: clientX property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Touch](Web-API-Touch--46f490316e.md) · [Touch: clientY property](Web-API-Touch-clientY--9c305af3f4.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Touch/clientX) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/touch/clientx/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/touch/clientx/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.Touch.clientX`

## Reference text

The `Touch.clientX` read-only property returns the X coordinate of the touch
point relative to the viewport, not including any scroll offset.

## Value

A `double` floating point value representing the X coordinate of the touch point
relative to the viewport, not including any scroll offset.

## Examples

This example illustrates using the [Touch](Web-API-Touch--46f490316e.md) object's
`Touch.clientX` and [Touch.clientY](Web-API-Touch-clientY--9c305af3f4.md) properties. The
`Touch.clientX` property is the horizontal coordinate of a touch point
relative to the browser's viewport excluding any scroll offset. The
[Touch.clientY](Web-API-Touch-clientY--9c305af3f4.md) property is the vertical coordinate of the touch point
relative to the browser's viewport excluding any scroll offset.

In this example, we assume the user initiates a touch on an element with an id of
`source`, moves within the element or out of the element and then releases
contact with the surface. When the [touchend](https://developer.mozilla.org/en-US/docs/Web/API/Element/touchend_event)
event handler is invoked, the changes in the `Touch.clientX` and
[Touch.clientY](Web-API-Touch-clientY--9c305af3f4.md) coordinates, from the starting touch point to the ending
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

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Touch/clientX)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Touch/clientX)
