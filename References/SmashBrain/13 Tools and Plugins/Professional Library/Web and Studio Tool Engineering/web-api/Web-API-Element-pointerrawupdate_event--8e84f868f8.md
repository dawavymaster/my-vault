---
title: 'MDN — Element: pointerrawupdate event'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Element/pointerrawupdate_event
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: bec65ba0a21ee9800e950a0c3c806cc6fdbe73b87b4474a3686ddbae89a4912e
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 327
---

# MDN — Element: pointerrawupdate event

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Event bubbling](../learn_web_development/Learn_web_development-Core-Scripting-Event_bubbling--b1228c72ad.md) · [Element: pointercancel event](Web-API-Element-pointercancel_event--a6a629fcce.md) · [Element: pointerdown event](Web-API-Element-pointerdown_event--c56a6068bc.md) · [Element: pointermove event](Web-API-Element-pointermove_event--ffd02d57ee.md) · [Event](Web-API-Event--dafe6b375e.md) · [Event: cancelable property](Web-API-Event-cancelable--d4f5d465e5.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Element/pointerrawupdate_event) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/element/pointerrawupdate_event/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/element/pointerrawupdate_event/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-event`
- browser-compat: `api.Element.pointerrawupdate_event`

## Reference text

*[secure context required]*

The **`pointerrawupdate`** event is fired when a pointer changes any properties that don't fire [pointerdown](Web-API-Element-pointerdown_event--c56a6068bc.md) or [pointerup](https://developer.mozilla.org/en-US/docs/Web/API/Element/pointerup_event) events.
See [pointermove](Web-API-Element-pointermove_event--ffd02d57ee.md) for a list of these properties.

The `pointerrawupdate` event may have coalesced events if there is already another `pointerrawupdate` event with the same pointer ID that hasn't been dispatched in the event loop.
If events are coalesced, the `target` of the dispatched event is the same as the last coalesced one.
For information on coalesced events, see the [PointerEvent.getCoalescedEvents()](https://developer.mozilla.org/en-US/docs/Web/API/PointerEvent/getCoalescedEvents) documentation.

The difference between `pointerrawupdate` and [pointermove](Web-API-Element-pointermove_event--ffd02d57ee.md) is in their firing frequency.
A browser may delay `pointermove` events to improve performance, while `pointerrawupdate` events are dispatched as soon and as frequently as the browser can produce them.
Both event types coalesce, but `pointerrawupdate` coalesces less, so its listeners run more often.
Any single event carries the same property values either way, so `pointerrawupdate` is not more precise in space or time than the `pointermove` event covering the same movement.

`pointerrawupdate` is therefore intended for applications that need lower-latency input handling than `pointermove` offers, such as drawing or dragging that would otherwise visibly lag behind the pointer.
Because the events arrive more often, an application that keeps up with them can also feel smoother.
However, because listening to `pointerrawupdate` events can affect performance, you should add these listeners only if your JavaScript needs high-frequency events and can handle them as quickly as they are dispatched.
An application that cannot keep up will feel less responsive rather than more, so heavy optimization inside the event listener is needed.
For most use cases, other pointer event types should suffice.

This event [bubbles](../learn_web_development/Learn_web_development-Core-Scripting-Event_bubbling--b1228c72ad.md) and is [composed](Web-API-Event-composed--ccdec89d25.md), but is not [cancelable](Web-API-Event-cancelable--d4f5d465e5.md) and has no default action.

## Syntax

Use the event name in methods like [addEventListener()](Web-API-EventTarget-addEventListener--62919e8c7d.md), or set an event handler property.

```js-nolint
addEventListener("pointerrawupdate", (event) => { })

onpointerrawupdate = (event) => { }
```

## Event type

A [PointerEvent](Web-API-PointerEvent--df12ce172a.md). Inherits from [Event](Web-API-Event--dafe6b375e.md).

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Element/pointerrawupdate_event)

## Example

```js
canvas.addEventListener("pointerrawupdate", (event) => {
  const events = event.getCoalescedEvents();
  if (events.length > 1) {
    console.log("Coalesced events:", events.length);
    for (const coalescedEvent of events) {
      // Do something with the coalesced events.
    }
  } else {
    // Do something with the event.
    console.log("Raw event", event);
  }
});
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Element/pointerrawupdate_event)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Element/pointerrawupdate_event)

## See also

- Related events
  - [gotpointercapture](https://developer.mozilla.org/en-US/docs/Web/API/Element/gotpointercapture_event)
  - [lostpointercapture](https://developer.mozilla.org/en-US/docs/Web/API/Element/lostpointercapture_event)
  - [pointerover](https://developer.mozilla.org/en-US/docs/Web/API/Element/pointerover_event)
  - [pointerenter](https://developer.mozilla.org/en-US/docs/Web/API/Element/pointerenter_event)
  - [pointerdown](Web-API-Element-pointerdown_event--c56a6068bc.md)
  - [pointermove](Web-API-Element-pointermove_event--ffd02d57ee.md)
  - [pointerup](https://developer.mozilla.org/en-US/docs/Web/API/Element/pointerup_event)
  - [pointercancel](Web-API-Element-pointercancel_event--a6a629fcce.md)
  - [pointerout](https://developer.mozilla.org/en-US/docs/Web/API/Element/pointerout_event)
  - [pointerleave](https://developer.mozilla.org/en-US/docs/Web/API/Element/pointerleave_event)
