---
title: 'MDN — Touch: target property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Touch/target
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: cbca991d3871577ad10bedf2a6303695d16eac38dbc9ccb88fbe31aacff4de8c
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 191
---

# MDN — Touch: target property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Element](Web-API-Element--269bf6482f.md) · [EventTarget](Web-API-EventTarget--2559768534.md) · [Touch](Web-API-Touch--46f490316e.md) · [TouchEvent: targetTouches property](Web-API-TouchEvent-targetTouches--540ae7c2b7.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Touch/target) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/touch/target/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/touch/target/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.Touch.target`

## Reference text

The read-only **`target`** property of the `Touch` interface returns the ([EventTarget](Web-API-EventTarget--2559768534.md)) on which the touch contact started when it was first placed on the surface, even if the touch point has since moved outside the interactive area of that element or even been removed from the document. Note that if the target element is removed from the document, events will still be targeted at it, and hence won't necessarily bubble up to the window or document anymore. If there is any risk of an element being removed while it is being touched, the best practice is to attach the touch listeners directly to the target.

## Value

The [EventTarget](Web-API-EventTarget--2559768534.md) the [Touch](Web-API-Touch--46f490316e.md) object applies to.

## Examples

This example illustrates how to access the [Touch](Web-API-Touch--46f490316e.md) object's `Touch.target` property. The `Touch.target` property is an [Element](Web-API-Element--269bf6482f.md) ([EventTarget](Web-API-EventTarget--2559768534.md)) on which a touch point is started when contact is first placed on the surface.

In following simple code snippet, we assume the user initiates one or more touch contacts on the `source` element. When the [touchstart](https://developer.mozilla.org/en-US/docs/Web/API/Element/touchstart_event) event handler for this element is invoked, each touch point's `Touch.target` property is accessed via the event's [TouchEvent.targetTouches](Web-API-TouchEvent-targetTouches--540ae7c2b7.md) list.

```js
// Register a touchmove listener for the 'source' element
const src = document.getElementById("source");

src.addEventListener("touchstart", (e) => {
  // Iterate through the touch points that were activated
  // for this element.
  for (let i = 0; i < e.targetTouches.length; i++) {
    console.log(`touchpoint[${i}].target = ${e.targetTouches[i].target}`);
  }
});
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Touch/target)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Touch/target)
