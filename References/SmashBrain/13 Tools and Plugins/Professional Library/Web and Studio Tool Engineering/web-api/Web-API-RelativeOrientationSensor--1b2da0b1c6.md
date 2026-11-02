---
title: MDN — RelativeOrientationSensor
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/RelativeOrientationSensor
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: e18bf5c91a0dfa56dae0d4f5e6a6d9f4bc371a786e4e6c87edfe0a4d02bd1131
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 196
---

# MDN — RelativeOrientationSensor

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [OrientationSensor](Web-API-OrientationSensor--7a8e61b6cb.md) · [Permissions API](Web-API-Permissions_API--f6a5cf408a.md) · [Sensor](Web-API-Sensor--4f951d7953.md) · [Sensor APIs](Web-API-Sensor_APIs--a770137201.md) · [Permissions Policy](../web-http/Web-HTTP-Guides-Permissions_Policy--0160633b3a.md) · [Promise.all()](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise-all--c9d16d362c.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/RelativeOrientationSensor) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/relativeorientationsensor/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/relativeorientationsensor/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.RelativeOrientationSensor`

## Reference text

*[secure context required]*

The **`RelativeOrientationSensor`** interface of the [Sensor APIs](Web-API-Sensor_APIs--a770137201.md) describes the device's physical orientation without regard to the Earth's reference coordinate system.

To use this sensor, the user must grant permission to the `'accelerometer'`, and `'gyroscope'` device sensors through the [Permissions API](Web-API-Permissions_API--f6a5cf408a.md). In addition, this feature may be blocked by a [Permissions Policy](../web-http/Web-HTTP-Guides-Permissions_Policy--0160633b3a.md) set on your server.

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/RelativeOrientationSensor)

## Constructor

- [RelativeOrientationSensor()](https://developer.mozilla.org/en-US/docs/Web/API/RelativeOrientationSensor/RelativeOrientationSensor)
  - : Creates a new `RelativeOrientationSensor` object.

## Instance properties

_No specific properties; inherits properties from its ancestors [OrientationSensor](Web-API-OrientationSensor--7a8e61b6cb.md) and [Sensor](Web-API-Sensor--4f951d7953.md)._

## Instance methods

_No specific methods; inherits methods from its ancestors [OrientationSensor](Web-API-OrientationSensor--7a8e61b6cb.md) and [Sensor](Web-API-Sensor--4f951d7953.md)._

## Events

_No specific events; inherits events from its ancestor, [Sensor](Web-API-Sensor--4f951d7953.md)._

## Examples

### Basic Example

The following example, which is loosely based on [Intel's Orientation Phone demo](https://intel.github.io/generic-sensor-demos/orientation-phone/), instantiates a `RelativeOrientationSensor` with a frequency of 60 times a second.

> [!NOTE]
> The Intel demo this is based on uses the `AbsoluteOrientationSensor`. On each reading it uses [OrientationSensor.quaternion](https://developer.mozilla.org/en-US/docs/Web/API/OrientationSensor/quaternion) to rotate a visual model of a phone.

```js
const options = { frequency: 60, referenceFrame: "device" };
const sensor = new RelativeOrientationSensor(options);

sensor.addEventListener("reading", () => {
  // model is a Three.js object instantiated elsewhere.
  model.quaternion.fromArray(sensor.quaternion).inverse();
});
sensor.addEventListener("error", (error) => {
  if (event.error.name === "NotReadableError") {
    console.log("Sensor is not available.");
  }
});
sensor.start();
```

### Permissions Example

Using orientation sensors requires requesting permissions for multiple device sensors. Because the [Permissions](https://developer.mozilla.org/en-US/docs/Web/API/Permissions) interface uses promises, a good way to request permissions is to use [Promise.all](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise-all--c9d16d362c.md).

```js
const sensor = new RelativeOrientationSensor();
Promise.all([
  navigator.permissions.query({ name: "accelerometer" }),
  navigator.permissions.query({ name: "gyroscope" }),
]).then((results) => {
  if (results.every((result) => result.state === "granted")) {
    sensor.start();
    // …
  } else {
    console.log("No permissions to use RelativeOrientationSensor.");
  }
});
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/RelativeOrientationSensor)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/RelativeOrientationSensor)
