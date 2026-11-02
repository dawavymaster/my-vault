---
title: MDN — Touch
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Touch
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: e645c159de59c9170d440bac5fbef5180e92050ce90476313fff3049fdb7f52a
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 641
---

# MDN — Touch

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Element](Web-API-Element--269bf6482f.md) · [Touch: Touch() constructor](Web-API-Touch-Touch--a799b8bc39.md) · [Touch: azimuthAngle property](Web-API-Touch-azimuthAngle--dc396fbd66.md) · [Touch: clientX property](Web-API-Touch-clientX--b42f73d190.md) · [Touch: clientY property](Web-API-Touch-clientY--9c305af3f4.md) · [Touch: force property](Web-API-Touch-force--7f4af58c14.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Touch) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/touch/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/touch/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.Touch`

## Reference text

The **`Touch`** interface represents a single contact point on a touch-sensitive device. The contact point is commonly a finger or stylus and the device may be a touchscreen or trackpad.

The [Touch.radiusX](Web-API-Touch-radiusX--f3169d6a28.md), [Touch.radiusY](https://developer.mozilla.org/en-US/docs/Web/API/Touch/radiusY), and [Touch.rotationAngle](https://developer.mozilla.org/en-US/docs/Web/API/Touch/rotationAngle) describe the area of contact between the user and the screen, the _touch area_. This can be helpful when dealing with imprecise pointing devices such as fingers. These values are set to describe an ellipse that as closely as possible matches the entire area of contact (such as the user's fingertip).

> [!NOTE]
> Many of the properties' values are hardware-dependent; for example, if the device doesn't have a way to detect the amount of pressure placed on the surface, the `force` value will always be 0. This may also be the case for `radiusX` and `radiusY`; if the hardware reports only a single point, these values will be 1.

## Constructor

- [Touch()](Web-API-Touch-Touch--a799b8bc39.md)
  - : Creates a Touch object.

## Instance properties

_This interface has no parent, and doesn't inherit or implement other properties._

### Basic properties

- [Touch.identifier](https://developer.mozilla.org/en-US/docs/Web/API/Touch/identifier) *[read-only]*
  - : Returns a unique identifier for this `Touch` object. A given touch point (say, by a finger) will have the same identifier for the duration of its movement around the surface. This lets you ensure that you're tracking the same touch all the time.
- [Touch.screenX](https://developer.mozilla.org/en-US/docs/Web/API/Touch/screenX) *[read-only]*
  - : Returns the X coordinate of the touch point relative to the left edge of the screen.
- [Touch.screenY](https://developer.mozilla.org/en-US/docs/Web/API/Touch/screenY) *[read-only]*
  - : Returns the Y coordinate of the touch point relative to the top edge of the screen.
- [Touch.clientX](Web-API-Touch-clientX--b42f73d190.md) *[read-only]*
  - : Returns the X coordinate of the touch point relative to the left edge of the browser viewport, not including any scroll offset.
- [Touch.clientY](Web-API-Touch-clientY--9c305af3f4.md) *[read-only]*
  - : Returns the Y coordinate of the touch point relative to the top edge of the browser viewport, not including any scroll offset.
- [Touch.pageX](Web-API-Touch-pageX--d872e21cce.md) *[read-only]*
  - : Returns the X coordinate of the touch point relative to the left edge of the document. Unlike `clientX`, this value includes the horizontal scroll offset, if any.
- [Touch.pageY](Web-API-Touch-pageY--d1024dee68.md) *[read-only]*
  - : Returns the Y coordinate of the touch point relative to the top of the document. Unlike `clientY`, this value includes the vertical scroll offset, if any.
- [Touch.target](Web-API-Touch-target--bdbc01e1ec.md) *[read-only]*
  - : Returns the [Element](Web-API-Element--269bf6482f.md) on which the touch point started when it was first placed on the surface, even if the touch point has since moved outside the interactive area of that element or even been removed from the document.

### Touch area

- [Touch.radiusX](Web-API-Touch-radiusX--f3169d6a28.md) *[read-only]*
  - : Returns the X radius of the ellipse that most closely circumscribes the area of contact with the screen. The value is in pixels of the same scale as `screenX`.
- [Touch.radiusY](https://developer.mozilla.org/en-US/docs/Web/API/Touch/radiusY) *[read-only]*
  - : Returns the Y radius of the ellipse that most closely circumscribes the area of contact with the screen. The value is in pixels of the same scale as `screenY`.
- [Touch.rotationAngle](https://developer.mozilla.org/en-US/docs/Web/API/Touch/rotationAngle) *[read-only]*
  - : Returns the angle (in degrees) that the ellipse described by radiusX and radiusY must be rotated, clockwise, to most accurately cover the area of contact between the user and the surface.
- [Touch.force](Web-API-Touch-force--7f4af58c14.md) *[read-only]*
  - : Returns the amount of pressure being applied to the surface by the user, as a `float` between `0.0` (no pressure) and `1.0` (maximum pressure).

### Touch type and angle

- [Touch.altitudeAngle](https://developer.mozilla.org/en-US/docs/Web/API/Touch/altitudeAngle) *[read-only]*
  - : Returns the angle (in radians) between the transducer (pointer or stylus) axis and the X-Y plane of the device, in the range `0` (parallel to the surface) to `π/2` (perpendicular to the surface). Defaults to `0` for hardware that does not report tilt or angle.
- [Touch.azimuthAngle](Web-API-Touch-azimuthAngle--dc396fbd66.md) *[read-only]*
  - : Returns the azimuth angle (in radians) of the transducer (pointer or stylus), in the range `0` to `2π`. `0` represents a transducer whose cap is pointing in the direction of increasing X values on the X-Y plane, and values increase clockwise.
- [Touch.touchType](https://developer.mozilla.org/en-US/docs/Web/API/Touch/touchType) *[read-only]*
  - : Returns the type of device that triggered the touch, such as `"direct"` for a finger or `"stylus"` for a pen device.

## Instance methods

_This interface has no methods and no parent, and doesn't inherit or implement any methods._

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Touch)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Touch)

## See also

- [Touch events](Web-API-Touch_events--71ec322369.md)
- [Document.createTouch()](https://developer.mozilla.org/en-US/docs/Web/API/Document/createTouch)
