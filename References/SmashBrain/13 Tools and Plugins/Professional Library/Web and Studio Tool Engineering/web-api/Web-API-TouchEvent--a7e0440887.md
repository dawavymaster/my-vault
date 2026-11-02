---
title: MDN — TouchEvent
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/TouchEvent
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: a7ecd67e271a931b0f0fe3628b821915b473c4bb7219bf82e69bfa12c233b675
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 849
---

# MDN — TouchEvent

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Element](Web-API-Element--269bf6482f.md) · [Element: touchcancel event](Web-API-Element-touchcancel_event--bff648eaa3.md) · [Event](Web-API-Event--dafe6b375e.md) · [Event: preventDefault() method](Web-API-Event-preventDefault--09dc14c50e.md) · [Touch](Web-API-Touch--46f490316e.md) · [TouchEvent: TouchEvent() constructor](Web-API-TouchEvent-TouchEvent--62327bd272.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/TouchEvent) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/touchevent/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/touchevent/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.TouchEvent`

## Reference text

The **`TouchEvent`** interface represents an [UIEvent](Web-API-UIEvent--e4c2b9104f.md) which is sent when the state of contacts with a touch-sensitive surface changes. This surface can be a touch screen or trackpad, for example. The event can describe one or more points of contact with the screen and includes support for detecting movement, addition and removal of contact points, and so forth.

Touches are represented by the [Touch](Web-API-Touch--46f490316e.md) object; each touch is described by a position, size and shape, amount of pressure, and target element. Lists of touches are represented by [TouchList](Web-API-TouchList--2864672eaa.md) objects.

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/TouchEvent)

## Constructor

- [TouchEvent()](Web-API-TouchEvent-TouchEvent--62327bd272.md)
  - : Creates a `TouchEvent` object.

## Instance properties

_This interface inherits properties from its parent, [UIEvent](Web-API-UIEvent--e4c2b9104f.md) and [Event](Web-API-Event--dafe6b375e.md)._

- [TouchEvent.altKey](https://developer.mozilla.org/en-US/docs/Web/API/TouchEvent/altKey) *[read-only]*
  - : A Boolean value indicating whether or not the alt key was down when the touch event was fired.
- [TouchEvent.changedTouches](Web-API-TouchEvent-changedTouches--3567a1b834.md) *[read-only]*
  - : A [TouchList](Web-API-TouchList--2864672eaa.md) of all the [Touch](Web-API-Touch--46f490316e.md) objects representing individual points of contact whose states changed between the previous touch event and this one.
- [TouchEvent.ctrlKey](https://developer.mozilla.org/en-US/docs/Web/API/TouchEvent/ctrlKey) *[read-only]*
  - : A Boolean value indicating whether or not the control key was down when the touch event was fired.
- [TouchEvent.metaKey](https://developer.mozilla.org/en-US/docs/Web/API/TouchEvent/metaKey) *[read-only]*
  - : A Boolean value indicating whether or not the meta key was down when the touch event was fired.
- [TouchEvent.shiftKey](https://developer.mozilla.org/en-US/docs/Web/API/TouchEvent/shiftKey) *[read-only]*
  - : A Boolean value indicating whether or not the shift key was down when the touch event was fired.
- [TouchEvent.targetTouches](Web-API-TouchEvent-targetTouches--540ae7c2b7.md) *[read-only]*
  - : A [TouchList](Web-API-TouchList--2864672eaa.md) of all the [Touch](Web-API-Touch--46f490316e.md) objects that are both currently in contact with the touch surface **and** were also started on the same element that is the target of the event.
- [TouchEvent.touches](Web-API-TouchEvent-touches--b11ab1d771.md) *[read-only]*
  - : A [TouchList](Web-API-TouchList--2864672eaa.md) of all the [Touch](Web-API-Touch--46f490316e.md) objects representing all current points of contact with the surface, regardless of target or changed status.
- [TouchEvent.rotation](https://developer.mozilla.org/en-US/docs/Web/API/TouchEvent/rotation) [Upstream template: non-standard_inline()] *[read-only]*
  - : Change in rotation (in degrees) since the event's beginning. Positive values indicate clockwise rotation; negative values indicate counterclockwise rotation. Initial value: `0.0`.
- [TouchEvent.scale](https://developer.mozilla.org/en-US/docs/Web/API/TouchEvent/scale) [Upstream template: non-standard_inline()] *[read-only]*
  - : Distance between two digits since the event's beginning. Expressed as a floating-point multiple of the initial distance between the digits at the beginning of the event. Values below 1.0 indicate an inward pinch (zoom out). Values above 1.0 indicate an outward unpinch (zoom in). Initial value: `1.0`.

## Touch event types

There are several types of event that can be fired to indicate that touch-related changes have occurred. You can determine which of these has happened by looking at the event's [TouchEvent.type](https://developer.mozilla.org/en-US/docs/Web/API/event/type) property.

- [touchstart](https://developer.mozilla.org/en-US/docs/Web/API/Element/touchstart_event)
  - : Sent when the user places a touch point on the touch surface.
    The event's target will be the [element](Web-API-Element--269bf6482f.md) in which the touch occurred.
- [touchend](https://developer.mozilla.org/en-US/docs/Web/API/Element/touchend_event)
  - : Sent when the user removes a touch point from the surface;
    that is, when they lift a finger or stylus from the surface.
    This is also sent
    if the touch point moves off the edge of the surface;
    for example, if the user's finger slides off the edge of the screen.

    The event's target is the same [element](Web-API-Element--269bf6482f.md)
    that received the `touchstart` event
    corresponding to the touch point,
    even if the touch point has moved outside that element.

    The touch point (or points)
    that were removed from the surface
    can be found in the [TouchList](Web-API-TouchList--2864672eaa.md)
    specified by the `changedTouches` attribute.

- [touchmove](https://developer.mozilla.org/en-US/docs/Web/API/Element/touchmove_event)
  - : Sent when the user moves a touch point along the surface.
    The event's target is the same [element](Web-API-Element--269bf6482f.md)
    that received the `touchstart` event corresponding to the touch point,
    even if the touch point has moved outside that element.

    This event is also sent
    if the values of the radius, rotation angle, or force attributes of a touch point change.

    > [!NOTE]
    > The rate at which `touchmove` events is sent is browser-specific, and may also vary depending on the capability of the user's hardware. You must not rely on a specific granularity of these events.

- [touchcancel](Web-API-Element-touchcancel_event--bff648eaa3.md)
  - : Sent when a touch point has been disrupted in some way.
    There are several possible reasons why this might happen
    (and the exact reasons will vary from device to device, as well as browser to browser):
    - An event of some kind occurred that canceled the touch; this might happen if a modal alert pops up during the interaction.
    - The touch point has left the document window and moved into the browser's UI area, a plug-in, or other external content.
    - The user has placed more touch points on the screen than can be supported, in which case the earliest [Touch](Web-API-Touch--46f490316e.md) in the [TouchList](Web-API-TouchList--2864672eaa.md) gets canceled.

### Using with addEventListener() and preventDefault()

It's important to note that in many cases, both touch and mouse events get sent (in order to let non-touch-specific code still interact with the user). If you use touch events, you should call [preventDefault()](Web-API-Event-preventDefault--09dc14c50e.md) to keep the mouse event from being sent as well.

The exception to this is Chrome, starting with version 56 (desktop, Chrome for Android, and Android webview), where the default value for the `passive` option for [touchstart](https://developer.mozilla.org/en-US/docs/Web/API/Element/touchstart_event) and [touchmove](https://developer.mozilla.org/en-US/docs/Web/API/Element/touchmove_event) is `true` and calls to [preventDefault()](Web-API-Event-preventDefault--09dc14c50e.md) will have no effect. To override this behavior, you need to set the `passive` option to `false`, after which calling [preventDefault()](Web-API-Event-preventDefault--09dc14c50e.md) will work as specified. The change to treat listeners as `passive` by default prevents the listener from blocking page rendering while a user is scrolling. A demo is available on the [Chrome Developer](https://developer.chrome.com/blog/passive-event-listeners/) site.

## Example

See the [example on the main Touch events article](Web-API-Touch_events--71ec322369.md).

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/TouchEvent)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/TouchEvent)

## See also

- [Touch events](Web-API-Touch_events--71ec322369.md)
- [GestureEvent](https://developer.mozilla.org/en-US/docs/Web/API/GestureEvent)
