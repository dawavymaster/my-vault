---
title: MDN — WheelEvent
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/WheelEvent
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: d101f2e539badca662d4de3357e1410ca7e272e0c1d4be166edbce0c322931ea
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 282
---

# MDN — WheelEvent

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Element: scroll event](Web-API-Element-scroll_event--e0fdf572f6.md) · [Element: wheel event](Web-API-Element-wheel_event--4e1097ed75.md) · [Event](Web-API-Event--dafe6b375e.md) · [MouseEvent](Web-API-MouseEvent--5b838f2f0a.md) · [UIEvent](Web-API-UIEvent--e4c2b9104f.md) · [WheelEvent: WheelEvent() constructor](Web-API-WheelEvent-WheelEvent--0340a2cf2d.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/WheelEvent) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/wheelevent/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/wheelevent/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.WheelEvent`

## Reference text

The **`WheelEvent`** interface represents events that occur due to the user moving a mouse wheel or similar input device.

> [!NOTE]
> This is the standard wheel event interface to use. Old versions of browsers implemented the non-standard and non-cross-browser-compatible `MouseWheelEvent` and [MouseScrollEvent](https://developer.mozilla.org/en-US/docs/Web/API/MouseScrollEvent) interfaces. Use this interface and avoid the non-standard ones.

Don't confuse the `wheel` event with the [scroll](Web-API-Element-scroll_event--e0fdf572f6.md) event:

- A `wheel` event doesn't necessarily dispatch a `scroll` event. For example, the element may be unscrollable at all. Zooming actions using the wheel or trackpad also fire `wheel` events.
- A `scroll` event isn't necessarily triggered by a `wheel` event. Elements can also be scrolled by using the keyboard, dragging a scrollbar, or using JavaScript.
- Even when the `wheel` event does trigger scrolling, the `delta*` values in the `wheel` event don't necessarily reflect the content's scrolling direction.

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/WheelEvent)

## Constructor

- [WheelEvent()](Web-API-WheelEvent-WheelEvent--0340a2cf2d.md)
  - : Creates a `WheelEvent` object.

## Instance properties

_This interface inherits properties from its ancestors, [MouseEvent](Web-API-MouseEvent--5b838f2f0a.md), [UIEvent](Web-API-UIEvent--e4c2b9104f.md), and [Event](Web-API-Event--dafe6b375e.md)._

- [WheelEvent.deltaX](https://developer.mozilla.org/en-US/docs/Web/API/WheelEvent/deltaX) *[read-only]*
  - : Returns a `double` representing the horizontal scroll amount.
- [WheelEvent.deltaY](https://developer.mozilla.org/en-US/docs/Web/API/WheelEvent/deltaY) *[read-only]*
  - : Returns a `double` representing the vertical scroll amount.
- [WheelEvent.deltaZ](https://developer.mozilla.org/en-US/docs/Web/API/WheelEvent/deltaZ) *[read-only]*
  - : Returns a `double` representing the scroll amount for the z-axis.
- [WheelEvent.deltaMode](https://developer.mozilla.org/en-US/docs/Web/API/WheelEvent/deltaMode) *[read-only]*
  - : Returns an `unsigned long` representing the unit of the `delta*` values' scroll amount.
- [WheelEvent.wheelDelta](https://developer.mozilla.org/en-US/docs/Web/API/WheelEvent/wheelDelta) *[read-only]* *[deprecated]* [Upstream template: Non-standard_Inline]
  - : Returns an integer (32-bit) representing the distance in pixels.
- [WheelEvent.wheelDeltaX](https://developer.mozilla.org/en-US/docs/Web/API/WheelEvent/wheelDeltaX) *[read-only]* *[deprecated]* [Upstream template: Non-standard_Inline]
  - : Returns an integer representing the horizontal scroll amount.
- [WheelEvent.wheelDeltaY](https://developer.mozilla.org/en-US/docs/Web/API/WheelEvent/wheelDeltaY) *[read-only]* *[deprecated]* [Upstream template: Non-standard_Inline]
  - : Returns an integer representing the vertical scroll amount.

> [!NOTE]
> [Element: mousewheel event](https://developer.mozilla.org/en-US/docs/Web/API/Element/mousewheel_event) has additional documentation about the deprecated properties `wheelDelta`, `wheelDeltaX`, `wheelDeltaY`.

## Instance methods

_This interface doesn't define any specific methods, but inherits methods from its ancestors, [MouseEvent](Web-API-MouseEvent--5b838f2f0a.md), [UIEvent](Web-API-UIEvent--e4c2b9104f.md), and [Event](Web-API-Event--dafe6b375e.md)._

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/WheelEvent)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/WheelEvent)

## See also

- [wheel](Web-API-Element-wheel_event--4e1097ed75.md) event
- Interfaces replaced by this one:
  - Gecko's legacy mouse wheel event object: [MouseScrollEvent](https://developer.mozilla.org/en-US/docs/Web/API/MouseScrollEvent)
