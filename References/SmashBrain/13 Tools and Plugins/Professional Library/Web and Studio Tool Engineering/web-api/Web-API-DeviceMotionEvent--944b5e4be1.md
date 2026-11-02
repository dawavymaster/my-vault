---
title: MDN — DeviceMotionEvent
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/DeviceMotionEvent
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: b1356fc982c419de16005ae89ba50cdeb776e2fdbfb42bc55c9978b906f79d2d
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 182
---

# MDN — DeviceMotionEvent

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Accelerometer](Web-API-Accelerometer--4c43d1cd64.md) · [DeviceMotionEvent: DeviceMotionEvent() constructor](Web-API-DeviceMotionEvent-DeviceMotionEvent--9e21d767da.md) · [DeviceMotionEvent: accelerationIncludingGravity property](Web-API-DeviceMotionEvent-accelerationIncludingGravity--880f813af5.md) · [DeviceOrientationEvent](Web-API-DeviceOrientationEvent--13cfc2f980.md) · [LinearAccelerationSensor](Web-API-LinearAccelerationSensor--ed278e1f0b.md) · [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/DeviceMotionEvent) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/devicemotionevent/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/devicemotionevent/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.DeviceMotionEvent`

## Reference text

*[secure context required]*

The **`DeviceMotionEvent`** interface of the [Device Orientation Events](https://developer.mozilla.org/en-US/docs/Web/API/Device%20Orientation%20Events) provides web developers with information about the speed of changes for the device's position and orientation.

> [!WARNING]
> Currently, Firefox and Chrome do not handle the coordinates the same way. Take care about this while using them.

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/DeviceMotionEvent)

## Constructor

- [DeviceMotionEvent()](Web-API-DeviceMotionEvent-DeviceMotionEvent--9e21d767da.md)
  - : Creates a new `DeviceMotionEvent`.

## Static methods

- [DeviceMotionEvent.requestPermission()](https://developer.mozilla.org/en-US/docs/Web/API/DeviceMotionEvent/requestPermission_static)
  - : Requests the user's permission to access device motion data from the accelerometer and gyroscope sensors. Returns a [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that resolves with a string of `"granted"` or `"denied"`.

## Instance properties

- [DeviceMotionEvent.acceleration](https://developer.mozilla.org/en-US/docs/Web/API/DeviceMotionEvent/acceleration) *[read-only]*
  - : An object giving the acceleration of the device on the three axis X, Y and Z. Acceleration is expressed in [m/s²](https://en.wikipedia.org/wiki/Meter_per_second_squared).
- [DeviceMotionEvent.accelerationIncludingGravity](Web-API-DeviceMotionEvent-accelerationIncludingGravity--880f813af5.md) *[read-only]*
  - : An object giving the acceleration of the device on the three axis X, Y and Z with the effect of gravity. Acceleration is expressed in [m/s²](https://en.wikipedia.org/wiki/Meter_per_second_squared).
- [DeviceMotionEvent.rotationRate](https://developer.mozilla.org/en-US/docs/Web/API/DeviceMotionEvent/rotationRate) *[read-only]*
  - : An object giving the rate of change of the device's orientation on the three orientation axis alpha, beta and gamma. Rotation rate is expressed in degrees per seconds.
- [DeviceMotionEvent.interval](https://developer.mozilla.org/en-US/docs/Web/API/DeviceMotionEvent/interval) *[read-only]*
  - : A number representing the interval of time, in milliseconds, at which data is obtained from the device.

## Example

```js
window.addEventListener("devicemotion", (event) => {
  console.log(`${event.acceleration.x} m/s2`);
});
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/DeviceMotionEvent)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/DeviceMotionEvent)

## See also

- [Detecting device orientation](https://developer.mozilla.org/en-US/docs/Web/API/Device%20orientation%20events/Detecting%20device%20orientation)
- [Orientation and motion data explained](https://developer.mozilla.org/en-US/docs/Web/API/Device%20orientation%20events/Orientation%20and%20motion%20data%20explained)
- [DeviceOrientationEvent](Web-API-DeviceOrientationEvent--13cfc2f980.md)
- [deviceorientation](https://developer.mozilla.org/en-US/docs/Web/API/Window/deviceorientation_event) event
- [deviceorientationabsolute](https://developer.mozilla.org/en-US/docs/Web/API/Window/deviceorientationabsolute_event) event
- [devicemotion](https://developer.mozilla.org/en-US/docs/Web/API/Window/devicemotion_event) event
- [Accelerometer](Web-API-Accelerometer--4c43d1cd64.md)
- [LinearAccelerationSensor](Web-API-LinearAccelerationSensor--ed278e1f0b.md)
