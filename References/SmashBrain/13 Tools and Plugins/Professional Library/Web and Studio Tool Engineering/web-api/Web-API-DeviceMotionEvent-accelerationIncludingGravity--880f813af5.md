---
title: 'MDN — DeviceMotionEvent: accelerationIncludingGravity property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/DeviceMotionEvent/accelerationIncludingGravity
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: fa7d7e671747ac81c6c061e34a04cfbc11e5f8978343d432987e63315b4c1674
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 282
---

# MDN — DeviceMotionEvent: accelerationIncludingGravity property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DeviceMotionEvent](Web-API-DeviceMotionEvent--944b5e4be1.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/DeviceMotionEvent/accelerationIncludingGravity) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/devicemotionevent/accelerationincludinggravity/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/devicemotionevent/accelerationincludinggravity/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.DeviceMotionEvent.accelerationIncludingGravity`

## Reference text

*[secure context required]*

The **`accelerationIncludingGravity`** read-only property of the [DeviceMotionEvent](Web-API-DeviceMotionEvent--944b5e4be1.md) interface returns the
amount of acceleration recorded by the device, in [meters per second squared (m/s²)](https://en.wikipedia.org/wiki/Meter_per_second_squared). Unlike [DeviceMotionEvent.acceleration](https://developer.mozilla.org/en-US/docs/Web/API/DeviceMotionEvent/acceleration)
which compensates for the influence of gravity, its value is the sum of the acceleration
of the device as induced by the user and an acceleration equal and opposite to that
caused by gravity. In other words, it measures the
[g-force](https://en.wikipedia.org/wiki/G-Force). In practice, this value represents
the raw data measured by an [accelerometer](https://en.wikipedia.org/wiki/Accelerometer).

This value is not typically as useful as [DeviceMotionEvent.acceleration](https://developer.mozilla.org/en-US/docs/Web/API/DeviceMotionEvent/acceleration),
but may be the only value available on devices that aren't able to remove gravity from
the acceleration data, such as on devices that don't have a gyroscope.

> [!NOTE]
> `accelerationIncludingGravity`'s name can be misleading. This property represents acceleration including _the effects of_ gravity. For example, if a device is lying flat on a horizontal surface with the screen pointing up, gravity would be -9.8 along the Z axis, while `acceleration.z` would be 0 and `accelerationIncludingGravity.z` would be 9.8. Similarly, if a device is in free fall with its screen horizontal and pointing up, gravity would be -9.8 along the Z axis, while `acceleration.z` would be -9.8 and `accelerationIncludingGravity.z` would be 0.

## Value

The `accelerationIncludingGravity` property is an object providing
information about acceleration on three axis. Each axis is represented with its own
property:

- `x`
  - : Represents the acceleration upon the x axis which is the west to east axis
- `y`
  - : Represents the acceleration upon the y axis which is the south to north axis
- `z`
  - : Represents the acceleration upon the z axis which is the down to up axis

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/DeviceMotionEvent/accelerationIncludingGravity)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/DeviceMotionEvent/accelerationIncludingGravity)

## See also

- [Detecting device orientation](https://developer.mozilla.org/en-US/docs/Web/API/Device%20orientation%20events/Detecting%20device%20orientation)
- [Orientation and motion data explained](https://developer.mozilla.org/en-US/docs/Web/API/Device%20orientation%20events/Orientation%20and%20motion%20data%20explained)
- [devicemotion](https://developer.mozilla.org/en-US/docs/Web/API/Window/devicemotion_event) event
