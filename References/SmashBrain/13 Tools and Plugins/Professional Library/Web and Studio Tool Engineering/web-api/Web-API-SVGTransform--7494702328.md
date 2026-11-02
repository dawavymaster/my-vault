---
title: MDN — SVGTransform
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/SVGTransform
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 817015169f073a41037beee3e935dcf3af5578f7664b8a10a1f9c8c20766e978
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 333
---

# MDN — SVGTransform

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DOMMatrix](Web-API-DOMMatrix--9a7c72b90f.md) · [SVGTransform: matrix property](Web-API-SVGTransform-matrix--d364235739.md) · [SVGTransformList](Web-API-SVGTransformList--b4a784b5e6.md) · [transform](../web-svg/Web-SVG-Reference-Attribute-transform--b3403bd6de.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/SVGTransform) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/svgtransform/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/svgtransform/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.SVGTransform`

## Reference text

The **`SVGTransform`** interface reflects one of the component transformations within an [SVGTransformList](Web-API-SVGTransformList--b4a784b5e6.md); thus, an `SVGTransform` object corresponds to a single component (e.g., `scale(…)` or `matrix(…)`) within a [transform](../web-svg/Web-SVG-Reference-Attribute-transform--b3403bd6de.md) attribute.

An `SVGTransform` object can be designated as read only, which means that attempts to modify the object will result in an exception being thrown.

## Instance properties

- [type](https://developer.mozilla.org/en-US/docs/Web/API/SVGTransform/type) *[read-only]*
  - : The type of the value as specified by one of the `SVG_TRANSFORM_*` constants defined on this interface.
- [angle](https://developer.mozilla.org/en-US/docs/Web/API/SVGTransform/angle) *[read-only]*
  - : The angle as a floating point value. A convenience attribute for `SVG_TRANSFORM_ROTATE`, `SVG_TRANSFORM_SKEWX` and `SVG_TRANSFORM_SKEWY`. For `SVG_TRANSFORM_MATRIX`, `SVG_TRANSFORM_TRANSLATE` and `SVG_TRANSFORM_SCALE`, `angle` will be zero.
- [matrix](Web-API-SVGTransform-matrix--d364235739.md) *[read-only]*
  - : The matrix as a [DOMMatrix](Web-API-DOMMatrix--9a7c72b90f.md) that represents this transformation. The matrix object is live, meaning that any changes made to the `SVGTransform` object are immediately reflected in the matrix object and vice versa. In case the matrix object is changed directly (i.e., without using the methods on the `SVGTransform` interface itself) then the type of the `SVGTransform` changes to `SVG_TRANSFORM_MATRIX`.

## Instance methods

- [setMatrix()](https://developer.mozilla.org/en-US/docs/Web/API/SVGTransform/setMatrix)
  - : Sets the transform type to `SVG_TRANSFORM_MATRIX`, with parameter matrix defining the new transformation. Note that the values from the parameter `matrix` are copied.
- [setTranslate()](https://developer.mozilla.org/en-US/docs/Web/API/SVGTransform/setTranslate)
  - : Sets the transform type to `SVG_TRANSFORM_TRANSLATE`, with parameters `tx` and `ty` defining the translation amounts.
- [setScale()](https://developer.mozilla.org/en-US/docs/Web/API/SVGTransform/setScale)
  - : Sets the transform type to `SVG_TRANSFORM_SCALE`, with parameters `sx` and `sy` defining the scale amounts.
- [setRotate()](https://developer.mozilla.org/en-US/docs/Web/API/SVGTransform/setRotate)
  - : Sets the transform type to `SVG_TRANSFORM_ROTATE`, with parameter `angle` defining the rotation angle and parameters `cx` and `cy` defining the optional center of rotation.
- [setSkewX()](https://developer.mozilla.org/en-US/docs/Web/API/SVGTransform/setSkewX)
  - : Sets the transform type to `SVG_TRANSFORM_SKEWX`, with parameter `angle` defining the amount of skew.
- [setSkewY()](https://developer.mozilla.org/en-US/docs/Web/API/SVGTransform/setSkewY)
  - : Sets the transform type to `SVG_TRANSFORM_SKEWY`, with parameter `angle` defining the amount of skew.

## Static properties

- `SVG_TRANSFORM_UNKNOWN` (0)
  - : The unit type is not one of predefined unit types. It is invalid to attempt to define a new value of this type or to attempt to switch an existing value to this type.
- `SVG_TRANSFORM_MATRIX` (1)
  - : A `matrix(…)` transformation.
- `SVG_TRANSFORM_TRANSLATE` (2)
  - : A `translate(…)` transformation.
- `SVG_TRANSFORM_SCALE` (3)
  - : A `scale(…)` transformation.
- `SVG_TRANSFORM_ROTATE` (4)
  - : A `rotate(…)` transformation.
- `SVG_TRANSFORM_SKEWX` (5)
  - : A `skewx(…)` transformation.
- `SVG_TRANSFORM_SKEWY` (6)
  - : A `skewy(…)` transformation.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/SVGTransform)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/SVGTransform)
