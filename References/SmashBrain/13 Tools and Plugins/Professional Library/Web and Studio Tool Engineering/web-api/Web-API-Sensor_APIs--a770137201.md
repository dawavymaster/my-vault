---
title: MDN — Sensor APIs
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Sensor_APIs
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 8c19a4f943f56c50d726945f4abc0e3387bb16ef1466d532cffae5399af6f1d4
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 812
---

# MDN — Sensor APIs

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [AbsoluteOrientationSensor](Web-API-AbsoluteOrientationSensor--6b65c2d049.md) · [Accelerometer](Web-API-Accelerometer--4c43d1cd64.md) · [Gyroscope](Web-API-Gyroscope--e05d935e5e.md) · [LinearAccelerationSensor](Web-API-LinearAccelerationSensor--ed278e1f0b.md) · [Magnetometer](Web-API-Magnetometer--9039c8a327.md) · [Navigator](Web-API-Navigator--b2cd0cceb8.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Sensor_APIs) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/sensor_apis/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/sensor_apis/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-overview`
- browser-compat: `['api.Sensor', 'api.Accelerometer', 'api.OrientationSensor', 'api.Gyroscope', 'api.Magnetometer', 'api.AmbientLightSensor']`
- spec-urls: `['https://w3c.github.io/sensors/', 'https://w3c.github.io/accelerometer/', 'https://w3c.github.io/orientation-sensor/', 'https://w3c.github.io/ambient-light/', 'https://w3c.github.io/gyroscope/', 'https://w3c.github.io/magnetometer/']`

## Reference text

*[secure context required]*[MDN DefaultAPISidebar — Sensor API](https://developer.mozilla.org/en-US/docs/Web/API/Sensor_APIs)

The **Sensor APIs** are a set of interfaces built to a common design that expose device sensors in a consistent way to the web platform.

## Concepts and usage

Although the Generic Sensor API specification defines a [Sensor](Web-API-Sensor--4f951d7953.md) interface, as a web developer you will never use it. Instead you'll use one of its subclasses to retrieve specific kinds of sensor data. For example, the [Accelerometer](Web-API-Accelerometer--4c43d1cd64.md) interface returns the acceleration of the device along all three axes at the time it is read.

Sensors may or may not correspond exactly to a physical device sensor. For example, the [Gyroscope](Web-API-Gyroscope--e05d935e5e.md) interface corresponds exactly to a physical device interface. Alternatively, the [AbsoluteOrientationSensor](Web-API-AbsoluteOrientationSensor--6b65c2d049.md) interface provides information that is algorithmically aggregated from two or more device sensors. These sensor types are referred to as _low-level_ and _high-level_ respectively. The latter type of sensor is also called a fusion sensor (alternatively, virtual or synthetic sensors).

### Feature detection

Sensor interfaces are only proxies for the underlying device sensors. Consequently, feature detection is more complicated for sensors than it is for other APIs. The presence of a sensor API does not tell you whether that API is connected to a real hardware sensor, whether that sensor works, if it's still connected, or even whether the user has granted access to it. Making all this information consistently available is costly to performance and battery life.

Therefore, feature detection for sensor APIs must include both detection of the APIs themselves and [defensive programming strategies (see below)](#defensive_programming).

The examples below show three methods for detecting sensor APIs. Additionally you can put object instantiation inside a [try...catch](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Statements/try///catch) block. Notice that detection through the [Navigator](Web-API-Navigator--b2cd0cceb8.md) interface is not one of the available options.

```js
if (typeof Gyroscope === "function") {
  // run in circles…
}

if ("ProximitySensor" in window) {
  // watch out!
}

if (window.AmbientLightSensor) {
  // go dark…
}
```

### Defensive programming

As stated in Feature Detection, checking for a particular sensor API is insufficient for feature detection. The existence of an actual sensor must be confirmed as well. This is where defensive programming is needed. Defensive programming requires three strategies.

- Checking for thrown errors when instantiating a sensor object.
- Listening for errors thrown during its use.
- Handling the errors gracefully so that the user experience is enhanced rather than degraded.

The code example below illustrates these principles. The [try...catch](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Statements/try///catch) block catches errors thrown during sensor instantiation. It listens for [error](https://developer.mozilla.org/en-US/docs/Web/API/Sensor/error_event) events to catch errors thrown during use. The only time anything is shown to the user is when [permissions](Web-API-Permissions_API--f6a5cf408a.md) need to be requested and when the sensor type isn't supported by the device.

In addition, this feature may be blocked by a [Permissions Policy](../web-http/Web-HTTP-Guides-Permissions_Policy--0160633b3a.md) set on your server.

```js
let accelerometer = null;
try {
  accelerometer = new Accelerometer({ referenceFrame: "device" });
  accelerometer.addEventListener("error", (event) => {
    // Handle runtime errors.
    if (event.error.name === "NotAllowedError") {
      // Branch to code for requesting permission.
    } else if (event.error.name === "NotReadableError") {
      console.log("Cannot connect to the sensor.");
    }
  });
  accelerometer.addEventListener("reading", () => reloadOnShake(accelerometer));
  accelerometer.start();
} catch (error) {
  // Handle construction errors.
  if (error.name === "SecurityError") {
    // See the note above about permissions policy.
    console.log("Sensor construction was blocked by a permissions policy.");
  } else if (error.name === "ReferenceError") {
    console.log("Sensor is not supported by the User Agent.");
  } else {
    throw error;
  }
}
```

### Permissions and Permissions Policy

Sensor readings may not be taken unless the user grants permission to a specific sensor type using the [Permissions API](Web-API-Permissions_API--f6a5cf408a.md) and/or if access is not blocked by the server [Permissions-Policy](../web-http/Web-HTTP-Reference-Headers-Permissions-Policy--b472a318ae.md).

The example below shows how to request user-permission before attempting to use the sensor.

```js
navigator.permissions.query({ name: "accelerometer" }).then((result) => {
  if (result.state === "denied") {
    console.log("Permission to use accelerometer sensor is denied.");
    return;
  }
  // Use the sensor.
});
```

An alternative approach is to attempt to use the sensor and listen for the `SecurityError`.

```js
const sensor = new AbsoluteOrientationSensor();
sensor.start();
sensor.addEventListener("error", (error) => {
  if (event.error.name === "SecurityError")
    console.log("No permissions to use AbsoluteOrientationSensor.");
});
```

The following table describes for each sensor type, the name required for the Permissions API, the [iframe](../web-html/Web-HTML-Reference-Elements-iframe--10294105bd.md) element's `allow` attribute and the [Permissions-Policy](../web-http/Web-HTTP-Reference-Headers-Permissions-Policy--b472a318ae.md) directive.

| Sensor                      | Permission Policy Name                                 |
| --------------------------- | ------------------------------------------------------ |
| `AbsoluteOrientationSensor` | `'accelerometer'`, `'gyroscope'`, and `'magnetometer'` |
| `Accelerometer`             | `'accelerometer'`                                      |
| `AmbientLightSensor`        | `'ambient-light-sensor'`                               |
| `GravitySensor`             | `'accelerometer'`                                      |
| `Gyroscope`                 | `'gyroscope'`                                          |
| `LinearAccelerationSensor`  | `'accelerometer'`                                      |
| `Magnetometer`              | `'magnetometer'`                                       |
| `RelativeOrientationSensor` | `'accelerometer'`, and `'gyroscope'`                   |

### Readings

Sensor readings are received through the [reading](https://developer.mozilla.org/en-US/docs/Web/API/Sensor/reading_event) event callback which is inherited by all sensor types. Reading frequency is decided by you, accomplished with an option passed to a sensor's constructor. The option is a number that specifies the number of readings per second. A whole number or decimal may be used, the latter for frequencies less than a second. The actual reading frequency depends on device hardware and consequently may be less than requested.

The following example illustrates this using the [Magnetometer](Web-API-Magnetometer--9039c8a327.md) sensor.

```js
let magSensor = new Magnetometer({ frequency: 60 });

magSensor.addEventListener("reading", (e) => {
  console.log(`Magnetic field along the X-axis ${magSensor.x}`);
  console.log(`Magnetic field along the Y-axis ${magSensor.y}`);
  console.log(`Magnetic field along the Z-axis ${magSensor.z}`);
});
magSensor.addEventListener("error", (event) => {
  console.log(event.error.name, event.error.message);
});
magSensor.start();
```

## Interfaces

- [AbsoluteOrientationSensor](Web-API-AbsoluteOrientationSensor--6b65c2d049.md)
  - : Describes the device's physical orientation in relation to the Earth's reference coordinate system.
- [Accelerometer](Web-API-Accelerometer--4c43d1cd64.md)
  - : Provides the acceleration applied to the device along all three axes.
- [AmbientLightSensor](https://developer.mozilla.org/en-US/docs/Web/API/AmbientLightSensor)
  - : Returns the current light level or illuminance of the ambient light around the hosting device.
- [GravitySensor](https://developer.mozilla.org/en-US/docs/Web/API/GravitySensor)
  - : Provides the gravity applied to the device along all three axes.
- [Gyroscope](Web-API-Gyroscope--e05d935e5e.md)
  - : Provides the angular velocity of the device along all three axes.
- [LinearAccelerationSensor](Web-API-LinearAccelerationSensor--ed278e1f0b.md)
  - : Provides the acceleration applied to the device along all three axes, but without the contribution of gravity.
- [Magnetometer](Web-API-Magnetometer--9039c8a327.md)
  - : Provides information about the magnetic field as detected by the device's primary magnetometer sensor.
- [OrientationSensor](Web-API-OrientationSensor--7a8e61b6cb.md)
  - : The base class for the [AbsoluteOrientationSensor](Web-API-AbsoluteOrientationSensor--6b65c2d049.md). This interface cannot be used directly, instead it provides properties and methods accessed by interfaces that inherit from it.
- [RelativeOrientationSensor](Web-API-RelativeOrientationSensor--1b2da0b1c6.md)
  - : Describes the device's physical orientation without regard to the Earth's reference coordinate system.
- [Sensor](Web-API-Sensor--4f951d7953.md)
  - : The base class for all the other sensor interfaces. This interface cannot be used directly. Instead, it provides properties, event handlers, and methods accessed by interfaces that inherit from it.
- [SensorErrorEvent](https://developer.mozilla.org/en-US/docs/Web/API/SensorErrorEvent)
  - : Provides information about errors thrown by a [Sensor](Web-API-Sensor--4f951d7953.md) or related interface.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Sensor_APIs)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Sensor_APIs)
