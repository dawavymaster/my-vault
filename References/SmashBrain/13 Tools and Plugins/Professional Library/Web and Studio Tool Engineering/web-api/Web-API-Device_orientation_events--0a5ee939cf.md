---
title: MDN — Device orientation events
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Device_orientation_events
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 69eb310f7551f2dc535577d252dfc78221725c8c826cfaa2dce5cc7f9f206668
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 408
---

# MDN — Device orientation events

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DeviceMotionEvent](Web-API-DeviceMotionEvent--944b5e4be1.md) · [DeviceOrientationEvent](Web-API-DeviceOrientationEvent--13cfc2f980.md) · [DeviceOrientationEvent: requestPermission() static method](Web-API-DeviceOrientationEvent-requestPermission_static--96e8a0ead9.md) · [Detecting device orientation](Web-API-Device_orientation_events-Detecting_device_orientation--30d0bfb8b7.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Device_orientation_events) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/device_orientation_events/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/device_orientation_events/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-overview`
- browser-compat: `['api.Window.deviceorientation_event', 'api.Window.devicemotion_event', 'api.Window.deviceorientationabsolute_event', 'api.DeviceOrientationEvent', 'api.DeviceMotionEvent', 'api.DeviceMotionEventAcceleration', 'api.DeviceMotionEventRotationRate']`
- spec-urls: `https://w3c.github.io/deviceorientation/`

## Reference text

[MDN DefaultAPISidebar — Device Orientation Events](https://developer.mozilla.org/en-US/docs/Web/API/Device_orientation_events)*[secure context required]*

Device orientation events are events that allow you to [detect a device's physical orientation](Web-API-Device_orientation_events-Detecting_device_orientation--30d0bfb8b7.md), as well as allowing you to [detect the device's motion](Web-API-Device_orientation_events-Detecting_device_orientation--30d0bfb8b7.md).

## Concepts and usage

Mobile devices commonly have sensors such as gyroscopes, compasses, and accelerometers that can enable applications running on the device to detect the device's orientation and motion.

The device orientation events enable you to write web applications that can change their behavior based on the orientation of the user's device, and that can react when the user moves their device.

Some typical features for which you might want to use the device orientation events include:

- in web-based games, to enable the user to control the motion of characters or objects in the game by tilting and moving the device

- in mapping applications, to re-orient a map based on the device's position, or to provide turn-by-turn directions that update with the user's movements

- for gesture recognition — for example, recognizing a "shake" gesture and using it to perform some action such as clearing an input area when the user shakes the device

Some user agents require explicit permission before providing access to sensor data. In those environments, [DeviceMotionEvent.requestPermission()](https://developer.mozilla.org/en-US/docs/Web/API/DeviceMotionEvent/requestPermission_static) and [DeviceOrientationEvent.requestPermission()](Web-API-DeviceOrientationEvent-requestPermission_static--96e8a0ead9.md) can be used to request this permission from a [transient user activation](https://developer.mozilla.org/en-US/docs/Glossary/transient%20activation) such as a button click. See [Requesting permission](Web-API-Device_orientation_events-Detecting_device_orientation--30d0bfb8b7.md) for more details.

> [!NOTE]
> This API is widely supported on mobile browsers. While some desktop-only browsers may have limitations due to hardware differences, these constraints are rarely significant given the API's primary usage on sensor-equipped devices.

## Interfaces

- [DeviceMotionEvent](Web-API-DeviceMotionEvent--944b5e4be1.md)
  - : Represents changes in the acceleration of a device, as well as the rotation rate.
- [DeviceMotionEventAcceleration](https://developer.mozilla.org/en-US/docs/Web/API/DeviceMotionEventAcceleration)
  - : Represents the amount of acceleration the device is experiencing along all three axes
- [DeviceMotionEventRotationRate](https://developer.mozilla.org/en-US/docs/Web/API/DeviceMotionEventRotationRate)
  - : Represents the rate at which the device is rotating around all three axes.
- [DeviceOrientationEvent](Web-API-DeviceOrientationEvent--13cfc2f980.md)
  - : Represents changes in the physical orientation of a device.

### Extensions to other interfaces

- [devicemotion](https://developer.mozilla.org/en-US/docs/Web/API/Window/devicemotion_event) event
  - : Fired at a regular interval to indicate the amount of physical force of acceleration the device is receiving at that time, and the rate of rotation of the device.
- [deviceorientation](https://developer.mozilla.org/en-US/docs/Web/API/Window/deviceorientation_event) event
  - : Fired when fresh data is available from the device about the current orientation of the device as compared to the Earth coordinate frame.
- [deviceorientationabsolute](https://developer.mozilla.org/en-US/docs/Web/API/Window/deviceorientationabsolute_event) event
  - : Fired when absolute device orientation changes.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Device_orientation_events)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Device_orientation_events)

## See also

- [Device Orientation & Motion](https://web.dev/articles/device-orientation) at web.dev
