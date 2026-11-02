---
title: MDN — DeviceOrientationEvent
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/DeviceOrientationEvent
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 50e9a3e19f18427feae254d312c7210a6fee5e7a79fefc2244e95b608755a919
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 222
---

# MDN — DeviceOrientationEvent

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DeviceMotionEvent](Web-API-DeviceMotionEvent--944b5e4be1.md) · [DeviceOrientationEvent: DeviceOrientationEvent() constructor](Web-API-DeviceOrientationEvent-DeviceOrientationEvent--6480742be7.md) · [DeviceOrientationEvent: requestPermission() static method](Web-API-DeviceOrientationEvent-requestPermission_static--96e8a0ead9.md) · [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/DeviceOrientationEvent) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/deviceorientationevent/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/deviceorientationevent/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.DeviceOrientationEvent`

## Reference text

*[secure context required]*

The **`DeviceOrientationEvent`** interface of the [Device Orientation Events](https://developer.mozilla.org/en-US/docs/Web/API/Device%20Orientation%20Events) provides web developers with information from the physical orientation of the device running the web page.

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/DeviceOrientationEvent)

## Constructor

- [DeviceOrientationEvent.DeviceOrientationEvent()](Web-API-DeviceOrientationEvent-DeviceOrientationEvent--6480742be7.md)
  - : Creates a new `DeviceOrientationEvent`.

## Static methods

- [DeviceOrientationEvent.requestPermission()](Web-API-DeviceOrientationEvent-requestPermission_static--96e8a0ead9.md)
  - : Requests the user's permission to access device orientation data. Returns a [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that resolves with a string of `"granted"` or `"denied"`.

## Instance properties

- [DeviceOrientationEvent.absolute](https://developer.mozilla.org/en-US/docs/Web/API/DeviceOrientationEvent/absolute) *[read-only]*
  - : A boolean that indicates whether or not the device is providing orientation data absolutely.
- [DeviceOrientationEvent.alpha](https://developer.mozilla.org/en-US/docs/Web/API/DeviceOrientationEvent/alpha) *[read-only]*
  - : A number representing the motion of the device around the z axis, express in degrees with values ranging from 0 (inclusive) to 360 (exclusive).
- [DeviceOrientationEvent.beta](https://developer.mozilla.org/en-US/docs/Web/API/DeviceOrientationEvent/beta) *[read-only]*
  - : A number representing the motion of the device around the x axis, express in degrees with values ranging from -180 (inclusive) to 180 (exclusive). This represents a front to back motion of the device.
- [DeviceOrientationEvent.gamma](https://developer.mozilla.org/en-US/docs/Web/API/DeviceOrientationEvent/gamma) *[read-only]*
  - : A number representing the motion of the device around the y axis, express in degrees with values ranging from -90 (inclusive) to 90 (exclusive). This represents a left to right motion of the device.
- `DeviceOrientationEvent.webkitCompassHeading` [Upstream template: Non-Standard_Inline] *[read-only]*
  - : A number represents the difference between the motion of the device around the z axis of the world system and the direction of the north, express in degrees with values ranging from 0 to 360.
- `DeviceOrientationEvent.webkitCompassAccuracy` [Upstream template: Non-Standard_Inline] *[read-only]*
  - : The accuracy of the compass means that the deviation is positive or negative. It's usually 10.

## Example

```js
window.addEventListener("deviceorientation", (event) => {
  console.log(`${event.alpha} : ${event.beta} : ${event.gamma}`);
});
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/DeviceOrientationEvent)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/DeviceOrientationEvent)

## See also

- [Detecting device orientation](https://developer.mozilla.org/en-US/docs/Web/API/Device%20orientation%20events/Detecting%20device%20orientation)
- [Orientation and motion data explained](https://developer.mozilla.org/en-US/docs/Web/API/Device%20orientation%20events/Orientation%20and%20motion%20data%20explained)
- [DeviceMotionEvent](Web-API-DeviceMotionEvent--944b5e4be1.md)
- [devicemotion](https://developer.mozilla.org/en-US/docs/Web/API/Window/devicemotion_event) event
- [deviceorientation](https://developer.mozilla.org/en-US/docs/Web/API/Window/deviceorientation_event) event
- [deviceorientationabsolute](https://developer.mozilla.org/en-US/docs/Web/API/Window/deviceorientationabsolute_event) event
