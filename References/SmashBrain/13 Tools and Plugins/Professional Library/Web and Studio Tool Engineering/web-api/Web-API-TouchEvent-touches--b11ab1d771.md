---
title: 'MDN — TouchEvent: touches property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/TouchEvent/touches
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: d42748dd60ea6e2ce6d3a49e2e23fac3fc07ebbf20698e539b7a4608efc54e09
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 210
---

# MDN — TouchEvent: touches property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Touch](Web-API-Touch--46f490316e.md) · [TouchEvent](Web-API-TouchEvent--a7e0440887.md) · [TouchList](Web-API-TouchList--2864672eaa.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/TouchEvent/touches) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/touchevent/touches/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/touchevent/touches/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.TouchEvent.touches`

## Reference text

**`touches`** is a read-only [TouchList](Web-API-TouchList--2864672eaa.md) listing
all the [Touch](Web-API-Touch--46f490316e.md) objects for touch points that are currently in contact
with the touch surface, regardless of whether or not they've changed or what their
target element was at [touchstart](https://developer.mozilla.org/en-US/docs/Web/API/Element/touchstart_event) time.

You can think of it as how many separate fingers are able to be identified as touching
the screen.

> [!NOTE]
> Touches inside the array are not necessarily ordered by order of occurrences (the
> i-th element in the array being the i-th touch that happened). You cannot assume a specific order. To determine the order of occurrences of the touches, use the `touch` object IDs.

## Value

A [TouchList](Web-API-TouchList--2864672eaa.md) listing all the [Touch](Web-API-Touch--46f490316e.md) objects for touch points that are still in contact with the touch surface, regardless of whether or not they've changed or what their target element was at `touchstart`
time.

## Examples

This example illustrates the [TouchEvent](Web-API-TouchEvent--a7e0440887.md) object's
`TouchEvent.touches` property. The `TouchEvent.touches`
property is a [TouchList](Web-API-TouchList--2864672eaa.md) object and containing a list of
[Touch](Web-API-Touch--46f490316e.md) objects for every point of contact currently touching the surface.

In following code snippet, the [touchstart](https://developer.mozilla.org/en-US/docs/Web/API/Element/touchstart_event) event handler checks the length
of the `TouchEvent.touches` list to determine the number of touch points
that were activated and then invokes different handlers depending on the number of touch
points.

```js
someElement.addEventListener("touchstart", (e) => {
  // Invoke the appropriate handler depending on the
  // number of touch points.
  switch (e.touches.length) {
    case 1:
      handle_one_touch(e);
      break;
    case 2:
      handle_two_touches(e);
      break;
    case 3:
      handle_three_touches(e);
      break;
    default:
      console.log("Not supported");
      break;
  }
});
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/TouchEvent/touches)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/TouchEvent/touches)
