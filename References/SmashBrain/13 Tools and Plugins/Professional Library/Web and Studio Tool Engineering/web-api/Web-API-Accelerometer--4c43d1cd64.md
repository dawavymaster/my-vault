---
title: MDN — Accelerometer
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Accelerometer
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 0219bb20de727b57e48c95de2466222c8470fbce85d724646710c04ceb69e7eb
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 200
upstream_status:
- experimental
---

# MDN — Accelerometer

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [EventTarget](Web-API-EventTarget--2559768534.md) · [Permissions API](Web-API-Permissions_API--f6a5cf408a.md) · [Sensor](Web-API-Sensor--4f951d7953.md) · [Sensor APIs](Web-API-Sensor_APIs--a770137201.md) · [Permissions Policy](../web-http/Web-HTTP-Guides-Permissions_Policy--0160633b3a.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Accelerometer) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/accelerometer/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/accelerometer/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.Accelerometer`

## Reference text

*[secure context required]*[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/Accelerometer)

The **`Accelerometer`** interface of the [Sensor APIs](Web-API-Sensor_APIs--a770137201.md) provides on each reading the acceleration applied to the device along all three axes.

To use this sensor, the user must grant permission to the `'accelerometer'`, device sensor through the [Permissions API](Web-API-Permissions_API--f6a5cf408a.md).

This feature may be blocked by a [Permissions Policy](../web-http/Web-HTTP-Guides-Permissions_Policy--0160633b3a.md) set on your server.

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Accelerometer)

## Constructor

- [Accelerometer()](https://developer.mozilla.org/en-US/docs/Web/API/Accelerometer/Accelerometer) *[experimental]*
  - : Creates a new `Accelerometer` object.

## Instance properties

_In addition to the properties listed below, `Accelerometer` inherits properties from its parent interfaces, [Sensor](Web-API-Sensor--4f951d7953.md) and [EventTarget](Web-API-EventTarget--2559768534.md)._

- [Accelerometer.x](https://developer.mozilla.org/en-US/docs/Web/API/Accelerometer/x) *[read-only]* *[experimental]*
  - : Returns a double containing the acceleration of the device along the device's x axis.
- [Accelerometer.y](https://developer.mozilla.org/en-US/docs/Web/API/Accelerometer/y) *[read-only]* *[experimental]*
  - : Returns a double containing the acceleration of the device along the device's y axis.
- [Accelerometer.z](https://developer.mozilla.org/en-US/docs/Web/API/Accelerometer/z) *[read-only]* *[experimental]*
  - : Returns a double containing the acceleration of the device along the device's z axis.

## Instance methods

_`Accelerometer` doesn't have its own methods. However, it inherits methods from its parent interfaces, [Sensor](Web-API-Sensor--4f951d7953.md) and [EventTarget](Web-API-EventTarget--2559768534.md)._

## Events

_`Accelerometer` doesn't have its own events. However, it inherits events from its parent interface, [Sensor](Web-API-Sensor--4f951d7953.md)._

## Example

Acceleration is typically read in the [reading](https://developer.mozilla.org/en-US/docs/Web/API/Sensor/reading_event) event callback. In the example below this occurs sixty times a second.

```js
const acl = new Accelerometer({ frequency: 60 });
acl.addEventListener("reading", () => {
  console.log(`Acceleration along the X-axis ${acl.x}`);
  console.log(`Acceleration along the Y-axis ${acl.y}`);
  console.log(`Acceleration along the Z-axis ${acl.z}`);
});

acl.start();
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Accelerometer)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Accelerometer)
