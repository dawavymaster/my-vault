---
title: 'MDN — PointerEvent: PointerEvent() constructor'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/PointerEvent/PointerEvent
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: ba905361b3673b6b3bf337e63081bcef09630380dba50aae2009d8f077f51d95
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 215
---

# MDN — PointerEvent: PointerEvent() constructor

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [MouseEvent: MouseEvent() constructor](Web-API-MouseEvent-MouseEvent--67ec2a0c99.md) · [PointerEvent](Web-API-PointerEvent--df12ce172a.md) · [PointerEvent: altitudeAngle property](Web-API-PointerEvent-altitudeAngle--21706e4f50.md) · [PointerEvent: azimuthAngle property](Web-API-PointerEvent-azimuthAngle--c0b9284234.md) · [PointerEvent: isPrimary property](Web-API-PointerEvent-isPrimary--929f42e638.md) · [PointerEvent: pointerId property](Web-API-PointerEvent-pointerId--dad4d5a47e.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/PointerEvent/PointerEvent) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/pointerevent/pointerevent/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/pointerevent/pointerevent/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-constructor`
- browser-compat: `api.PointerEvent.PointerEvent`

## Reference text

The **`PointerEvent()`** constructor creates a new synthetic
and untrusted [PointerEvent](Web-API-PointerEvent--df12ce172a.md) object instance.

## Syntax

```js-nolint
new PointerEvent(type)
new PointerEvent(type, options)
```

### Parameters

- `type`
  - : A string representing the name of the event
    (see [PointerEvent event types](Web-API-PointerEvent--df12ce172a.md)).
- `options` *[optional]*
  - : An object that, _in addition of the properties defined in [MouseEvent()](Web-API-MouseEvent-MouseEvent--67ec2a0c99.md)_, can have the following properties:
    - `pointerId`
      - : A number, defaulting to `0`, that sets the value of the instance's [PointerEvent.pointerId](Web-API-PointerEvent-pointerId--dad4d5a47e.md).
    - `width`
      - : A number, defaulting to `1`, that sets the value of the instance's [PointerEvent.width](https://developer.mozilla.org/en-US/docs/Web/API/PointerEvent/width).
    - `height`
      - : A number, defaulting to `1`, that sets the value of the instance's [PointerEvent.height](https://developer.mozilla.org/en-US/docs/Web/API/PointerEvent/height).
    - `pressure`
      - : A number, defaulting to `0`, that sets the value of the instance's [PointerEvent.pressure](https://developer.mozilla.org/en-US/docs/Web/API/PointerEvent/pressure).
    - `tangentialPressure`
      - : A number, defaulting to `0`, that sets the value of the instance's [PointerEvent.tangentialPressure](https://developer.mozilla.org/en-US/docs/Web/API/PointerEvent/tangentialPressure).
    - `altitudeAngle`
      - : A number that sets the value of the instance's [PointerEvent.altitudeAngle](Web-API-PointerEvent-altitudeAngle--21706e4f50.md).
    - `azimuthAngle`
      - : A number that sets the value of the instance's [PointerEvent.azimuthAngle](Web-API-PointerEvent-azimuthAngle--c0b9284234.md).
    - `tiltX`
      - : A number that sets the value of the instance's [PointerEvent.tiltX](Web-API-PointerEvent-tiltX--4aa9ce7c4b.md).
    - `tiltY`
      - : A number that sets the value of the instance's [PointerEvent.tiltY](Web-API-PointerEvent-tiltY--aab6be4580.md).
    - `twist`
      - : A number, defaulting to `0`, that sets the value of the instance's [PointerEvent.twist](https://developer.mozilla.org/en-US/docs/Web/API/PointerEvent/twist).
    - `pointerType`
      - : A string, defaulting to `""` that sets the value of the instance's [PointerEvent.pointerType](https://developer.mozilla.org/en-US/docs/Web/API/PointerEvent/pointerType).
    - `isPrimary`
      - : A boolean value, defaulting to `false` that sets the value of the instance's [PointerEvent.isPrimary](Web-API-PointerEvent-isPrimary--929f42e638.md).

### Return value

A new [PointerEvent](Web-API-PointerEvent--df12ce172a.md) object.

## Examples

```js
const moveEvent = new PointerEvent("pointermove");

const downEvent = new PointerEvent("pointerdown", {
  pointerId: 1,
  bubbles: true,
  cancelable: true,
  pointerType: "touch",
  width: 100,
  height: 100,
  isPrimary: true,
});
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/PointerEvent/PointerEvent)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/PointerEvent/PointerEvent)
