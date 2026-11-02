---
title: MDN — Gyroscope
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Gyroscope
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 8c1c3ef9e5bcb9f39e1f7d42dd5ff1f2a3d3b1dfb66f0d247d3b342c092b420e
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 188
---

# MDN — Gyroscope

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [EventTarget](Web-API-EventTarget--2559768534.md) · [Permissions API](Web-API-Permissions_API--f6a5cf408a.md) · [Sensor](Web-API-Sensor--4f951d7953.md) · [Sensor APIs](Web-API-Sensor_APIs--a770137201.md) · [Permissions Policy](../web-http/Web-HTTP-Guides-Permissions_Policy--0160633b3a.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Gyroscope) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/gyroscope/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/gyroscope/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.Gyroscope`

## Reference text

*[secure context required]*

The **`Gyroscope`** interface of the [Sensor APIs](Web-API-Sensor_APIs--a770137201.md) provides on each reading the angular velocity of the device along all three axes.

To use this sensor, the user must grant permission to the `'gyroscope'` device sensor through the [Permissions API](Web-API-Permissions_API--f6a5cf408a.md). In addition, this feature may be blocked by a [Permissions Policy](../web-http/Web-HTTP-Guides-Permissions_Policy--0160633b3a.md) set on your server.

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Gyroscope)

## Constructor

- [Gyroscope()](https://developer.mozilla.org/en-US/docs/Web/API/Gyroscope/Gyroscope)
  - : Creates a new `Gyroscope` object.

## Instance properties

- [Gyroscope.x](https://developer.mozilla.org/en-US/docs/Web/API/Gyroscope/x) *[read-only]*
  - : Returns a double, containing the angular velocity of the device along the device's x axis.
- [Gyroscope.y](https://developer.mozilla.org/en-US/docs/Web/API/Gyroscope/y) *[read-only]*
  - : Returns a double, containing the angular velocity of the device along the device's y axis.
- [Gyroscope.z](https://developer.mozilla.org/en-US/docs/Web/API/Gyroscope/z) *[read-only]*
  - : Returns a double, containing the angular velocity of the device along the device's z axis.

## Instance methods

_`Gyroscope` doesn't have own methods. However, it inherits methods from its parent interfaces, [Sensor](Web-API-Sensor--4f951d7953.md) and [EventTarget](Web-API-EventTarget--2559768534.md)._

## Events

_`Gyroscope` doesn't have own events. However, it inherits events from its parent interface, [Sensor](Web-API-Sensor--4f951d7953.md)._

## Example

The gyroscope is typically read in the [reading](https://developer.mozilla.org/en-US/docs/Web/API/Sensor/reading_event) event callback. In the example below this occurs sixty times a second.

```js
let gyroscope = new Gyroscope({ frequency: 60 });

gyroscope.addEventListener("reading", (e) => {
  console.log(`Angular velocity along the X-axis ${gyroscope.x}`);
  console.log(`Angular velocity along the Y-axis ${gyroscope.y}`);
  console.log(`Angular velocity along the Z-axis ${gyroscope.z}`);
});
gyroscope.start();
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Gyroscope)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Gyroscope)
