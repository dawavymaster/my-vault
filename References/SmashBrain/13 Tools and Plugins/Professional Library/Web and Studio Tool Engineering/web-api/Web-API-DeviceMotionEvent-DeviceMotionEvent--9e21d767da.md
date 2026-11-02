---
title: 'MDN — DeviceMotionEvent: DeviceMotionEvent() constructor'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/DeviceMotionEvent/DeviceMotionEvent
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 9391ef7c081510b349765423999e8576ce6d6a48d6ed564bff2309c897dc8198
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 190
---

# MDN — DeviceMotionEvent: DeviceMotionEvent() constructor

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DeviceMotionEvent](Web-API-DeviceMotionEvent--944b5e4be1.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/DeviceMotionEvent/DeviceMotionEvent) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/devicemotionevent/devicemotionevent/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/devicemotionevent/devicemotionevent/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-constructor`
- browser-compat: `api.DeviceMotionEvent.DeviceMotionEvent`

## Reference text

*[secure context required]*

The **`DeviceMotionEvent()`** constructor creates a new [DeviceMotionEvent](Web-API-DeviceMotionEvent--944b5e4be1.md) object.

## Syntax

```js-nolint
new DeviceMotionEvent(type)
new DeviceMotionEvent(type, options)
```

### Parameters

- `type`
  - : A string with the name of the event.
    It is case-sensitive and browsers always set it to `devicemotion`.
- `options` *[optional]*
  - : An object that, _in addition of the properties defined in [Event()](https://developer.mozilla.org/en-US/docs/Web/API/Event/Event)_, can have the following properties:
    - `acceleration` *[optional]*
      - : A [DeviceMotionEventAcceleration](https://developer.mozilla.org/en-US/docs/Web/API/DeviceMotionEventAcceleration) object giving the acceleration of the device on the three axis X, Y and Z. Acceleration is expressed in [m/s²](https://en.wikipedia.org/wiki/Meter_per_second_squared). If not specified, every properties in the object will be `null`.
    - `accelerationIncludingGravity` *[optional]*
      - : A [DeviceMotionEventAcceleration](https://developer.mozilla.org/en-US/docs/Web/API/DeviceMotionEventAcceleration) object giving the acceleration of the device on the three axis X, Y and Z with the effect of gravity. Acceleration is expressed in [m/s²](https://en.wikipedia.org/wiki/Meter_per_second_squared). If not specified, every properties in the object will be `null`.
    - `rotationRate` *[optional]*
      - : A [DeviceMotionEventRotationRate](https://developer.mozilla.org/en-US/docs/Web/API/DeviceMotionEventRotationRate) object giving the rate of change of the device's orientation on the three orientation axis alpha, beta and gamma. Rotation rate is express in degrees per seconds. If not specified, every properties in the object will be `null`.
    - `interval` *[optional]*
      - : A number representing the interval of time, in milliseconds, at which data is obtained from the device. It defaults to `0`.

### Return value

A new [DeviceMotionEvent](Web-API-DeviceMotionEvent--944b5e4be1.md) object.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/DeviceMotionEvent/DeviceMotionEvent)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/DeviceMotionEvent/DeviceMotionEvent)
