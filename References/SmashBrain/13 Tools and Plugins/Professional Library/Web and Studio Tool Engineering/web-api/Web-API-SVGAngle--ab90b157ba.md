---
title: MDN — SVGAngle
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/SVGAngle
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: de978bd9b57adfaf0d4ad789c06c6ffe4933c9b1507d8228602425da4719fefe
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 328
---

# MDN — SVGAngle

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [SVGAngle: newValueSpecifiedUnits() method](Web-API-SVGAngle-newValueSpecifiedUnits--35e968fc0d.md) · [`<angle>` CSS type](../web-css/Web-CSS-Reference-Values-angle--351b81e429.md) · [`<number>` CSS type](../web-css/Web-CSS-Reference-Values-number--b3ba697ee0.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/SVGAngle) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/svgangle/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/svgangle/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.SVGAngle`

## Reference text

The `SVGAngle` interface is used to represent a value that can be an [&lt;angle&gt;](../web-css/Web-CSS-Reference-Values-angle--351b81e429.md) or [&lt;number&gt;](../web-css/Web-CSS-Reference-Values-number--b3ba697ee0.md) value.

The `SVGAngle` returned from [SVGAnimatedAngle.animVal](https://developer.mozilla.org/en-US/docs/Web/API/SVGAnimatedAngle/animVal) and [SVGAnimatedAngle.baseVal](https://developer.mozilla.org/en-US/docs/Web/API/SVGAnimatedAngle/baseVal) is read only, but the `SVGAngle` returned from [SVGSVGElement.createSVGAngle()](https://developer.mozilla.org/en-US/docs/Web/API/SVGSVGElement/createSVGAngle) is writable. When designated as read only, attempts to modify the object will result in an exception being thrown.

An `SVGAngle` object can be associated with a particular element. The associated element is used to determine which element's content attribute to update if the object reflects an attribute. Unless otherwise described, an `SVGAngle` object is not associated with any element.

Every `SVGAngle` object operates in one of two modes:

1. **_Reflect the base value_** of a reflected animatable attribute (being exposed through the [baseVal](https://developer.mozilla.org/en-US/docs/Web/API/SVGAnimatedAngle/baseVal) member of an [SVGAnimatedAngle](https://developer.mozilla.org/en-US/docs/Web/API/SVGAnimatedAngle)),
2. **_Be detached_,** which is the case for `SVGAngle` objects created with [SVGSVGElement.createSVGAngle()](https://developer.mozilla.org/en-US/docs/Web/API/SVGSVGElement/createSVGAngle).

## Instance properties

- [SVGAngle.unitType](https://developer.mozilla.org/en-US/docs/Web/API/SVGAngle/unitType) *[read-only]*
  - : The type of the value as specified by one of the `SVG_ANGLETYPE_*` constants defined on this interface.
- [SVGAngle.value](https://developer.mozilla.org/en-US/docs/Web/API/SVGAngle/value)
  - : The value as a floating point value, in user units. Setting this attribute will cause `valueInSpecifiedUnits` and `valueAsString` to be updated automatically to reflect this setting.
- [SVGAngle.valueInSpecifiedUnits](https://developer.mozilla.org/en-US/docs/Web/API/SVGAngle/valueInSpecifiedUnits)
  - : The value as a floating point value, in the units expressed by `unitType`. Setting this attribute will cause `value` and `valueAsString` to be updated automatically to reflect this setting.
- [SVGAngle.valueAsString](https://developer.mozilla.org/en-US/docs/Web/API/SVGAngle/valueAsString)
  - : The value as a string value, in the units expressed by `unitType`. Setting this attribute will cause `value`, `valueInSpecifiedUnits`, and `unitType` to be updated automatically to reflect this setting.

## Instance methods

- [SVGAngle.convertToSpecifiedUnits()](https://developer.mozilla.org/en-US/docs/Web/API/SVGAngle/convertToSpecifiedUnits)
  - : Preserve the same underlying stored value, but reset the stored unit identifier to the given `unitType`. Object attributes `unitType`, `valueInSpecifiedUnits`, and `valueAsString` might be modified as a result of this method.
- [SVGAngle.newValueSpecifiedUnits()](Web-API-SVGAngle-newValueSpecifiedUnits--35e968fc0d.md)
  - : Reset the value as a number with an associated unitType, thereby replacing the values for all of the attributes on the object.

## Static properties

- `SVG_ANGLETYPE_UNKNOWN` (0)
  - : Some unknown type of value.
- `SVG_ANGLETYPE_UNSPECIFIED` (1)
  - : A unitless [&lt;number&gt;](../web-css/Web-CSS-Reference-Values-number--b3ba697ee0.md) interpreted as a value in degrees.
- `SVG_ANGLETYPE_DEG` (2)
  - : An [&lt;angle&gt;](../web-css/Web-CSS-Reference-Values-angle--351b81e429.md) with a `deg` unit.
- `SVG_ANGLETYPE_RAD` (3)
  - : An [&lt;angle&gt;](../web-css/Web-CSS-Reference-Values-angle--351b81e429.md) with a `rad` unit.
- `SVG_ANGLETYPE_GRAD` (4)
  - : An [&lt;angle&gt;](../web-css/Web-CSS-Reference-Values-angle--351b81e429.md) with a `grad` unit.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/SVGAngle)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/SVGAngle)
