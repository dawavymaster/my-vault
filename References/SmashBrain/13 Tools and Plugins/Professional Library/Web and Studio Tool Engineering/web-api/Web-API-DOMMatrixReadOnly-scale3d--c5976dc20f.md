---
title: 'MDN — DOMMatrixReadOnly: scale3d() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/DOMMatrixReadOnly/scale3d
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 4d93300084a00d2b38e0c9d213295a5961554637361ceee8a528935c44576d9a
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 193
---

# MDN — DOMMatrixReadOnly: scale3d() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CanvasRenderingContext2D](Web-API-CanvasRenderingContext2D--5eedd329b2.md) · [CanvasRenderingContext2D: transform() method](Web-API-CanvasRenderingContext2D-transform--c7107b285a.md) · [DOMMatrix](Web-API-DOMMatrix--9a7c72b90f.md) · [DOMMatrix: scale3dSelf() method](Web-API-DOMMatrix-scale3dSelf--08739515ab.md) · [DOMMatrixReadOnly](Web-API-DOMMatrixReadOnly--bdf6670e1a.md) · [DOMMatrixReadOnly: scale() method](Web-API-DOMMatrixReadOnly-scale--575546e416.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/DOMMatrixReadOnly/scale3d) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/dommatrixreadonly/scale3d/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/dommatrixreadonly/scale3d/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.DOMMatrixReadOnly.scale3d`

## Reference text

*[worker availability: see upstream page]*

The **`scale3d()`** method of the [DOMMatrixReadOnly](Web-API-DOMMatrixReadOnly--bdf6670e1a.md) interface creates a new matrix which is the result of a 3D scale transform being applied
to the matrix. It returns a new [DOMMatrix](Web-API-DOMMatrix--9a7c72b90f.md) created by scaling the source 3d matrix by the given scale factor centered on the origin point specified by the origin parameters, with a default origin of `(0, 0, 0)`. The original matrix is not modified.

To mutate the matrix as you 3D-scale it, see [DOMMatrix.scale3dSelf()](Web-API-DOMMatrix-scale3dSelf--08739515ab.md)

## Syntax

```js-nolint
scale3d()
scale3d(scale)
scale3d(scale, originX)
scale3d(scale, originX, originY)
scale3d(scale, originX, originY, originZ)
```

### Parameters

- `scale`
  - : A multiplier; the scale value. If no scale is supplied, this defaults to `1`.
- `originX` *[optional]*
  - : An x-coordinate for the origin of the transformation. If no origin is supplied, this defaults to `0`.
- `originY` *[optional]*
  - : A y-coordinate for the origin of the transformation. If no origin is supplied, this defaults to `0`.
- `originZ` *[optional]*
  - : A z-coordinate for the origin of the transformation. If this value is `0`, the default if omitted, the resulting matrix may not be 3d.

### Return value

A [DOMMatrix](Web-API-DOMMatrix--9a7c72b90f.md).

## Examples

```js
const matrix = new DOMMatrix();
console.log(matrix.toString()); // no transforms applied
// matrix(1, 0, 0, 1, 0, 0)

console.log(matrix.scale3d(2).toString());
/* matrix3d(
    2, 0, 0, 0, 
    0, 2, 0, 0, 
    0, 0, 2, 0, 
    0, 0, 0, 1) */
console.log(matrix.scale3d(0.5, 25, 25, 1.25).toString());
/* matrix3d(
    0.5, 0, 0, 0, 
    0, 0.5, 0, 0, 
    0, 0, 0.5, 0, 1
    2.5, 12.5, 0.625, 1) */
console.log(matrix.toString()); // original matrix is unchanged
// matrix(1, 0, 0, 1, 0, 0)
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/DOMMatrixReadOnly/scale3d)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/DOMMatrixReadOnly/scale3d)

## See also

- [DOMMatrix.scale3dSelf()](Web-API-DOMMatrix-scale3dSelf--08739515ab.md)
- [DOMMatrixReadOnly.scale()](Web-API-DOMMatrixReadOnly-scale--575546e416.md)
- CSS [transform](../web-css/Web-CSS-Reference-Properties-transform--5b65cb0acf.md) property and [scale3d()](../web-css/Web-CSS-Reference-Values-transform-function-scale3d--ad74c56687.md) and [matrix3d()](../web-css/Web-CSS-Reference-Values-transform-function-matrix3d--0b1c0f21dc.md) functions
- [CSS transforms](../web-css/Web-CSS-Guides-Transforms--03ddaefe3c.md) module
- SVG [`transform`](../web-svg/Web-SVG-Reference-Attribute-transform--b3403bd6de.md) attribute
- [CanvasRenderingContext2D](Web-API-CanvasRenderingContext2D--5eedd329b2.md) interface's [CanvasRenderingContext2D.transform()](Web-API-CanvasRenderingContext2D-transform--c7107b285a.md) method
