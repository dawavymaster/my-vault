---
title: 'MDN — DOMMatrixReadOnly: DOMMatrixReadOnly() constructor'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/DOMMatrixReadOnly/DOMMatrixReadOnly
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: af9e37c022e77357ac70622ef8599fa22fc9d07fbece760f65fa4b9acd84c876
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 194
---

# MDN — DOMMatrixReadOnly: DOMMatrixReadOnly() constructor

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DOMMatrixReadOnly](Web-API-DOMMatrixReadOnly--bdf6670e1a.md) · [DOMMatrixReadOnly: fromMatrix() static method](Web-API-DOMMatrixReadOnly-fromMatrix_static--3cd64f573f.md) · [`matrix()` CSS function](../web-css/Web-CSS-Reference-Values-transform-function-matrix--409eee6451.md) · [`matrix3d()` CSS function](../web-css/Web-CSS-Reference-Values-transform-function-matrix3d--0b1c0f21dc.md) · [Float32Array](../web-javascript/Web-JavaScript-Reference-Global_Objects-Float32Array--86f60272ac.md) · [Float64Array](../web-javascript/Web-JavaScript-Reference-Global_Objects-Float64Array--bbeea2552d.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/DOMMatrixReadOnly/DOMMatrixReadOnly) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/dommatrixreadonly/dommatrixreadonly/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/dommatrixreadonly/dommatrixreadonly/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-constructor`
- browser-compat: `api.DOMMatrixReadOnly.DOMMatrixReadOnly`

## Reference text

*[worker availability: see upstream page]*

The **`DOMMatrixReadOnly()`** constructor creates a new [DOMMatrixReadOnly](Web-API-DOMMatrixReadOnly--bdf6670e1a.md) object which represents a 4x4 matrix, suitable for 2D and 3D operations.

## Syntax

```js-nolint
new DOMMatrixReadOnly()
new DOMMatrixReadOnly(initString)
new DOMMatrixReadOnly(initArray)
```

### Parameters

- `initString` *[optional]*
  - : A string representing a 2D or 3D matrix in CSS [matrix()](../web-css/Web-CSS-Reference-Values-transform-function-matrix--409eee6451.md) or [matrix3d()](../web-css/Web-CSS-Reference-Values-transform-function-matrix3d--0b1c0f21dc.md) format.
- `initArray` *[optional]*
  - : An array containing either 6 or 16 numbers in column-major order. Other array lengths throw a [TypeError](../web-javascript/Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md).
    - A 6-element array is interpreted as the matrix components `[m11, m12, m21, m22, m41, m42]`, creating a 2D matrix.
    - A 16-element array is interpreted as the matrix components `[m11, m12, m13, m14, m21, m22, m23, m24, m31, m32, m33, m34, m41, m42, m43, m44]`, creating a 3D matrix.

    If this argument is omitted, an identity matrix is created, i.e., equivalent to `[1, 0, 0, 1, 0, 0]`.

    If this argument is provided as a [Float32Array](../web-javascript/Web-JavaScript-Reference-Global_Objects-Float32Array--86f60272ac.md) or [Float64Array](../web-javascript/Web-JavaScript-Reference-Global_Objects-Float64Array--bbeea2552d.md), consider using the more performant static methods [DOMMatrixReadOnly.fromFloat32Array()](https://developer.mozilla.org/en-US/docs/Web/API/DOMMatrixReadOnly/fromFloat32Array_static) or [DOMMatrixReadOnly.fromFloat64Array()](https://developer.mozilla.org/en-US/docs/Web/API/DOMMatrixReadOnly/fromFloat64Array_static) instead.

### Return value

A new [DOMMatrixReadOnly](Web-API-DOMMatrixReadOnly--bdf6670e1a.md) object.

### Exceptions

- [TypeError](../web-javascript/Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md)
  - : Thrown if the argument is not a string or an array with a length other than 6 or 16.
- [SyntaxError](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/SyntaxError)
  - : Thrown if the string argument is not in a valid CSS [matrix()](../web-css/Web-CSS-Reference-Values-transform-function-matrix--409eee6451.md) or [matrix3d()](../web-css/Web-CSS-Reference-Values-transform-function-matrix3d--0b1c0f21dc.md) format.

## Examples

### Creating a DOMMatrixReadOnly from a string

```js
const matrixFromString = new DOMMatrixReadOnly("matrix(1, 0, 0, 1, 10, 20)");
console.log(matrixFromString.toJSON());
// Output: {a: 1, b: 0, c: 0, d: 1, e: 10, f: 20}
```

### Creating a DOMMatrixReadOnly from an array

```js
const matrixFromArray = new DOMMatrixReadOnly([1, 0, 0, 1, 10, 20]);
console.log(matrixFromArray.toJSON());
// Output: {a: 1, b: 0, c: 0, d: 1, e: 10, f: 20}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/DOMMatrixReadOnly/DOMMatrixReadOnly)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/DOMMatrixReadOnly/DOMMatrixReadOnly)

## See also

- [DOMMatrixReadOnly.fromFloat32Array()](https://developer.mozilla.org/en-US/docs/Web/API/DOMMatrixReadOnly/fromFloat32Array_static)
- [DOMMatrixReadOnly.fromFloat64Array()](https://developer.mozilla.org/en-US/docs/Web/API/DOMMatrixReadOnly/fromFloat64Array_static)
- [DOMMatrixReadOnly.fromMatrix()](Web-API-DOMMatrixReadOnly-fromMatrix_static--3cd64f573f.md)
