---
title: 'MDN — DOMMatrix: scale3dSelf() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/DOMMatrix/scale3dSelf
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: b3ac087f9a04896201bbd769fe4bd1fcd3285b3650c0256ae27f8d599273880a
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 192
---

# MDN — DOMMatrix: scale3dSelf() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CanvasRenderingContext2D](Web-API-CanvasRenderingContext2D--5eedd329b2.md) · [CanvasRenderingContext2D: transform() method](Web-API-CanvasRenderingContext2D-transform--c7107b285a.md) · [DOMMatrix](Web-API-DOMMatrix--9a7c72b90f.md) · [DOMMatrix: scaleSelf() method](Web-API-DOMMatrix-scaleSelf--20f9d297d8.md) · [DOMMatrixReadOnly: scale3d() method](Web-API-DOMMatrixReadOnly-scale3d--c5976dc20f.md) · [CSS transforms](../web-css/Web-CSS-Guides-Transforms--03ddaefe3c.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/DOMMatrix/scale3dSelf) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/dommatrix/scale3dself/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/dommatrix/scale3dself/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.DOMMatrix.scale3dSelf`

## Reference text

*[worker availability: see upstream page]*

The **`scale3dSelf()`** method of the [DOMMatrix](Web-API-DOMMatrix--9a7c72b90f.md) interface is a mutable transformation method that modifies a matrix by applying a specified scaling factor to all three axes, centered on the given origin, with a default origin of `(0, 0, 0)`, returning the 3D-scaled matrix.

To 3D-scale a matrix without mutating it, see [DOMMatrixReadOnly.scale3d()](Web-API-DOMMatrixReadOnly-scale3d--c5976dc20f.md), which creates a new scaled matrix while leaving the original unchanged.

## Syntax

```js-nolint
scale3dSelf()
scale3dSelf(scale)
scale3dSelf(scale, originX)
scale3dSelf(scale, originX, originY)
scale3dSelf(scale, originX, originY, originZ)
```

### Parameters

- `scale`
  - : A multiplier; the scale value. If no scale is supplied, this defaults to `1`. If scale is not 1, the [is2D](https://developer.mozilla.org/en-US/docs/Web/API/DOMMatrixReadOnly/is2D) property of the current matrix is set to `false`.
- `originX` *[optional]*
  - : An x-coordinate for the origin of the transformation. If no origin is supplied, this defaults to `0`.
- `originY` *[optional]*
  - : A y-coordinate for the origin of the transformation. If no origin is supplied, this defaults to `0`.
- `originZ` *[optional]*
  - : A z-coordinate for the origin of the transformation. If no origin is supplied, this defaults to `0`.

### Return value

Returns itself; a [DOMMatrix](Web-API-DOMMatrix--9a7c72b90f.md).

## Examples

```js
const matrix = new DOMMatrix();
console.log(matrix.scale3dSelf(2).toString());
/* matrix3d(
    2, 0, 0, 0, 
    0, 2, 0, 0, 
    0, 0, 2, 0, 
    0, 0, 0, 1) */
console.log(matrix.scale3dSelf(3.1, 25, 25, 1.25).toString());
/* matrix3d(
    6.2, 0, 0, 0,
    0, 6.2, 0, 0, 
    0, 0, 6.2, 0, 
    -105, -105, -5.25, 1) */
console.log(matrix.toString());
/* matrix3d(
    6.2, 0, 0, 0, 
    0, 6.2, 0, 0, 
    0, 0, 6.2, 0, 
    -105, -105, -5.25, 1) (same as above) */
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/DOMMatrix/scale3dSelf)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/DOMMatrix/scale3dSelf)

## See also

- [DOMMatrixReadOnly.scale3d()](Web-API-DOMMatrixReadOnly-scale3d--c5976dc20f.md)
- [DOMMatrix.scaleSelf()](Web-API-DOMMatrix-scaleSelf--20f9d297d8.md)
- CSS [transform](../web-css/Web-CSS-Reference-Properties-transform--5b65cb0acf.md) property and the [scale3d()](../web-css/Web-CSS-Reference-Values-transform-function-scale3d--ad74c56687.md) and [matrix3d()](../web-css/Web-CSS-Reference-Values-transform-function-matrix3d--0b1c0f21dc.md) functions
- [CSS transforms](../web-css/Web-CSS-Guides-Transforms--03ddaefe3c.md) module
- SVG [`transform`](../web-svg/Web-SVG-Reference-Attribute-transform--b3403bd6de.md) attribute
- [CanvasRenderingContext2D](Web-API-CanvasRenderingContext2D--5eedd329b2.md) interface [transform()](Web-API-CanvasRenderingContext2D-transform--c7107b285a.md) method
