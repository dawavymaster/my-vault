---
title: MDN — Sensor
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Sensor
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 70e77d203035497de3865289313a8588d6c560aee15e7504d57ac9f3ad7b3c2e
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 235
---

# MDN — Sensor

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Accelerometer](Web-API-Accelerometer--4c43d1cd64.md) · [Gyroscope](Web-API-Gyroscope--e05d935e5e.md) · [LinearAccelerationSensor](Web-API-LinearAccelerationSensor--ed278e1f0b.md) · [Magnetometer](Web-API-Magnetometer--9039c8a327.md) · [OrientationSensor](Web-API-OrientationSensor--7a8e61b6cb.md) · [Sensor APIs](Web-API-Sensor_APIs--a770137201.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Sensor) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/sensor/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/sensor/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.Sensor`

## Reference text

*[secure context required]*

The **`Sensor`** interface of the [Sensor APIs](Web-API-Sensor_APIs--a770137201.md) is the base class for all the other sensor interfaces. This interface cannot be used directly. Instead it provides properties, event handlers, and methods accessed by interfaces that inherit from it.

This feature may be blocked by a [Permissions Policy](../web-http/Web-HTTP-Guides-Permissions_Policy--0160633b3a.md) set on your server.

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Sensor)

When initially created, the `Sensor` object is _idle_, meaning it does not take measures. Once the [start()](https://developer.mozilla.org/en-US/docs/Web/API/Sensor/start) method is called, it prepares itself to read data and, once ready, the [activate](https://developer.mozilla.org/en-US/docs/Web/API/Sensor/activate_event) event is sent and the sensor becomes _activated_. It then sends a [reading](https://developer.mozilla.org/en-US/docs/Web/API/Sensor/reading_event) event each time new data is available.

In case of an error, the [error](https://developer.mozilla.org/en-US/docs/Web/API/Sensor/error_event) event is sent, reading stops, and the `Sensor` object becomes _idle_ again. The [start()](https://developer.mozilla.org/en-US/docs/Web/API/Sensor/start) method needs to be called again before it can read further data.

## Interfaces based on `Sensor`

Below is a list of interfaces based on the `Sensor` interface.

- [Accelerometer](Web-API-Accelerometer--4c43d1cd64.md)
- [AmbientLightSensor](https://developer.mozilla.org/en-US/docs/Web/API/AmbientLightSensor)
- [GravitySensor](https://developer.mozilla.org/en-US/docs/Web/API/GravitySensor)
- [Gyroscope](Web-API-Gyroscope--e05d935e5e.md)
- [LinearAccelerationSensor](Web-API-LinearAccelerationSensor--ed278e1f0b.md)
- [Magnetometer](Web-API-Magnetometer--9039c8a327.md)
- [OrientationSensor](Web-API-OrientationSensor--7a8e61b6cb.md)

## Instance properties

- [Sensor.activated](https://developer.mozilla.org/en-US/docs/Web/API/Sensor/activated) *[read-only]*
  - : Returns a boolean value indicating whether the sensor is active.
- [Sensor.hasReading](https://developer.mozilla.org/en-US/docs/Web/API/Sensor/hasReading) *[read-only]*
  - : Returns a boolean value indicating whether the sensor has a reading.
- [Sensor.timestamp](https://developer.mozilla.org/en-US/docs/Web/API/Sensor/timestamp) *[read-only]*
  - : Returns the timestamp of the latest sensor reading.

## Instance methods

- [Sensor.start()](https://developer.mozilla.org/en-US/docs/Web/API/Sensor/start)
  - : Activates one of the sensors based on `Sensor`.
- [Sensor.stop()](https://developer.mozilla.org/en-US/docs/Web/API/Sensor/stop)
  - : Deactivates one of the sensors based on `Sensor`.

## Events

- [activate](https://developer.mozilla.org/en-US/docs/Web/API/Sensor/activate_event)
  - : Fired when a sensor becomes activated.
- [error](https://developer.mozilla.org/en-US/docs/Web/API/Sensor/error_event)
  - : Fired when an exception occurs on a sensor.
- [reading](https://developer.mozilla.org/en-US/docs/Web/API/Sensor/reading_event)
  - : Fired when a new reading is available on a sensor.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Sensor)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Sensor)
