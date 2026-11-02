---
title: 'MDN — DOMMatrixReadOnly: rotateFromVector() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/DOMMatrixReadOnly/rotateFromVector
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 9e1586bd86ab45c460af52ff1088b154bc988a9774d60e54a2b8247e3b9d3f6d
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 180
---

# MDN — DOMMatrixReadOnly: rotateFromVector() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CanvasRenderingContext2D](Web-API-CanvasRenderingContext2D--5eedd329b2.md) · [CanvasRenderingContext2D: rotate() method](Web-API-CanvasRenderingContext2D-rotate--9b493b63c5.md) · [DOMMatrix](Web-API-DOMMatrix--9a7c72b90f.md) · [DOMMatrix: rotateFromVectorSelf() method](Web-API-DOMMatrix-rotateFromVectorSelf--229e866553.md) · [DOMMatrixReadOnly](Web-API-DOMMatrixReadOnly--bdf6670e1a.md) · [DOMMatrixReadOnly: rotate() method](Web-API-DOMMatrixReadOnly-rotate--49ce520e79.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/DOMMatrixReadOnly/rotateFromVector) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/dommatrixreadonly/rotatefromvector/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/dommatrixreadonly/rotatefromvector/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.DOMMatrixReadOnly.rotateFromVector`

## Reference text

*[worker availability: see upstream page]*

The `rotateFromVector()` method of the [DOMMatrixReadOnly](Web-API-DOMMatrixReadOnly--bdf6670e1a.md) interface is returns a new [DOMMatrix](Web-API-DOMMatrix--9a7c72b90f.md) created by rotating the source matrix by the angle between the specified vector and `(1, 0)`. The rotation angle is determined by the angle between the vector `(1,0)T` and `(x,y)T` in the clockwise direction, or `(+/-)arctan(y/x)`. If `x` and `y` are both `0`, the angle is specified as `0`. The original matrix is not altered.

To mutate the matrix as you rotate it by the angle between the specified vector and `(1, 0)`, see [DOMMatrix.rotateFromVectorSelf()](Web-API-DOMMatrix-rotateFromVectorSelf--229e866553.md).

## Syntax

```js-nolint
rotateFromVector()
rotateFromVector(rotX)
rotateFromVector(rotX, rotY)
```

### Parameters

- `rotX` *[optional]*
  - : A number; the x-coordinate of the x,y vector that determines the rotation angle. If undefined, `0` is used.
- `rotY` *[optional]*
  - : A number; the y-coordinate of the x,y vector that determines the rotation angle. If undefined, `0` is used.

### Return value

A [`DOMMatrix`](Web-API-DOMMatrix--9a7c72b90f.md).

## Examples

```js
const matrix = new DOMMatrix(); // create a matrix
console.log(matrix.toString()); // original value
// output: "matrix(1, 0, 0, 1, 0, 0)"

console.log(matrix.rotateFromVector().toString()); // defaults to `0`
// output: matrix(1, 0, 0, 1, 0, 0)

console.log(matrix.rotateFromVector(10, 20).toString());
// matrix(0.447, 0.894, -0.894, 0.447, 0, 0)

console.log(matrix.rotateFromVector(-5, 5).toString());
// matrix(-0.707, 0.707, -0.707, -0.707, 0, 0)

console.log(matrix.toString()); // matrix remains unchanged
// output: "matrix(1, 0, 0, 1, 0, 0)"
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/DOMMatrixReadOnly/rotateFromVector)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/DOMMatrixReadOnly/rotateFromVector)

## See also

- [DOMMatrix.rotateFromVectorSelf()](Web-API-DOMMatrix-rotateFromVectorSelf--229e866553.md)
- [DOMMatrixReadOnly.rotate()](Web-API-DOMMatrixReadOnly-rotate--49ce520e79.md)
- [DOMMatrixReadOnly.rotateAxisAngle()](Web-API-DOMMatrixReadOnly-rotateAxisAngle--f0ae7506a4.md)
- CSS [transform](../web-css/Web-CSS-Reference-Properties-transform--5b65cb0acf.md) property and [rotate3d()](../web-css/Web-CSS-Reference-Values-transform-function-rotate3d--3c0ff6a364.md) function
- CSS [rotate](https://developer.mozilla.org/en-US/docs/Web/CSS/rotate) property
- [CSS transforms](../web-css/Web-CSS-Guides-Transforms--03ddaefe3c.md) module
- SVG [`transform`](../web-svg/Web-SVG-Reference-Attribute-transform--b3403bd6de.md) attribute
- [CanvasRenderingContext2D](Web-API-CanvasRenderingContext2D--5eedd329b2.md) interface and [rotate()](Web-API-CanvasRenderingContext2D-rotate--9b493b63c5.md) method
