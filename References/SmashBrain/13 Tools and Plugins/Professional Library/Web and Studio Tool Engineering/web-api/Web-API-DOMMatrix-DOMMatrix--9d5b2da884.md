---
title: 'MDN — DOMMatrix: DOMMatrix() constructor'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/DOMMatrix/DOMMatrix
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: fa4ad69b0d6240baf66fa34c93e05b4f5ce4d50787d2b388e21bdf5b325de41c
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 194
---

# MDN — DOMMatrix: DOMMatrix() constructor

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DOMMatrix](Web-API-DOMMatrix--9a7c72b90f.md) · [DOMMatrix: fromMatrix() static method](Web-API-DOMMatrix-fromMatrix_static--7f0ec2c161.md) · [`matrix()` CSS function](../web-css/Web-CSS-Reference-Values-transform-function-matrix--409eee6451.md) · [`matrix3d()` CSS function](../web-css/Web-CSS-Reference-Values-transform-function-matrix3d--0b1c0f21dc.md) · [Float32Array](../web-javascript/Web-JavaScript-Reference-Global_Objects-Float32Array--86f60272ac.md) · [Float64Array](../web-javascript/Web-JavaScript-Reference-Global_Objects-Float64Array--bbeea2552d.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/DOMMatrix/DOMMatrix) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/dommatrix/dommatrix/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/dommatrix/dommatrix/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-constructor`
- browser-compat: `api.DOMMatrix.DOMMatrix`

## Reference text

*[worker availability: see upstream page]*

The **`DOMMatrix()`** constructor creates a new [DOMMatrix](Web-API-DOMMatrix--9a7c72b90f.md) object which represents a 4x4 matrix, suitable for 2D and 3D operations.

## Syntax

```js-nolint
new DOMMatrix()
new DOMMatrix(initString)
new DOMMatrix(initArray)
```

### Parameters

- `initString` *[optional]*
  - : A string representing a 2D or 3D matrix in CSS [matrix()](../web-css/Web-CSS-Reference-Values-transform-function-matrix--409eee6451.md) or [matrix3d()](../web-css/Web-CSS-Reference-Values-transform-function-matrix3d--0b1c0f21dc.md) format.
- `initArray` *[optional]*
  - : An array containing either 6 or 16 numbers in column-major order. Other array lengths throw a [TypeError](../web-javascript/Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md).
    - A 6-element array is interpreted as the matrix components `[m11, m12, m21, m22, m41, m42]`, creating a 2D matrix.
    - A 16-element array is interpreted as the matrix components `[m11, m12, m13, m14, m21, m22, m23, m24, m31, m32, m33, m34, m41, m42, m43, m44]`, creating a 3D matrix.

    If this argument is omitted, an identity matrix is created, i.e., equivalent to `[1, 0, 0, 1, 0, 0]`.

    If this argument is provided as a [Float32Array](../web-javascript/Web-JavaScript-Reference-Global_Objects-Float32Array--86f60272ac.md) or [Float64Array](../web-javascript/Web-JavaScript-Reference-Global_Objects-Float64Array--bbeea2552d.md), consider using the more performant static methods [DOMMatrix.fromFloat32Array()](https://developer.mozilla.org/en-US/docs/Web/API/DOMMatrix/fromFloat32Array_static) or [DOMMatrix.fromFloat64Array()](https://developer.mozilla.org/en-US/docs/Web/API/DOMMatrix/fromFloat64Array_static) instead.

### Return value

A new [DOMMatrix](Web-API-DOMMatrix--9a7c72b90f.md) object.

### Exceptions

- [TypeError](../web-javascript/Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md)
  - : Thrown if the argument is not a string or an array with a length other than 6 or 16.
- [SyntaxError](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/SyntaxError)
  - : Thrown if the string argument is not in a valid CSS [matrix()](../web-css/Web-CSS-Reference-Values-transform-function-matrix--409eee6451.md) or [matrix3d()](../web-css/Web-CSS-Reference-Values-transform-function-matrix3d--0b1c0f21dc.md) format.

## Examples

This example creates a DOMMatrix to use as an argument for calling [DOMPointReadOnly.matrixTransform()](https://developer.mozilla.org/en-US/docs/Web/API/DOMPointReadOnly/matrixTransform).

```js
const point = new DOMPoint(5, 4);
const scaleX = 2;
const scaleY = 3;
const translateX = 12;
const translateY = 8;
const angle = Math.PI / 2;
const matrix = new DOMMatrix([
  Math.cos(angle) * scaleX,
  Math.sin(angle) * scaleX,
  -Math.sin(angle) * scaleY,
  Math.cos(angle) * scaleY,
  translateX,
  translateY,
]);
const transformedPoint = point.matrixTransform(matrix);
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/DOMMatrix/DOMMatrix)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/DOMMatrix/DOMMatrix)

## See also

- [DOMMatrix.fromFloat32Array()](https://developer.mozilla.org/en-US/docs/Web/API/DOMMatrix/fromFloat32Array_static)
- [DOMMatrix.fromFloat64Array()](https://developer.mozilla.org/en-US/docs/Web/API/DOMMatrix/fromFloat64Array_static)
- [DOMMatrix.fromMatrix()](Web-API-DOMMatrix-fromMatrix_static--7f0ec2c161.md)
