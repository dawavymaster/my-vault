---
title: 'MDN — Element: pointermove event'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Element/pointermove_event
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 1b185d54965494fc4b32f35d0d0981a543d22bc32438ab0bb51942bee2b9d0fb
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 313
---

# MDN — Element: pointermove event

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Element: mousemove event](Web-API-Element-mousemove_event--91b7a9afc4.md) · [Element: pointercancel event](Web-API-Element-pointercancel_event--a6a629fcce.md) · [Element: pointerdown event](Web-API-Element-pointerdown_event--c56a6068bc.md) · [Element: pointerrawupdate event](Web-API-Element-pointerrawupdate_event--8e84f868f8.md) · [Event](Web-API-Event--dafe6b375e.md) · [EventTarget: addEventListener() method](Web-API-EventTarget-addEventListener--62919e8c7d.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Element/pointermove_event) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/element/pointermove_event/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/element/pointermove_event/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-event`
- browser-compat: `api.Element.pointermove_event`

## Reference text

The `pointermove` event is fired when a pointer changes coordinates, and the pointer has not been [canceled](Web-API-Element-pointercancel_event--a6a629fcce.md) by a browser [touch-action](../web-css/Web-CSS-Reference-Properties-touch-action--c1846504ee.md). The event is also fired when a pointer changes any of its other properties, provided the change doesn't produce some other pointer event. This includes any change to pressure, tangential pressure, tilt, twist, contact geometry (width and height), or [chorded buttons](https://w3c.github.io/pointerevents/#dfn-chorded-buttons).

The `pointermove` event may have coalesced events if there is already another `pointermove` event with the same pointer ID that hasn't been dispatched in the event loop.
If events are coalesced, the `target` of the dispatched event is the same as the last coalesced one.
For information on coalesced events, see the [PointerEvent.getCoalescedEvents()](https://developer.mozilla.org/en-US/docs/Web/API/PointerEvent/getCoalescedEvents) documentation.

This event is very similar to the [mousemove](Web-API-Element-mousemove_event--91b7a9afc4.md) event, but with more features. These events happen whether or not any pointer buttons are pressed. They can fire at a very high rate, depends on how fast the user moves the pointer, how fast the machine is, what other tasks and processes are happening, etc.

The difference between [pointerrawupdate](Web-API-Element-pointerrawupdate_event--8e84f868f8.md) and `pointermove` is in their firing frequency.
A browser may delay `pointermove` events to improve performance, while `pointerrawupdate` events are dispatched as soon and as frequently as the browser can produce them.
For most use cases, you should prefer `pointermove` to avoid performance issues.

## Syntax

Use the event name in methods like [addEventListener()](Web-API-EventTarget-addEventListener--62919e8c7d.md), or set an event handler property.

```js-nolint
addEventListener("pointermove", (event) => { })

onpointermove = (event) => { }
```

## Event type

A [PointerEvent](Web-API-PointerEvent--df12ce172a.md). Inherits from [Event](Web-API-Event--dafe6b375e.md).

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Element/pointermove_event)

## Usage notes

The event, which is of type [PointerEvent](Web-API-PointerEvent--df12ce172a.md), provides all the information you need to know about the user's interaction with the pointing device, including the position, movement distance, button states, and much more.

## Examples

To add a handler for `pointermove` events using [addEventListener()](Web-API-EventTarget-addEventListener--62919e8c7d.md):

```js
const para = document.querySelector("p");

para.addEventListener("pointermove", (event) => {
  console.log("Pointer moved");
});
```

You can also use the `onpointermove` event handler property:

```js
const para = document.querySelector("p");

para.onpointermove = (event) => {
  console.log("Pointer moved");
};
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Element/pointermove_event)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Element/pointermove_event)

## See also

- Related events
  - [gotpointercapture](https://developer.mozilla.org/en-US/docs/Web/API/Element/gotpointercapture_event)
  - [lostpointercapture](https://developer.mozilla.org/en-US/docs/Web/API/Element/lostpointercapture_event)
  - [pointerover](https://developer.mozilla.org/en-US/docs/Web/API/Element/pointerover_event)
  - [pointerenter](https://developer.mozilla.org/en-US/docs/Web/API/Element/pointerenter_event)
  - [pointerdown](Web-API-Element-pointerdown_event--c56a6068bc.md)
  - [pointerup](https://developer.mozilla.org/en-US/docs/Web/API/Element/pointerup_event)
  - [pointercancel](Web-API-Element-pointercancel_event--a6a629fcce.md)
  - [pointerout](https://developer.mozilla.org/en-US/docs/Web/API/Element/pointerout_event)
  - [pointerleave](https://developer.mozilla.org/en-US/docs/Web/API/Element/pointerleave_event)
  - [pointerrawupdate](Web-API-Element-pointerrawupdate_event--8e84f868f8.md)
  - [mousemove](Web-API-Element-mousemove_event--91b7a9afc4.md)
