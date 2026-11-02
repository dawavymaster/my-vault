---
title: 'MDN — DeviceOrientationEvent: DeviceOrientationEvent() constructor'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/DeviceOrientationEvent/DeviceOrientationEvent
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 97d7711d87e6f987bda311430dbbd45b28574cae328e00b7340f35cb531a1283
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 185
---

# MDN — DeviceOrientationEvent: DeviceOrientationEvent() constructor

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DeviceOrientationEvent](Web-API-DeviceOrientationEvent--13cfc2f980.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/DeviceOrientationEvent/DeviceOrientationEvent) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/deviceorientationevent/deviceorientationevent/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/deviceorientationevent/deviceorientationevent/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-constructor`
- browser-compat: `api.DeviceOrientationEvent.DeviceOrientationEvent`

## Reference text

*[secure context required]*

The **`DeviceOrientationEvent()`** constructor creates a new [DeviceOrientationEvent](Web-API-DeviceOrientationEvent--13cfc2f980.md) object.

## Syntax

```js-nolint
new DeviceOrientationEvent(type)
new DeviceOrientationEvent(type, options)
```

### Parameters

- `type`
  - : A string with the name of the event.
    It is case-sensitive and browsers set it to `deviceorientation` or `deviceorientationabsolute`.
    In the latter case, `options.absolute` is always `true`.
- `options` *[optional]*
  - : An object that, _in addition of the properties defined in [Event()](https://developer.mozilla.org/en-US/docs/Web/API/Event/Event)_, can have the following properties:
    - `alpha` *[optional]*
      - : A number representing the motion of the device around the z axis,
        expressed in degrees with values ranging from 0 to 360.
        It defaults to `null`.
    - `beta` *[optional]*
      - : A number representing the motion of the device around the x axis,
        expressed in degrees with values ranging from -180 to 180.
        This represents a front to back motion of the device.
        It defaults to `null`.
    - `gamma` *[optional]*
      - : A number representing the motion of the device around the y axis,
        expressed in degrees with values ranging from -90 to 90.
        This represents a left to right motion of the device.
        It defaults to `null`.
    - `absolute`
      - : A boolean value that indicates whether or not the device is providing orientation data absolutely.
        It defaults to `false`.

### Return value

A new [DeviceOrientationEvent](Web-API-DeviceOrientationEvent--13cfc2f980.md) object.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/DeviceOrientationEvent/DeviceOrientationEvent)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/DeviceOrientationEvent/DeviceOrientationEvent)
