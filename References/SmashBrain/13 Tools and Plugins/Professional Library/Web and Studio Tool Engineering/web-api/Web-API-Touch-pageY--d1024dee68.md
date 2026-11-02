---
title: 'MDN — Touch: pageY property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Touch/pageY
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 1e2c1780feab479a817fe4b2d43ff8e1df956f725099c6784e5809f1d55a9ad9
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 157
---

# MDN — Touch: pageY property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Touch](Web-API-Touch--46f490316e.md) · [Touch: pageX property](Web-API-Touch-pageX--d872e21cce.md) · [TouchEvent: changedTouches property](Web-API-TouchEvent-changedTouches--3567a1b834.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Touch/pageY) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/touch/pagey/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/touch/pagey/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.Touch.pageY`

## Reference text

The **`Touch.pageY`** read-only property returns the Y
coordinate of the touch point relative to the viewport, including any scroll offset.

## Value

A `double` floating point value representing the Y coordinate of the touch point
relative to the viewport, including any scroll offset.

## Examples

This example illustrates how to access the [Touch](Web-API-Touch--46f490316e.md) object's
[Touch.pageX](Web-API-Touch-pageX--d872e21cce.md) and `Touch.pageY` properties. The
[Touch.pageX](Web-API-Touch-pageX--d872e21cce.md) property is the horizontal coordinate of a touch point
relative to the viewport (in CSS pixels), including any scroll offset. The
`Touch.pageY` property is the vertical coordinate of a touch point relative
to the viewport (in CSS pixels), including any scroll offset.

In following simple code snippet, we assume the user initiates one or more touch
contacts on the `source` element, moves the touch points and then releases
all contacts with the surface. When the [touchmove](https://developer.mozilla.org/en-US/docs/Web/API/Element/touchmove_event) event handler is invoked,
each touch point's [Touch.pageX](Web-API-Touch-pageX--d872e21cce.md) and `Touch.pageY` coordinates
are accessed via the event's [TouchEvent.changedTouches](Web-API-TouchEvent-changedTouches--3567a1b834.md) list.

```js
// Register a touchmove listeners for the 'source' element
const src = document.getElementById("source");

src.addEventListener("touchmove", (e) => {
  // Iterate through the touch points that have moved and log each
  // of the pageX/Y coordinates. The unit of each coordinate is CSS pixels.
  for (let i = 0; i < e.changedTouches.length; i++) {
    console.log(`touchpoint[${i}].pageX = ${e.changedTouches[i].pageX}`);
    console.log(`touchpoint[${i}].pageY = ${e.changedTouches[i].pageY}`);
  }
});
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Touch/pageY)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Touch/pageY)
