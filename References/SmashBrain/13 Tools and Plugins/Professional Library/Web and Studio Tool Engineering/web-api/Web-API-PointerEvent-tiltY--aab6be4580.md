---
title: 'MDN — PointerEvent: tiltY property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/PointerEvent/tiltY
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 2552a7b7ec79930df7e4399d79f4df2e597cf24b30d3ef75b8c7693f05dde56a
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 157
---

# MDN — PointerEvent: tiltY property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [PointerEvent](Web-API-PointerEvent--df12ce172a.md) · [PointerEvent: altitudeAngle property](Web-API-PointerEvent-altitudeAngle--21706e4f50.md) · [PointerEvent: azimuthAngle property](Web-API-PointerEvent-azimuthAngle--c0b9284234.md) · [PointerEvent: tiltX property](Web-API-PointerEvent-tiltX--4aa9ce7c4b.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/PointerEvent/tiltY) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/pointerevent/tilty/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/pointerevent/tilty/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.PointerEvent.tiltY`

## Reference text

The **`tiltY`** read-only property of the [PointerEvent](Web-API-PointerEvent--df12ce172a.md) interface is the angle (in degrees) between the _X-Z plane_ of the pointer and the screen.
This property is typically only useful for a pen/stylus pointer type.

Depending on the specific hardware and platform, user agents will likely only receive one set of values for the transducer orientation relative to the screen plane — either [tiltX](Web-API-PointerEvent-tiltX--4aa9ce7c4b.md) and `tiltY` or [altitudeAngle](Web-API-PointerEvent-altitudeAngle--21706e4f50.md) and [azimuthAngle](Web-API-PointerEvent-azimuthAngle--c0b9284234.md).

[Source image: The tiltX angle of a pointer compared to the tiltY angle](https://developer.mozilla.org/en-US/docs/Web/API/PointerEvent/tiltY/tilt_x_y_angles.svg)

For an additional illustration of this property, see [Figure 3 in the specification](https://w3c.github.io/pointerevents/#dom-pointerevent-tilty).

## Value

The angle in degrees between the X-Z plane of the pointer (stylus) and the screen.
The range of values is `-90` to `90`, inclusive, where a positive value is a tilt towards the user.
For devices that do not support this property, the value is `0`.

## Examples

This example illustrates simple accessing of the [tiltX](Web-API-PointerEvent-tiltX--4aa9ce7c4b.md) and `tiltY` properties.

```js
someElement.addEventListener("pointerdown", (event) => {
  processTilt(event.tiltX, event.tiltY);
});
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/PointerEvent/tiltY)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/PointerEvent/tiltY)

## See also

- [PointerEvent.tiltX](Web-API-PointerEvent-tiltX--4aa9ce7c4b.md)
- [PointerEvent.altitudeAngle](Web-API-PointerEvent-altitudeAngle--21706e4f50.md)
- [PointerEvent.azimuthAngle](Web-API-PointerEvent-azimuthAngle--c0b9284234.md)
