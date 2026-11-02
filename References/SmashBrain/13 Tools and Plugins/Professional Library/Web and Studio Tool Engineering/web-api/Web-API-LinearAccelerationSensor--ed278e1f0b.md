---
title: MDN — LinearAccelerationSensor
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/LinearAccelerationSensor
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: ec84bfd7249b77ca3bc6ab45015db9d679b4fa7f21392a9a30020a90151f7513
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 153
---

# MDN — LinearAccelerationSensor

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Accelerometer](Web-API-Accelerometer--4c43d1cd64.md) · [EventTarget](Web-API-EventTarget--2559768534.md) · [Permissions API](Web-API-Permissions_API--f6a5cf408a.md) · [Sensor](Web-API-Sensor--4f951d7953.md) · [Sensor APIs](Web-API-Sensor_APIs--a770137201.md) · [Permissions Policy](../web-http/Web-HTTP-Guides-Permissions_Policy--0160633b3a.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/LinearAccelerationSensor) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/linearaccelerationsensor/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/linearaccelerationsensor/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.LinearAccelerationSensor`

## Reference text

*[secure context required]*

The **`LinearAccelerationSensor`** interface of the [Sensor APIs](Web-API-Sensor_APIs--a770137201.md) provides on each reading the acceleration applied to the device along all three axes, but without the contribution of gravity.

To use this sensor, the user must grant permission to the `'accelerometer'` device sensor through the [Permissions API](Web-API-Permissions_API--f6a5cf408a.md). In addition, this feature may be blocked by a [Permissions Policy](../web-http/Web-HTTP-Guides-Permissions_Policy--0160633b3a.md) set on your server.

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/LinearAccelerationSensor)

## Constructor

- [LinearAccelerationSensor()](https://developer.mozilla.org/en-US/docs/Web/API/LinearAccelerationSensor/LinearAccelerationSensor)
  - : Creates a new `LinearAccelerationSensor` object.

## Instance properties

_Inherits properties from its ancestors, [Accelerometer](Web-API-Accelerometer--4c43d1cd64.md), [Sensor](Web-API-Sensor--4f951d7953.md), and [EventTarget](Web-API-EventTarget--2559768534.md)._

## Instance methods

_`LinearAccelerationSensor` doesn't have own methods. However, it inherits methods from its parent interfaces, [Sensor](Web-API-Sensor--4f951d7953.md) and [EventTarget](Web-API-EventTarget--2559768534.md)._

## Events

_`LinearAccelerationSensor` doesn't have own events. However, it inherits events from its parent interface, [Sensor](Web-API-Sensor--4f951d7953.md)._

## Example

Linear acceleration is typically read in the [reading](https://developer.mozilla.org/en-US/docs/Web/API/Sensor/reading_event) event callback. In the example below this occurs sixty times a second.

```js
let laSensor = new LinearAccelerationSensor({ frequency: 60 });

laSensor.addEventListener("reading", (e) => {
  console.log(`Linear acceleration along the X-axis ${laSensor.x}`);
  console.log(`Linear acceleration along the Y-axis ${laSensor.y}`);
  console.log(`Linear acceleration along the Z-axis ${laSensor.z}`);
});
laSensor.start();
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/LinearAccelerationSensor)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/LinearAccelerationSensor)
