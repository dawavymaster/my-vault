---
title: 'MDN — TouchEvent: changedTouches property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/TouchEvent/changedTouches
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: af0406078f8b8d3430d5de85c527c5c78ea97a028fbce047981a710e1ce792c4
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 163
---

# MDN — TouchEvent: changedTouches property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Element: touchcancel event](Web-API-Element-touchcancel_event--bff648eaa3.md) · [Touch](Web-API-Touch--46f490316e.md) · [TouchEvent](Web-API-TouchEvent--a7e0440887.md) · [TouchList](Web-API-TouchList--2864672eaa.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/TouchEvent/changedTouches) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/touchevent/changedtouches/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/touchevent/changedtouches/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.TouchEvent.changedTouches`

## Reference text

The **`changedTouches`** read-only property is a [TouchList](Web-API-TouchList--2864672eaa.md) whose touch points ([Touch](Web-API-Touch--46f490316e.md) objects) varies depending on the event type, as follows:

- For the [touchstart](https://developer.mozilla.org/en-US/docs/Web/API/Element/touchstart_event) event, it is a list of the touch points that became active with the current event.
- For the [touchmove](https://developer.mozilla.org/en-US/docs/Web/API/Element/touchmove_event) event, it is a list of the touch points that have changed since the last event.
- For the [touchend](https://developer.mozilla.org/en-US/docs/Web/API/Element/touchend_event) and [touchcancel](Web-API-Element-touchcancel_event--bff648eaa3.md) events, it is a list of the touch points that have been removed from the surface (that is, the set of touch points corresponding to fingers no longer touching the surface).

## Value

A [TouchList](Web-API-TouchList--2864672eaa.md) whose [Touch](Web-API-Touch--46f490316e.md) objects include all the touch points that contributed to this touch event.

## Examples

This example illustrates the [TouchEvent](Web-API-TouchEvent--a7e0440887.md) object's `TouchEvent.changedTouches` property. The `TouchEvent.changedTouches` property is a [TouchList](Web-API-TouchList--2864672eaa.md) object that contains one [Touch](Web-API-Touch--46f490316e.md) object for each touch point which contributed to the event.

In following code snippet, the [touchmove](https://developer.mozilla.org/en-US/docs/Web/API/Element/touchmove_event) event handler iterates through the `changedTouches` list and prints the identifier of each touch point that changed since the last event.

```js
someElement.addEventListener("touchmove", (e) => {
  // Iterate through the list of touch points that changed
  // since the last event and print each touch point's identifier.
  for (let i = 0; i < e.changedTouches.length; i++) {
    console.log(
      `changedTouches[${i}].identifier = ${e.changedTouches[i].identifier}`,
    );
  }
});
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/TouchEvent/changedTouches)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/TouchEvent/changedTouches)
