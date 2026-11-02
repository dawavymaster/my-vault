---
title: 'MDN — DOMMatrixReadOnly: fromMatrix() static method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/DOMMatrixReadOnly/fromMatrix_static
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 0f61eba0e1ea375340f199e54c42d52e434aa802d72d0477729757b1531c80d4
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 310
---

# MDN — DOMMatrixReadOnly: fromMatrix() static method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DOMMatrix](Web-API-DOMMatrix--9a7c72b90f.md) · [DOMMatrixReadOnly](Web-API-DOMMatrixReadOnly--bdf6670e1a.md) · [DOMMatrixReadOnly: DOMMatrixReadOnly() constructor](Web-API-DOMMatrixReadOnly-DOMMatrixReadOnly--77bd2870de.md) · [TypeError](../web-javascript/Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/DOMMatrixReadOnly/fromMatrix_static) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/dommatrixreadonly/frommatrix_static/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/dommatrixreadonly/frommatrix_static/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-static-method`
- browser-compat: `api.DOMMatrixReadOnly.fromMatrix_static`

## Reference text

*[worker availability: see upstream page]*

The **`fromMatrix()`** static method of the [DOMMatrixReadOnly](Web-API-DOMMatrixReadOnly--bdf6670e1a.md) interface creates a new [DOMMatrixReadOnly](Web-API-DOMMatrixReadOnly--bdf6670e1a.md) object given an existing matrix or an object which provides the values for its properties.

## Syntax

```js-nolint
DOMMatrixReadOnly.fromMatrix()
DOMMatrixReadOnly.fromMatrix(other)
```

### Parameters

- `other` *[optional]*
  - : A [DOMMatrix](Web-API-DOMMatrix--9a7c72b90f.md), [DOMMatrixReadOnly](Web-API-DOMMatrixReadOnly--bdf6670e1a.md), or an object with the same properties. All properties default to `0`. The properties are:
    - `is2D`
      - : A boolean. `true` if the matrix should be created as a 2D matrix. Defaults to `false` if at least one of `m13`, `m14`, `m23`, `m24`, `m31`, `m32`, `m34`, or `m43` is non-zero, or at least one of `m33` or `m44` is not 1; otherwise, defaults to `true`.
    - `m11`, `m12`, `m13`, `m14`, `m21`, `m22`, `m23`, `m24`, `m31`, `m32`, `m33`, `m34`, `m41`, `m42`, `m43`, `m44`
      - : Numbers representing each component of a 4×4 matrix, where `m11` through `m14` are the first column, `m21` through `m24` are the second column, and so forth. `m11`, `m22`, `m33`, and `m44` default to `1`, and all other components default to `0`.

        If `is2D` is explicitly set to `true`, `m13`, `m14`, `m23`, `m24`, `m31`, `m32`, `m34`, or `m43` must either be omitted or set to `0`, and `m33` and `m44` must either be omitted or set to `1`.

    - `a`, `b`, `c`, `d`, `e`, `f`
      - : Aliases for `m11`, `m12`, `m21`, `m22`, `m41`, and `m42`, respectively, for convenience when initializing 2D matrices. If these aliases are provided with the `m` counterparts, their values must be equal.

### Return value

A [DOMMatrixReadOnly](Web-API-DOMMatrixReadOnly--bdf6670e1a.md) object.

### Exceptions

- [TypeError](../web-javascript/Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md)
  - : Thrown if the provided object's properties are inconsistent (for example, if both `a` and `m11` are provided but have different values).

## Examples

### Creating a matrix from an object

This example creates a `DOMMatrixReadOnly` by providing matrix values in an object.

```js
const matrix = DOMMatrixReadOnly.fromMatrix({
  a: 1,
  b: 0,
  c: 0,
  d: 1,
  e: 50,
  f: 50,
  is2D: true,
});

console.log(matrix.toString());
// Output: matrix(1, 0, 0, 1, 50, 50)

console.log(matrix.is2D);
// Output: true
```

### Creating a matrix from an existing matrix

This example creates a new `DOMMatrixReadOnly` from an existing `DOMMatrixReadOnly`.

```js
const matrix1 = new DOMMatrixReadOnly([1, 0, 0, 1, 100, 100]);
const matrix2 = DOMMatrixReadOnly.fromMatrix(matrix1);

console.log(matrix2.toString());
// Output: matrix(1, 0, 0, 1, 100, 100)
```

### Creating a default identity matrix

This example shows how calling `fromMatrix()` with no arguments creates an identity matrix.

```js
const identityMatrix = DOMMatrixReadOnly.fromMatrix();

console.log(identityMatrix.toString());
// Output: matrix(1, 0, 0, 1, 0, 0)

console.log(identityMatrix.isIdentity);
// Output: true
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/DOMMatrixReadOnly/fromMatrix_static)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/DOMMatrixReadOnly/fromMatrix_static)

## See also

- [DOMMatrixReadOnly()](Web-API-DOMMatrixReadOnly-DOMMatrixReadOnly--77bd2870de.md) constructor
- [DOMMatrixReadOnly.fromFloat32Array()](https://developer.mozilla.org/en-US/docs/Web/API/DOMMatrixReadOnly/fromFloat32Array_static)
- [DOMMatrixReadOnly.fromFloat64Array()](https://developer.mozilla.org/en-US/docs/Web/API/DOMMatrixReadOnly/fromFloat64Array_static)
