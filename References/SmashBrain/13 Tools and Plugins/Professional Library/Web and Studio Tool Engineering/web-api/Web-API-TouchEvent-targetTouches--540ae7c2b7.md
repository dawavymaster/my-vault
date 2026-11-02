---
title: 'MDN — TouchEvent: targetTouches property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/TouchEvent/targetTouches
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: f9e791f66d7eb2f932cb8956403c3e3082a3dfe433dc445278f156c53f121851
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 157
---

# MDN — TouchEvent: targetTouches property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Element](Web-API-Element--269bf6482f.md) · [Touch](Web-API-Touch--46f490316e.md) · [TouchEvent](Web-API-TouchEvent--a7e0440887.md) · [TouchList](Web-API-TouchList--2864672eaa.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/TouchEvent/targetTouches) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/touchevent/targettouches/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/touchevent/targettouches/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.TouchEvent.targetTouches`

## Reference text

The **`targetTouches`** read-only property is a [TouchList](Web-API-TouchList--2864672eaa.md) listing all the [Touch](Web-API-Touch--46f490316e.md) objects for touch points that are still in contact with the touch surface **and** whose [touchstart](https://developer.mozilla.org/en-US/docs/Web/API/Element/touchstart_event) event occurred inside the same target [element](Web-API-Element--269bf6482f.md) as the current target element.

## Value

A [TouchList](Web-API-TouchList--2864672eaa.md) listing all the [Touch](Web-API-Touch--46f490316e.md) objects for touch points that are still in contact with the touch surface **and** whose `touchstart` event occurred inside the same target [element](Web-API-Element--269bf6482f.md) as the current target element.

## Examples

This example illustrates the [TouchEvent](Web-API-TouchEvent--a7e0440887.md) object's `TouchEvent.targetTouches` property. The `TouchEvent.targetTouches` property is a [TouchList](Web-API-TouchList--2864672eaa.md) object that includes those TPs that are currently touching the surface _and_ started on the element that is the target of the current event. As such, the `targetTouches` list is a strict subset of the `touches` list.

In following code snippet, the function compares the length of the `touches` list to the length of the `targetTouches` list and returns `true` if the lengths are the same and returns `false` otherwise.

```js
function touchesInTarget(ev) {
  // Return true if all of the touches are within the target element;
  // otherwise return false.
  return ev.touches.length === ev.targetTouches.length;
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/TouchEvent/targetTouches)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/TouchEvent/targetTouches)
