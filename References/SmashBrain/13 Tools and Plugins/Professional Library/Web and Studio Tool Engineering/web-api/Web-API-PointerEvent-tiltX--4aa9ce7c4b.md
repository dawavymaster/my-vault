---
title: 'MDN — PointerEvent: tiltX property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/PointerEvent/tiltX
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 419f56240c71ab5c6cd1fee5e670a2e09dd4b35cc5260364f3b61b1f4bef3479
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 157
---

# MDN — PointerEvent: tiltX property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [PointerEvent](Web-API-PointerEvent--df12ce172a.md) · [PointerEvent: altitudeAngle property](Web-API-PointerEvent-altitudeAngle--21706e4f50.md) · [PointerEvent: azimuthAngle property](Web-API-PointerEvent-azimuthAngle--c0b9284234.md) · [PointerEvent: tiltY property](Web-API-PointerEvent-tiltY--aab6be4580.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/PointerEvent/tiltX) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/pointerevent/tiltx/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/pointerevent/tiltx/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.PointerEvent.tiltX`

## Reference text

The **`tiltX`** read-only property of the [PointerEvent](Web-API-PointerEvent--df12ce172a.md) interface is the angle (in degrees) between the _Y-Z plane_ of the pointer and the screen.
This property is typically only useful for a pen/stylus pointer type.

Depending on the specific hardware and platform, user agents will likely only receive one set of values for the transducer orientation relative to the screen plane — either `tiltX` and [tiltY](Web-API-PointerEvent-tiltY--aab6be4580.md) or [altitudeAngle](Web-API-PointerEvent-altitudeAngle--21706e4f50.md) and [azimuthAngle](Web-API-PointerEvent-azimuthAngle--c0b9284234.md).

[Source image: The tiltX angle of a pointer compared to the tiltY angle](https://developer.mozilla.org/en-US/docs/Web/API/PointerEvent/tiltX/tilt_x_y_angles.svg)

For an additional illustration of this property see [Figure 2 in the specification](https://w3c.github.io/pointerevents/#dom-pointerevent-tiltx).

## Value

The angle in degrees between the Y-Z plane of the pointer (stylus) and the screen. The range of values is `-90` to `90`, inclusive, where a positive value is a tilt to the right.
For devices that do not support this property, the value is `0`.

## Examples

This example illustrates simple accessing of the `tiltX` and [tiltY](Web-API-PointerEvent-tiltY--aab6be4580.md) properties.

```js
someElement.addEventListener("pointerdown", (event) => {
  processTilt(event.tiltX, event.tiltY);
});
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/PointerEvent/tiltX)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/PointerEvent/tiltX)

## See also

- [PointerEvent.tiltY](Web-API-PointerEvent-tiltY--aab6be4580.md)
- [PointerEvent.altitudeAngle](Web-API-PointerEvent-altitudeAngle--21706e4f50.md)
- [PointerEvent.azimuthAngle](Web-API-PointerEvent-azimuthAngle--c0b9284234.md)
