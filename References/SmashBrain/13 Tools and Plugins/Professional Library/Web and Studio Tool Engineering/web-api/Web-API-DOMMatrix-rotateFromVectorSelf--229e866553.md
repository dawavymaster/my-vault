---
title: 'MDN — DOMMatrix: rotateFromVectorSelf() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/DOMMatrix/rotateFromVectorSelf
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 8ed2f032c678a380b3ac91d53bba9ab663aa0a47d4f8da3ee3266c7ec96ee1a1
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 187
---

# MDN — DOMMatrix: rotateFromVectorSelf() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CanvasRenderingContext2D](Web-API-CanvasRenderingContext2D--5eedd329b2.md) · [CanvasRenderingContext2D: rotate() method](Web-API-CanvasRenderingContext2D-rotate--9b493b63c5.md) · [DOMMatrix](Web-API-DOMMatrix--9a7c72b90f.md) · [DOMMatrix: rotateAxisAngleSelf() method](Web-API-DOMMatrix-rotateAxisAngleSelf--a0f2b9050a.md) · [DOMMatrix: rotateSelf() method](Web-API-DOMMatrix-rotateSelf--4872ee5167.md) · [DOMMatrixReadOnly: rotateFromVector() method](Web-API-DOMMatrixReadOnly-rotateFromVector--7d73e24149.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/DOMMatrix/rotateFromVectorSelf) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/dommatrix/rotatefromvectorself/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/dommatrix/rotatefromvectorself/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.DOMMatrix.rotateFromVectorSelf`

## Reference text

*[worker availability: see upstream page]*

The `rotateFromVectorSelf()` method of the [DOMMatrix](Web-API-DOMMatrix--9a7c72b90f.md) interface is a mutable transformation method that modifies a matrix by rotating the matrix by the angle between the specified vector and `(1, 0)`. The rotation angle is determined by the angle between the vector `(1,0)T` and `(x,y)T` in the clockwise direction, or `(+/-)arctan(y/x)`. If `x` and `y` are both `0`, the angle is specified as `0`, and the matrix is not altered.

To rotate a matrix from a vector without mutating it, see [DOMMatrixReadOnly.rotateFromVector()](Web-API-DOMMatrixReadOnly-rotateFromVector--7d73e24149.md), which creates a new rotated matrix while leaving the original unchanged.

## Syntax

```js-nolint
rotateFromVectorSelf()
rotateFromVectorSelf(rotX)
rotateFromVectorSelf(rotX, rotY)
```

### Parameters

- `rotX` *[optional]*
  - : A number; the x-coordinate of x,y vector that determines the rotation angle. If undefined, `0` is used.
- `rotY` *[optional]*
  - : A number; the y-coordinate of x,y vector that determines the rotation angle. If undefined, `0` is used.

### Return value

Returns itself; the updated [`DOMMatrix`](Web-API-DOMMatrix--9a7c72b90f.md).

## Examples

```js
const matrix = new DOMMatrix(); // create a matrix
console.log(matrix.rotateFromVectorSelf().toString());
// output: matrix(1, 0, 0, 1, 0, 0) (no rotation applied)
console.log(matrix.rotateFromVectorSelf(10, 20).toString());
// output: matrix(0.447, 0.894, -0.894, 0.447, 0, 0)
console.log(matrix.toString());
// output: matrix(0.447, 0.894, -0.894, 0.447, 0, 0) (same as above)
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/DOMMatrix/rotateFromVectorSelf)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/DOMMatrix/rotateFromVectorSelf)

## See also

- [DOMMatrixReadOnly.rotateFromVector()](Web-API-DOMMatrixReadOnly-rotateFromVector--7d73e24149.md)
- [DOMMatrix.rotateSelf()](Web-API-DOMMatrix-rotateSelf--4872ee5167.md)
- [DOMMatrix.rotateAxisAngleSelf()](Web-API-DOMMatrix-rotateAxisAngleSelf--a0f2b9050a.md)
- CSS [transform](../web-css/Web-CSS-Reference-Properties-transform--5b65cb0acf.md) property and [rotate3d()](../web-css/Web-CSS-Reference-Values-transform-function-rotate3d--3c0ff6a364.md) function
- CSS [rotate](https://developer.mozilla.org/en-US/docs/Web/CSS/rotate) property
- [CSS transforms](../web-css/Web-CSS-Guides-Transforms--03ddaefe3c.md) module
- SVG [`transform`](../web-svg/Web-SVG-Reference-Attribute-transform--b3403bd6de.md) attribute
- [CanvasRenderingContext2D](Web-API-CanvasRenderingContext2D--5eedd329b2.md) interface and [rotate()](Web-API-CanvasRenderingContext2D-rotate--9b493b63c5.md) method
