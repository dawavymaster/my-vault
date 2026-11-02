---
title: 'MDN — PointerEvent: azimuthAngle property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/PointerEvent/azimuthAngle
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 6c62f1cab609c8768c39a7c1284a023b200f1136de276312e29f598a2c5dfcf0
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 188
---

# MDN — PointerEvent: azimuthAngle property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [PointerEvent](Web-API-PointerEvent--df12ce172a.md) · [PointerEvent: altitudeAngle property](Web-API-PointerEvent-altitudeAngle--21706e4f50.md) · [PointerEvent: tiltX property](Web-API-PointerEvent-tiltX--4aa9ce7c4b.md) · [PointerEvent: tiltY property](Web-API-PointerEvent-tiltY--aab6be4580.md) · [Touch: azimuthAngle property](Web-API-Touch-azimuthAngle--dc396fbd66.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/PointerEvent/azimuthAngle) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/pointerevent/azimuthangle/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/pointerevent/azimuthangle/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.PointerEvent.azimuthAngle`

## Reference text

The **`azimuthAngle`** read-only property of the [PointerEvent](Web-API-PointerEvent--df12ce172a.md) interface represents the angle between the Y-Z plane and the plane containing both the transducer (pointer or stylus) axis and the Y axis.

Depending on the specific hardware and platform, user agents will likely only receive one set of values for the transducer orientation relative to the screen plane — either [tiltX](Web-API-PointerEvent-tiltX--4aa9ce7c4b.md) and [tiltY](Web-API-PointerEvent-tiltY--aab6be4580.md) or [altitudeAngle](Web-API-PointerEvent-altitudeAngle--21706e4f50.md) and `azimuthAngle`.

[Source image: The azimuth angle of a pointer compared to the altitude angle](https://developer.mozilla.org/en-US/docs/Web/API/PointerEvent/azimuthAngle/azimuth_altitude_angles.svg)

For an additional illustration of this property, see [Figure 5 in the specification](https://w3c.github.io/pointerevents/#figure_azimuthAngle).

## Value

An angle in radians between `0` and `2π` where `0` represents a transducer whose cap is pointing in the direction of increasing X values (point to "3 o'clock" if looking straight down) on the X-Y plane, and the values progressively increase when going clockwise (`π/2` at "6 o'clock", `π` at "9 o'clock", `3π/2` at "12 o'clock").

When the transducer is perpendicular to the surface ([altitudeAngle](Web-API-PointerEvent-altitudeAngle--21706e4f50.md) of `π/2`), the value is 0.
For hardware and platforms that do not report tilt or angle, the value is `0`.

## Example

```js
someElement.addEventListener("pointerdown", (event) => {
  process_angles(event.altitudeAngle, event.azimuthAngle);
});
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/PointerEvent/azimuthAngle)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/PointerEvent/azimuthAngle)

## See also

- [PointerEvent.altitudeAngle](Web-API-PointerEvent-altitudeAngle--21706e4f50.md)
- [PointerEvent.tiltX](Web-API-PointerEvent-tiltX--4aa9ce7c4b.md)
- [PointerEvent.tiltY](Web-API-PointerEvent-tiltY--aab6be4580.md)
- [Touch.azimuthAngle](Web-API-Touch-azimuthAngle--dc396fbd66.md)
