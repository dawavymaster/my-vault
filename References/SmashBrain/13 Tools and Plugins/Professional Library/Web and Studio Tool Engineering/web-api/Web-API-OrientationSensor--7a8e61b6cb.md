---
title: MDN — OrientationSensor
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/OrientationSensor
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 4178bb0391c85402fcec8b50c3bc25331f3e731aadc39379cb8cf04ab9d25987
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 179
---

# MDN — OrientationSensor

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [AbsoluteOrientationSensor](Web-API-AbsoluteOrientationSensor--6b65c2d049.md) · [RelativeOrientationSensor](Web-API-RelativeOrientationSensor--1b2da0b1c6.md) · [Sensor APIs](Web-API-Sensor_APIs--a770137201.md) · [Permissions Policy](../web-http/Web-HTTP-Guides-Permissions_Policy--0160633b3a.md) · [Array](../web-javascript/Web-JavaScript-Reference-Global_Objects-Array--7d63b9ddc6.md) · [Promise.all()](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise-all--c9d16d362c.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/OrientationSensor) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/orientationsensor/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/orientationsensor/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.OrientationSensor`

## Reference text

*[secure context required]*

The **`OrientationSensor`** interface of the [Sensor APIs](Web-API-Sensor_APIs--a770137201.md) is the base class for orientation sensors. This interface cannot be used directly. Instead it provides properties and methods accessed by interfaces that inherit from it.

This feature may be blocked by a [Permissions Policy](../web-http/Web-HTTP-Guides-Permissions_Policy--0160633b3a.md) set on your server.

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/OrientationSensor)

## Interfaces based on OrientationSensor

Below is a list of interfaces based on the OrientationSensor interface.

- [AbsoluteOrientationSensor](Web-API-AbsoluteOrientationSensor--6b65c2d049.md)
- [RelativeOrientationSensor](Web-API-RelativeOrientationSensor--1b2da0b1c6.md)

## Instance properties

- [OrientationSensor.quaternion](https://developer.mozilla.org/en-US/docs/Web/API/OrientationSensor/quaternion) *[read-only]*
  - : Returns a four element [Array](../web-javascript/Web-JavaScript-Reference-Global_Objects-Array--7d63b9ddc6.md) whose elements contain the components of the unit quaternion representing the device's orientation.

## Instance methods

- [OrientationSensor.populateMatrix()](https://developer.mozilla.org/en-US/docs/Web/API/OrientationSensor/populateMatrix)
  - : Populates the given object with the rotation matrix based on the latest sensor reading.

## Examples

### Basic Example

The following example, which is loosely based on [Intel's Orientation Phone demo](https://intel.github.io/generic-sensor-demos/orientation-phone/), instantiates an `AbsoluteOrientationSensor` with a frequency of 60 times a second. On each reading it uses [OrientationSensor.quaternion](https://developer.mozilla.org/en-US/docs/Web/API/OrientationSensor/quaternion) to rotate a visual model of a phone.

```js
const options = { frequency: 60, referenceFrame: "device" };
const sensor = new AbsoluteOrientationSensor(options);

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
const sensor = new AbsoluteOrientationSensor();
Promise.all([
  navigator.permissions.query({ name: "accelerometer" }),
  navigator.permissions.query({ name: "magnetometer" }),
  navigator.permissions.query({ name: "gyroscope" }),
]).then((results) => {
  if (results.every((result) => result.state === "granted")) {
    sensor.start();
    // …
  } else {
    console.log("No permissions to use AbsoluteOrientationSensor.");
  }
});
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/OrientationSensor)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/OrientationSensor)
