---
title: 'MDN — PointerEvent: altitudeAngle property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/PointerEvent/altitudeAngle
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 17fef8ba87555e16ad4133ec36ec8a2ade083deaa861af4a61073e5d40c46266
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 179
---

# MDN — PointerEvent: altitudeAngle property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [PointerEvent](Web-API-PointerEvent--df12ce172a.md) · [PointerEvent: azimuthAngle property](Web-API-PointerEvent-azimuthAngle--c0b9284234.md) · [PointerEvent: tiltX property](Web-API-PointerEvent-tiltX--4aa9ce7c4b.md) · [PointerEvent: tiltY property](Web-API-PointerEvent-tiltY--aab6be4580.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/PointerEvent/altitudeAngle) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/pointerevent/altitudeangle/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/pointerevent/altitudeangle/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.PointerEvent.altitudeAngle`

## Reference text

The **`altitudeAngle`** read-only property of the [PointerEvent](Web-API-PointerEvent--df12ce172a.md) interface represents the angle between a transducer (a pointer or stylus) axis and the X-Y plane of a device screen.
The altitude angle describes whether the transducer is perpendicular to the screen, parallel, or at some angle in between.

Depending on the specific hardware and platform, user agents will likely only receive one set of values for the transducer orientation relative to the screen plane — either [tiltX](Web-API-PointerEvent-tiltX--4aa9ce7c4b.md) and [tiltY](Web-API-PointerEvent-tiltY--aab6be4580.md) or `altitudeAngle` and [azimuthAngle](Web-API-PointerEvent-azimuthAngle--c0b9284234.md).

[Source image: The azimuth angle of a pointer compared to the altitude angle](https://developer.mozilla.org/en-US/docs/Web/API/PointerEvent/altitudeAngle/azimuth_altitude_angles.svg)

For an additional illustration of this property, see [Figure 4 in the specification](https://w3c.github.io/pointerevents/#figure_altitudeAngle).

## Value

An angle in radians between `0` and `π/2` where `0` is parallel to the device surface (X-Y plane), and `π/2` is perpendicular to the surface.
Defaults to `π/2` (perpendicular to the surface) which differs from the [`altitudeAngle` in touch events](https://w3c.github.io/touch-events/#dom-touch-altitudeangle) which defaults to `0` (parallel to the surface).
For hardware and platforms that do not report tilt or angle, the value is `π/2`.

## Example

```js
someElement.addEventListener("pointerdown", (event) => {
  process_angles(event.altitudeAngle, event.azimuthAngle);
});
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/PointerEvent/altitudeAngle)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/PointerEvent/altitudeAngle)

## See also

- [PointerEvent.azimuthAngle](Web-API-PointerEvent-azimuthAngle--c0b9284234.md)
- [PointerEvent.tiltX](Web-API-PointerEvent-tiltX--4aa9ce7c4b.md)
- [PointerEvent.tiltY](Web-API-PointerEvent-tiltY--aab6be4580.md)
- [Touch.altitudeAngle](https://developer.mozilla.org/en-US/docs/Web/API/Touch/altitudeAngle)
