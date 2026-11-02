---
title: 'MDN — DOMMatrix: rotateSelf() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/DOMMatrix/rotateSelf
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 5619a3bad72103977fa507b64eac4e05d7b1e80a2f79fba41801751534b7cba9
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 184
---

# MDN — DOMMatrix: rotateSelf() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CanvasRenderingContext2D](Web-API-CanvasRenderingContext2D--5eedd329b2.md) · [CanvasRenderingContext2D: resetTransform() method](Web-API-CanvasRenderingContext2D-resetTransform--4f03a2ac7f.md) · [CanvasRenderingContext2D: rotate() method](Web-API-CanvasRenderingContext2D-rotate--9b493b63c5.md) · [CanvasRenderingContext2D: setTransform() method](Web-API-CanvasRenderingContext2D-setTransform--c0db6b26a1.md) · [CanvasRenderingContext2D: transform() method](Web-API-CanvasRenderingContext2D-transform--c7107b285a.md) · [DOMMatrix](Web-API-DOMMatrix--9a7c72b90f.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/DOMMatrix/rotateSelf) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/dommatrix/rotateself/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/dommatrix/rotateself/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.DOMMatrix.rotateSelf`

## Reference text

*[worker availability: see upstream page]*

The `rotateSelf()` method of the [DOMMatrix](Web-API-DOMMatrix--9a7c72b90f.md) interface is a mutable transformation method that modifies a matrix. It rotates the source matrix around each of its axes by the specified number of degrees and returns the rotated matrix.

To rotate a matrix without mutating it, see [DOMMatrixReadOnly.rotate()](Web-API-DOMMatrixReadOnly-rotate--49ce520e79.md)

## Syntax

```js-nolint
rotateSelf()
rotateSelf(rotX)
rotateSelf(rotX, rotY)
rotateSelf(rotX, rotY, rotZ)
```

### Parameters

- `rotX`
  - : A number; the x-coordinate of the vector denoting the axis of rotation
- `rotY` *[optional]*
  - : A number; the y-coordinate of the vector denoting the axis of rotation.
- `rotZ` *[optional]*
  - : A number; the z-coordinate of the vector denoting the axis of rotation

If only one parameter is passed, `rotZ` is the value of `rotX`, and both `rotX` and `rotY` are `0`, and the rotation is a 2D rotation. If `rotX` and `rotY` are non-zero, the [`is2D`](https://developer.mozilla.org/en-US/docs/Web/API/DOMMatrixReadOnly/is2D) is `false`.

### Return value

Returns itself; the [`DOMMatrix`](Web-API-DOMMatrix--9a7c72b90f.md) rotated by the given
vectors.

## Examples

```js
const matrix = new DOMMatrix(); // create a matrix
console.log(matrix.toString()); // output: "matrix(1, 0, 0, 1, 0, 0)"
matrix.rotateSelf(30); // mutate it
console.log(matrix); // output: "matrix(0.866, 0.5, -0.5, 0.866, 0, 0)"
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/DOMMatrix/rotateSelf)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/DOMMatrix/rotateSelf)

## See also

- [DOMMatrixReadOnly.rotate()](Web-API-DOMMatrixReadOnly-rotate--49ce520e79.md)
- CSS [transform](../web-css/Web-CSS-Reference-Properties-transform--5b65cb0acf.md) property
- CSS [rotate](https://developer.mozilla.org/en-US/docs/Web/CSS/rotate) property
- CSS [transform-function](../web-css/Web-CSS-Reference-Values-transform-function--b633cc70ef.md) functions
  - [rotate()](../web-css/Web-CSS-Reference-Values-transform-function-rotate--537bed9523.md)
  - [rotate3d()](../web-css/Web-CSS-Reference-Values-transform-function-rotate3d--3c0ff6a364.md)
  - [rotateX()](../web-css/Web-CSS-Reference-Values-transform-function-rotateX--8374959fdb.md)
  - [rotateY()](../web-css/Web-CSS-Reference-Values-transform-function-rotateY--f1f9195136.md)
  - [rotateZ()](../web-css/Web-CSS-Reference-Values-transform-function-rotateZ--0f49641629.md)
- [CSS transforms](../web-css/Web-CSS-Guides-Transforms--03ddaefe3c.md) module
- SVG [`transform`](../web-svg/Web-SVG-Reference-Attribute-transform--b3403bd6de.md) attribute
- [CanvasRenderingContext2D](Web-API-CanvasRenderingContext2D--5eedd329b2.md) interface methods
  - [CanvasRenderingContext2D.rotate()](Web-API-CanvasRenderingContext2D-rotate--9b493b63c5.md)
  - [CanvasRenderingContext2D.transform()](Web-API-CanvasRenderingContext2D-transform--c7107b285a.md)
  - [CanvasRenderingContext2D.setTransform()](Web-API-CanvasRenderingContext2D-setTransform--c0db6b26a1.md)
  - [CanvasRenderingContext2D.resetTransform()](Web-API-CanvasRenderingContext2D-resetTransform--4f03a2ac7f.md)
