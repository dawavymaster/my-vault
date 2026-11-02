---
title: 'MDN — DOMMatrixReadOnly: rotate() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/DOMMatrixReadOnly/rotate
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 13f49443aab74c9e5e12ed6f03065af8ec6673c1d49d1aac9e5596d0ddf35ace
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 184
---

# MDN — DOMMatrixReadOnly: rotate() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CanvasRenderingContext2D](Web-API-CanvasRenderingContext2D--5eedd329b2.md) · [CanvasRenderingContext2D: rotate() method](Web-API-CanvasRenderingContext2D-rotate--9b493b63c5.md) · [DOMMatrix](Web-API-DOMMatrix--9a7c72b90f.md) · [DOMMatrix: rotateSelf() method](Web-API-DOMMatrix-rotateSelf--4872ee5167.md) · [DOMMatrixReadOnly](Web-API-DOMMatrixReadOnly--bdf6670e1a.md) · [DOMMatrixReadOnly: rotateAxisAngle() method](Web-API-DOMMatrixReadOnly-rotateAxisAngle--f0ae7506a4.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/DOMMatrixReadOnly/rotate) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/dommatrixreadonly/rotate/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/dommatrixreadonly/rotate/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.DOMMatrixReadOnly.rotate`

## Reference text

*[worker availability: see upstream page]*

The `rotate()` method of the [DOMMatrixReadOnly](Web-API-DOMMatrixReadOnly--bdf6670e1a.md) interface returns a new [DOMMatrix](Web-API-DOMMatrix--9a7c72b90f.md) created by rotating the source matrix around each of its axes by the specified number of degrees. The original matrix is not altered.

To mutate the matrix as you rotate it, see [DOMMatrix.rotateSelf()](Web-API-DOMMatrix-rotateSelf--4872ee5167.md).

## Syntax

```js-nolint
rotate()
rotate(rotX)
rotate(rotX, rotY)
rotate(rotX, rotY, rotZ)
```

### Parameters

- `rotX`
  - : A number; the x-coordinate of the vector denoting the axis of rotation. If non-zero, [`is2D`](https://developer.mozilla.org/en-US/docs/Web/API/DOMMatrixReadOnly/is2D) is false.
- `rotY` *[optional]*
  - : A number; the y-coordinate of the vector denoting the axis of rotation. If non-zero, [`is2D`](https://developer.mozilla.org/en-US/docs/Web/API/DOMMatrixReadOnly/is2D) is false.
- `rotZ` *[optional]*
  - : A number; the z-coordinate of the vector denoting the axis of rotation.

If only `rotX` is passed, then `rotX` is used as the value for the z-coordinate, and the x- and -y-coordinates are both set to zero.

### Return value

A [`DOMMatrix`](Web-API-DOMMatrix--9a7c72b90f.md).

## Examples

```js
const matrix = new DOMMatrix(); // create a matrix
console.log(matrix.toString());
// output: "matrix(1, 0, 0, 1, 0, 0)"

const rotated = matrix.rotate(30); // rotation and assignment
console.log(matrix.toString()); // original matrix is unchanged
// output: "matrix(1, 0, 0, 1, 0, 0)"
console.log(rotated.toString());
// output: "matrix(0.866, 0.5, -0.5, 0.866, 0, 0)"
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/DOMMatrixReadOnly/rotate)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/DOMMatrixReadOnly/rotate)

## See also

- [DOMMatrix.rotateSelf()](Web-API-DOMMatrix-rotateSelf--4872ee5167.md)
- [DOMMatrixReadOnly.rotateAxisAngle()](Web-API-DOMMatrixReadOnly-rotateAxisAngle--f0ae7506a4.md)
- [DOMMatrixReadOnly.rotateFromVector()](Web-API-DOMMatrixReadOnly-rotateFromVector--7d73e24149.md)
- CSS [transform](../web-css/Web-CSS-Reference-Properties-transform--5b65cb0acf.md) property and [rotate3d()](../web-css/Web-CSS-Reference-Values-transform-function-rotate3d--3c0ff6a364.md) function
- CSS [rotate](https://developer.mozilla.org/en-US/docs/Web/CSS/rotate) property
- [CSS transforms](../web-css/Web-CSS-Guides-Transforms--03ddaefe3c.md) module
- SVG [`transform`](../web-svg/Web-SVG-Reference-Attribute-transform--b3403bd6de.md) attribute
- [CanvasRenderingContext2D](Web-API-CanvasRenderingContext2D--5eedd329b2.md) interface and [rotate()](Web-API-CanvasRenderingContext2D-rotate--9b493b63c5.md) method
