---
title: 'MDN — DOMMatrix: rotateAxisAngleSelf() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/DOMMatrix/rotateAxisAngleSelf
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 20c12f25826494a640e905d22e10883924b3b7bec0b711da4a751f681bf1761b
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 194
---

# MDN — DOMMatrix: rotateAxisAngleSelf() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CanvasRenderingContext2D](Web-API-CanvasRenderingContext2D--5eedd329b2.md) · [CanvasRenderingContext2D: rotate() method](Web-API-CanvasRenderingContext2D-rotate--9b493b63c5.md) · [DOMMatrix](Web-API-DOMMatrix--9a7c72b90f.md) · [DOMMatrix: rotateFromVectorSelf() method](Web-API-DOMMatrix-rotateFromVectorSelf--229e866553.md) · [DOMMatrix: rotateSelf() method](Web-API-DOMMatrix-rotateSelf--4872ee5167.md) · [DOMMatrixReadOnly: rotateAxisAngle() method](Web-API-DOMMatrixReadOnly-rotateAxisAngle--f0ae7506a4.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/DOMMatrix/rotateAxisAngleSelf) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/dommatrix/rotateaxisangleself/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/dommatrix/rotateaxisangleself/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.DOMMatrix.rotateAxisAngleSelf`

## Reference text

*[worker availability: see upstream page]*

The `rotateAxisAngleSelf()` method of the [DOMMatrix](Web-API-DOMMatrix--9a7c72b90f.md) interface is a transformation method that rotates the source matrix by the given vector and angle, returning the altered matrix.

To rotate a matrix without mutating it, see [DOMMatrixReadOnly.rotateAxisAngle()](Web-API-DOMMatrixReadOnly-rotateAxisAngle--f0ae7506a4.md), which creates a new rotated matrix while leaving the original unchanged.

## Syntax

```js-nolint
rotateAxisAngleSelf()
rotateAxisAngleSelf(rotX)
rotateAxisAngleSelf(rotX, rotY)
rotateAxisAngleSelf(rotX, rotY, rotZ)
rotateAxisAngleSelf(rotX, rotY, rotZ, angle)
```

### Parameters

- `rotX`
  - : A number; the x-coordinate of the vector denoting the axis of rotation. If non-zero, [is2D](https://developer.mozilla.org/en-US/docs/Web/API/DOMMatrixReadOnly/is2D) is false.
- `rotY` *[optional]*
  - : A number; the y-coordinate of the vector denoting the axis of rotation. If undefined, the `rotX` value is used. If non-zero, [is2D](https://developer.mozilla.org/en-US/docs/Web/API/DOMMatrixReadOnly/is2D) is false.
- `rotZ` *[optional]*
  - : A number; the z-coordinate of the vector denoting the axis of rotation. If undefined, the `rotX` value is used.
- `angle` *[optional]*
  - : A number; the angle of the rotation around the axis vector, in degrees.

If `rotY` and `rotZ` are both missing, `rotZ` is set to the value of `rotX`, and both `rotX` and `rotY` are `0`.

### Return value

A [`DOMMatrix`](Web-API-DOMMatrix--9a7c72b90f.md).

## Examples

```js
const matrix = new DOMMatrix(); // create a matrix
console.log(matrix.rotateAxisAngleSelf(10, 20, 30, 45).toString());
/* "matrix3d(
    0.728, 0.609, -0.315, 0, 
    -0.525, 0.791, 0.315, 0, 
    0.441, -0.063, 0.895, 
    0, 0, 0, 0, 1)" */
console.log(matrix.toString());
/* "matrix3d(
    0.728, 0.609, -0.315, 0, 
    -0.525, 0.791, 0.315, 0, 
    0.441, -0.063, 0.895, 0, 
    0, 0, 0, 1)" */
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/DOMMatrix/rotateAxisAngleSelf)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/DOMMatrix/rotateAxisAngleSelf)

## See also

- [DOMMatrixReadOnly.rotateAxisAngle()](Web-API-DOMMatrixReadOnly-rotateAxisAngle--f0ae7506a4.md)
- [DOMMatrix.rotateSelf()](Web-API-DOMMatrix-rotateSelf--4872ee5167.md)
- [DOMMatrix.rotateFromVectorSelf()](Web-API-DOMMatrix-rotateFromVectorSelf--229e866553.md)
- CSS [transform](../web-css/Web-CSS-Reference-Properties-transform--5b65cb0acf.md) property and [rotate3d()](../web-css/Web-CSS-Reference-Values-transform-function-rotate3d--3c0ff6a364.md) function
- CSS [rotate](https://developer.mozilla.org/en-US/docs/Web/CSS/rotate) property
- [CSS transforms](../web-css/Web-CSS-Guides-Transforms--03ddaefe3c.md) module
- SVG [`transform`](../web-svg/Web-SVG-Reference-Attribute-transform--b3403bd6de.md) attribute
- [CanvasRenderingContext2D](Web-API-CanvasRenderingContext2D--5eedd329b2.md) interface and [rotate()](Web-API-CanvasRenderingContext2D-rotate--9b493b63c5.md) method
