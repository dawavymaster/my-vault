---
title: 'MDN — Touch: azimuthAngle property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Touch/azimuthAngle
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 886f07a34d0b1831bb0afca8035a636d66727557316acf3f9d342d905655ba00
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 157
---

# MDN — Touch: azimuthAngle property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [PointerEvent: azimuthAngle property](Web-API-PointerEvent-azimuthAngle--c0b9284234.md) · [Touch](Web-API-Touch--46f490316e.md) · [Touch events](Web-API-Touch_events--71ec322369.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Touch/azimuthAngle) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/touch/azimuthangle/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/touch/azimuthangle/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.Touch.azimuthAngle`

## Reference text

The **`azimuthAngle`** read-only property of the [Touch](Web-API-Touch--46f490316e.md) interface returns the angle between the Y-Z plane and the plane containing both the transducer (pointer or stylus) axis and the Y axis. This represents the compass direction that the transducer is pointing in relative to the device surface.

For hardware and platforms that do not report tilt or angle, the value is `0`. When the transducer is perpendicular to the surface ([altitudeAngle](https://developer.mozilla.org/en-US/docs/Web/API/Touch/altitudeAngle) of `π/2`), the value is `0`.

## Value

An angle in radians between `0` and `2π`, where `0` represents a transducer whose cap is pointing in the direction of increasing X values (point to "3 o'clock" if looking straight down) on the X-Y plane, and the values progressively increase when going clockwise (`π/2` at "6 o'clock", `π` at "9 o'clock", `3π/2` at "12 o'clock").

## Example

### Basic usage

```js
someElement.addEventListener(
  "touchstart",
  (event) => {
    for (const touch of event.changedTouches) {
      // Log the altitude and azimuth angles for each stylus touch point.
      if (touch.touchType === "stylus") {
        console.log(`altitudeAngle: ${touch.altitudeAngle}`);
        console.log(`azimuthAngle: ${touch.azimuthAngle}`);
      }
    }
  },
  false,
);
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Touch/azimuthAngle)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Touch/azimuthAngle)

## See also

- [Touch.altitudeAngle](https://developer.mozilla.org/en-US/docs/Web/API/Touch/altitudeAngle)
- [Touch.touchType](https://developer.mozilla.org/en-US/docs/Web/API/Touch/touchType)
- [PointerEvent.azimuthAngle](Web-API-PointerEvent-azimuthAngle--c0b9284234.md)
- [Touch events](Web-API-Touch_events--71ec322369.md)
