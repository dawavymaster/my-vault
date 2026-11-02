---
title: MDN — PointerEvent
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/PointerEvent
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 7f59b49e968ebc21ffa5be2d625072867770e9e711c49981413ebb1168fecc13
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 921
---

# MDN — PointerEvent

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Element: pointercancel event](Web-API-Element-pointercancel_event--a6a629fcce.md) · [Element: pointerdown event](Web-API-Element-pointerdown_event--c56a6068bc.md) · [Element: pointermove event](Web-API-Element-pointermove_event--ffd02d57ee.md) · [Element: pointerrawupdate event](Web-API-Element-pointerrawupdate_event--8e84f868f8.md) · [Event](Web-API-Event--dafe6b375e.md) · [Event: preventDefault() method](Web-API-Event-preventDefault--09dc14c50e.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/PointerEvent) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/pointerevent/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/pointerevent/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.PointerEvent`

## Reference text

The **`PointerEvent`** interface represents the state of a DOM event produced by a pointer such as the geometry of the contact point, the device type that generated the event, the amount of pressure that was applied on the contact surface, etc.

A _pointer_ is a hardware agnostic representation of input devices (such as a mouse, pen or contact point on a touch-enable surface). The pointer can target a specific coordinate (or set of coordinates) on the contact surface such as a screen.

A pointer's _hit test_ is the process a browser uses to determine the target element for a pointer event. Typically, this is determined by considering the pointer's location and also the visual layout of elements in a document on screen media.

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/PointerEvent)

## Constructors

- [PointerEvent()](Web-API-PointerEvent-PointerEvent--7455878d88.md)
  - : Creates a synthetic—and untrusted—`PointerEvent`.

## Instance properties

_This interface inherits properties from [MouseEvent](Web-API-MouseEvent--5b838f2f0a.md) and [Event](Web-API-Event--dafe6b375e.md)._

- [PointerEvent.altitudeAngle](Web-API-PointerEvent-altitudeAngle--21706e4f50.md) *[read-only]*
  - : Represents the angle between a transducer (a pointer or stylus) axis and the X-Y plane of a device screen.
- [PointerEvent.azimuthAngle](Web-API-PointerEvent-azimuthAngle--c0b9284234.md) *[read-only]*
  - : Represents the angle between the Y-Z plane and the plane containing both the transducer (a pointer or stylus) axis and the Y axis.
- [PointerEvent.persistentDeviceId](Web-API-PointerEvent-persistentDeviceId--18abc7e74c.md) *[read-only]*
  - : A unique identifier for the pointing device generating the `PointerEvent`.
- [PointerEvent.pointerId](Web-API-PointerEvent-pointerId--dad4d5a47e.md) *[read-only]*
  - : A unique identifier for the pointer causing the event.
- [PointerEvent.width](https://developer.mozilla.org/en-US/docs/Web/API/PointerEvent/width) *[read-only]*
  - : The width (magnitude on the X axis), in CSS pixels, of the contact geometry of the pointer.
- [PointerEvent.height](https://developer.mozilla.org/en-US/docs/Web/API/PointerEvent/height) *[read-only]*
  - : The height (magnitude on the Y axis), in CSS pixels, of the contact geometry of the pointer.
- [PointerEvent.pressure](https://developer.mozilla.org/en-US/docs/Web/API/PointerEvent/pressure) *[read-only]*
  - : The normalized pressure of the pointer input in the range `0` to `1`, where `0` and `1` represent the minimum and maximum pressure the hardware is capable of detecting, respectively.
- [PointerEvent.tangentialPressure](https://developer.mozilla.org/en-US/docs/Web/API/PointerEvent/tangentialPressure) *[read-only]*
  - : The normalized tangential pressure of the pointer input (also known as barrel pressure or [cylinder stress](https://en.wikipedia.org/wiki/Cylinder_stress)) in the range `-1` to `1`, where `0` is the neutral position of the control.
- [PointerEvent.tiltX](Web-API-PointerEvent-tiltX--4aa9ce7c4b.md) *[read-only]*
  - : The plane angle (in degrees, in the range of `-90` to `90`) between the Y–Z plane and the plane containing both the pointer (e.g., pen stylus) axis and the Y axis.
- [PointerEvent.tiltY](Web-API-PointerEvent-tiltY--aab6be4580.md) *[read-only]*
  - : The plane angle (in degrees, in the range of `-90` to `90`) between the X–Z plane and the plane containing both the pointer (e.g., pen stylus) axis and the X axis.
- [PointerEvent.twist](https://developer.mozilla.org/en-US/docs/Web/API/PointerEvent/twist) *[read-only]*
  - : The clockwise rotation of the pointer (e.g., pen stylus) around its major axis in degrees, with a value in the range `0` to `359`.
- [PointerEvent.pointerType](https://developer.mozilla.org/en-US/docs/Web/API/PointerEvent/pointerType) *[read-only]*
  - : Indicates the device type that caused the event (mouse, pen, touch, etc.).
- [PointerEvent.isPrimary](Web-API-PointerEvent-isPrimary--929f42e638.md) *[read-only]*
  - : Indicates if the pointer represents the primary pointer of this pointer type.

## Instance methods

- [PointerEvent.getCoalescedEvents()](https://developer.mozilla.org/en-US/docs/Web/API/PointerEvent/getCoalescedEvents) *[secure context required]*
  - : Returns a sequence of all `PointerEvent` instances that were coalesced into the dispatched [pointermove](Web-API-Element-pointermove_event--ffd02d57ee.md) event.
- [PointerEvent.getPredictedEvents()](https://developer.mozilla.org/en-US/docs/Web/API/PointerEvent/getPredictedEvents)
  - : Returns a sequence of `PointerEvent` instances that the browser predicts will follow the dispatched [pointermove](Web-API-Element-pointermove_event--ffd02d57ee.md) event's coalesced events.

## Pointer event types

The `PointerEvent` interface has several event types. To determine which event fired, look at the event's [type](https://developer.mozilla.org/en-US/docs/Web/API/Event/type) property.

> [!NOTE]
> It's important to note that in many cases, both pointer and mouse events get sent (in order to let non-pointer-specific code still interact with the user). If you use pointer events, you should call [preventDefault()](Web-API-Event-preventDefault--09dc14c50e.md) to keep the mouse event from being sent as well.

- [pointerover](https://developer.mozilla.org/en-US/docs/Web/API/Element/pointerover_event)
  - : This event is fired when a pointing device is moved into an element's hit test boundaries.
- [pointerenter](https://developer.mozilla.org/en-US/docs/Web/API/Element/pointerenter_event)
  - : This event is fired when a pointing device is moved into the hit test boundaries of an element or one of its descendants, including as a result of a `pointerdown` event from a device that does not support hover (see `pointerdown`). This event type is similar to `pointerover`, but differs in that it does not bubble.
- [pointerdown](Web-API-Element-pointerdown_event--c56a6068bc.md)
  - : The event is fired when a pointer becomes _active_. For mouse, it is fired when the device transitions from no buttons pressed to at least one button pressed. For touch, it is fired when physical contact is made with the digitizer. For pen, it is fired when the stylus makes physical contact with the digitizer.

    > [!NOTE]
    > For touchscreen browsers that allow [direct manipulation](https://w3c.github.io/pointerevents/#dfn-direct-manipulation), a `pointerdown` event triggers [implicit pointer capture](https://w3c.github.io/pointerevents/#dfn-implicit-pointer-capture), which causes the target to capture all subsequent pointer events as if they were occurring over the capturing target. Accordingly, `pointerover`, `pointerenter`, `pointerleave`, and `pointerout` **will not fire** as long as this capture is set. The capture can be released manually by calling [element.releasePointerCapture](https://developer.mozilla.org/en-US/docs/Web/API/element/releasePointerCapture) on the target element, or it will be implicitly released after a `pointerup` or `pointercancel` event.

- [pointermove](Web-API-Element-pointermove_event--ffd02d57ee.md)
  - : This event is fired when a pointer changes coordinates.
- [pointerrawupdate](Web-API-Element-pointerrawupdate_event--8e84f868f8.md) *[experimental]*
  - : This event is fired when any of a pointer's properties change.
- [pointerup](https://developer.mozilla.org/en-US/docs/Web/API/Element/pointerup_event)
  - : This event is fired when a pointer is no longer _active_.
- [pointercancel](Web-API-Element-pointercancel_event--a6a629fcce.md)
  - : A browser fires this event if it concludes the pointer will no longer be able to generate events (for example the related device is deactivated).
- [pointerout](https://developer.mozilla.org/en-US/docs/Web/API/Element/pointerout_event)
  - : This event is fired for several reasons including: pointing device is moved out of the hit test boundaries of an element; firing the `pointerup` event for a device that does not support hover (see `pointerup`); after firing the `pointercancel` event (see `pointercancel`); when a pen stylus leaves the hover range detectable by the digitizer.
- [pointerleave](https://developer.mozilla.org/en-US/docs/Web/API/Element/pointerleave_event)
  - : This event is fired when a pointing device is moved out of the hit test boundaries of an element. For pen devices, this event is fired when the stylus leaves the hover range detectable by the digitizer.
- [gotpointercapture](https://developer.mozilla.org/en-US/docs/Web/API/Element/gotpointercapture_event)
  - : This event is fired when an element receives pointer capture.
- [lostpointercapture](https://developer.mozilla.org/en-US/docs/Web/API/Element/lostpointercapture_event)
  - : This event is fired after pointer capture is released for a pointer.

## Example

Examples of each property, event type, and global event handler are included in their respective reference pages.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/PointerEvent)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/PointerEvent)

## See also

- [Touch events](Web-API-Touch_events--71ec322369.md)
- [GestureEvent](https://developer.mozilla.org/en-US/docs/Web/API/GestureEvent)
- [touch-action](../web-css/Web-CSS-Reference-Properties-touch-action--c1846504ee.md)
