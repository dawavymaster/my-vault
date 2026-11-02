---
title: MDN — Magnetometer
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Magnetometer
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 8a506ca4acc96fe3631775222d15797677c39fdbda59d885574d96b5ec55c09f
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 180
upstream_status:
- experimental
---

# MDN — Magnetometer

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [EventTarget](Web-API-EventTarget--2559768534.md) · [Permissions API](Web-API-Permissions_API--f6a5cf408a.md) · [Sensor](Web-API-Sensor--4f951d7953.md) · [Sensor APIs](Web-API-Sensor_APIs--a770137201.md) · [Permissions Policy](../web-http/Web-HTTP-Guides-Permissions_Policy--0160633b3a.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Magnetometer) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/magnetometer/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/magnetometer/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.Magnetometer`

## Reference text

*[secure context required]*[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/Magnetometer)

The **`Magnetometer`** interface of the [Sensor APIs](Web-API-Sensor_APIs--a770137201.md) provides information about the magnetic field as detected by the device's primary magnetometer sensor.

To use this sensor, the user must grant permission to the `'magnetometer'` device sensor through the [Permissions API](Web-API-Permissions_API--f6a5cf408a.md). In addition, this feature may be blocked by a [Permissions Policy](../web-http/Web-HTTP-Guides-Permissions_Policy--0160633b3a.md) set on your server.

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Magnetometer)

## Constructor

- [Magnetometer()](https://developer.mozilla.org/en-US/docs/Web/API/Magnetometer/Magnetometer) *[experimental]*
  - : Creates a new `Magnetometer` object.

## Instance properties

- [Magnetometer.x](https://developer.mozilla.org/en-US/docs/Web/API/Magnetometer/x) *[read-only]* *[experimental]*
  - : Returns a double containing the magnetic field around the device's x axis.
- [Magnetometer.y](https://developer.mozilla.org/en-US/docs/Web/API/Magnetometer/y) *[read-only]* *[experimental]*
  - : Returns a double containing the magnetic field around the device's y axis.
- [Magnetometer.z](https://developer.mozilla.org/en-US/docs/Web/API/Magnetometer/z) *[read-only]* *[experimental]*
  - : Returns a double containing the magnetic field around the device's z axis.

## Instance methods

_`Magnetometer` doesn't have own methods. However, it inherits methods from its parent interfaces, [Sensor](Web-API-Sensor--4f951d7953.md) and [EventTarget](Web-API-EventTarget--2559768534.md)._

## Events

_`Magnetometer` doesn't have own events. However, it inherits events from its parent interface, [Sensor](Web-API-Sensor--4f951d7953.md)._

## Example

The magnetometer is typically read in the [reading](https://developer.mozilla.org/en-US/docs/Web/API/Sensor/reading_event) event callback. In the example below this occurs sixty times a second.

```js
let magSensor = new Magnetometer({ frequency: 60 });

magSensor.addEventListener("reading", (e) => {
  console.log(`Magnetic field along the X-axis ${magSensor.x}`);
  console.log(`Magnetic field along the Y-axis ${magSensor.y}`);
  console.log(`Magnetic field along the Z-axis ${magSensor.z}`);
});
magSensor.start();
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Magnetometer)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Magnetometer)
