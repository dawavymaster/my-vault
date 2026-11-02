---
title: MDN — DOMMatrixReadOnly
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/DOMMatrixReadOnly
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: d3f5771ce857ec03406727a1b151581557f4700caabe3b9d7ae7b77a6dfbfbf9
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 816
---

# MDN — DOMMatrixReadOnly

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DOMMatrix](Web-API-DOMMatrix--9a7c72b90f.md) · [DOMMatrixReadOnly: DOMMatrixReadOnly() constructor](Web-API-DOMMatrixReadOnly-DOMMatrixReadOnly--77bd2870de.md) · [DOMMatrixReadOnly: flipY() method](Web-API-DOMMatrixReadOnly-flipY--d70cf1d3bd.md) · [DOMMatrixReadOnly: fromMatrix() static method](Web-API-DOMMatrixReadOnly-fromMatrix_static--3cd64f573f.md) · [DOMMatrixReadOnly: rotate() method](Web-API-DOMMatrixReadOnly-rotate--49ce520e79.md) · [DOMMatrixReadOnly: rotateAxisAngle() method](Web-API-DOMMatrixReadOnly-rotateAxisAngle--f0ae7506a4.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/DOMMatrixReadOnly) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/dommatrixreadonly/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/dommatrixreadonly/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.DOMMatrixReadOnly`

## Reference text

*[worker availability: see upstream page]*

The **`DOMMatrixReadOnly`** interface represents a read-only 4×4 matrix, suitable for 2D and 3D operations. The [DOMMatrix](Web-API-DOMMatrix--9a7c72b90f.md) interface — which is based upon `DOMMatrixReadOnly`—adds [mutability](https://en.wikipedia.org/wiki/Immutable_object), allowing you to alter the matrix after creating it.

This interface should be available inside [web workers](Web-API-Web_Workers_API--375311b38e.md), though some implementations doesn't allow it yet.

## Constructor

- [DOMMatrixReadOnly()](Web-API-DOMMatrixReadOnly-DOMMatrixReadOnly--77bd2870de.md)
  - : Creates a new `DOMMatrixReadOnly` object.

## Instance properties

_This interface doesn't inherit any properties._

- [DOMMatrixReadOnly.is2D](https://developer.mozilla.org/en-US/docs/Web/API/DOMMatrixReadOnly/is2D) *[read-only]*
  - : A Boolean flag whose value is `true` if the matrix was initialized as a 2D matrix. If `false`, the matrix is 3D.
- [DOMMatrixReadOnly.isIdentity](https://developer.mozilla.org/en-US/docs/Web/API/DOMMatrixReadOnly/isIdentity) *[read-only]*
  - : A Boolean whose value is `true` if the matrix is an [identity matrix](https://en.wikipedia.org/wiki/Identity_matrix).
- `m11`, `m12`, `m13`, `m14`, `m21`, `m22`, `m23`, `m24`, `m31`, `m32`, `m33`, `m34`, `m41`, `m42`, `m43`, `m44` *[read-only]*
  - : Double-precision floating-point values representing each component of a 4×4 matrix, where `m11` through `m14` are the first column, `m21` through `m24` are the second column, and so forth.
- `a`, `b`, `c`, `d`, `e`, `f` *[read-only]*
  - : Double-precision floating-point values representing the components of a 4×4 matrix which are required in order to perform 2D rotations and translations. These are aliases for specific components of a 4×4 matrix, as shown below.

    | 2D  | 3D equivalent |
    | --- | ------------- |
    | `a` | `m11`         |
    | `b` | `m12`         |
    | `c` | `m21`         |
    | `d` | `m22`         |
    | `e` | `m41`         |
    | `f` | `m42`         |

## Instance methods

_This interface doesn't inherit any methods. None of the following methods alter the original matrix._

- [DOMMatrixReadOnly.flipX()](https://developer.mozilla.org/en-US/docs/Web/API/DOMMatrixReadOnly/flipX)
  - : Returns a new [DOMMatrix](Web-API-DOMMatrix--9a7c72b90f.md) created by flipping the source matrix around its X-axis. This is equivalent to multiplying the matrix by `DOMMatrix(-1, 0, 0, 1, 0, 0)`. The original matrix is not modified.
- [DOMMatrixReadOnly.flipY()](Web-API-DOMMatrixReadOnly-flipY--d70cf1d3bd.md)
  - : Returns a new [DOMMatrix](Web-API-DOMMatrix--9a7c72b90f.md) created by flipping the source matrix around its Y-axis. This is equivalent to multiplying the matrix by `DOMMatrix(1, 0, 0, -1, 0, 0)`. The original matrix is not modified.
- [DOMMatrixReadOnly.inverse()](https://developer.mozilla.org/en-US/docs/Web/API/DOMMatrixReadOnly/inverse)
  - : Returns a new [DOMMatrix](Web-API-DOMMatrix--9a7c72b90f.md) created by inverting the source matrix. The original matrix is not altered.
- [DOMMatrixReadOnly.multiply()](https://developer.mozilla.org/en-US/docs/Web/API/DOMMatrixReadOnly/multiply)
  - : Returns a new [DOMMatrix](Web-API-DOMMatrix--9a7c72b90f.md) created by computing the dot product of the source matrix and the specified matrix. The original matrix is not modified.
- [DOMMatrixReadOnly.rotateAxisAngle()](Web-API-DOMMatrixReadOnly-rotateAxisAngle--f0ae7506a4.md)
  - : Returns a new [DOMMatrix](Web-API-DOMMatrix--9a7c72b90f.md) created by rotating the source matrix by the given angle around the specified vector. The original matrix is not modified.
- [DOMMatrixReadOnly.rotate()](Web-API-DOMMatrixReadOnly-rotate--49ce520e79.md)
  - : Returns a new [DOMMatrix](Web-API-DOMMatrix--9a7c72b90f.md) created by rotating the source matrix around each of its axes by the specified number of degrees. The original matrix is not altered.
- [DOMMatrixReadOnly.rotateFromVector()](Web-API-DOMMatrixReadOnly-rotateFromVector--7d73e24149.md)
  - : Returns a new [DOMMatrix](Web-API-DOMMatrix--9a7c72b90f.md) created by rotating the source matrix by the angle between the specified vector and `(1, 0)`. The original matrix is not modified.
- [DOMMatrixReadOnly.scale()](Web-API-DOMMatrixReadOnly-scale--575546e416.md)
  - : Returns a new [DOMMatrix](Web-API-DOMMatrix--9a7c72b90f.md) created by scaling the source matrix by the amount specified for each axis, centered on the given origin. By default, the X and Z axes are scaled by `1` and the Y axis has no default scaling value. The default origin is `(0, 0, 0)`. The original matrix is not modified.
- [DOMMatrixReadOnly.scale3d()](Web-API-DOMMatrixReadOnly-scale3d--c5976dc20f.md)
  - : Returns a new [DOMMatrix](Web-API-DOMMatrix--9a7c72b90f.md) created by scaling the source 3D matrix by the given factor along all its axes, centered on the specified origin point. The default origin is `(0, 0, 0)`. The original matrix is not modified.
- [DOMMatrixReadOnly.scaleNonUniform()](https://developer.mozilla.org/en-US/docs/Web/API/DOMMatrixReadOnly/scaleNonUniform) *[deprecated]*
  - : Returns a new [DOMMatrix](Web-API-DOMMatrix--9a7c72b90f.md) created by applying the specified scaling on the X, Y, and Z axes, centered at the given origin. By default, the Y and Z axes' scaling factors are both `1`, but the scaling factor for X must be specified. The default origin is `(0, 0, 0)`. The original matrix is not changed.
- [DOMMatrixReadOnly.skewX()](https://developer.mozilla.org/en-US/docs/Web/API/DOMMatrixReadOnly/skewX)
  - : Returns a new [DOMMatrix](Web-API-DOMMatrix--9a7c72b90f.md) created by applying the specified skew transformation to the source matrix along its X-axis. The original matrix is not modified.
- [DOMMatrixReadOnly.skewY()](https://developer.mozilla.org/en-US/docs/Web/API/DOMMatrixReadOnly/skewY)
  - : Returns a new [DOMMatrix](Web-API-DOMMatrix--9a7c72b90f.md) created by applying the specified skew transformation to the source matrix along its Y-axis. The original matrix is not modified.
- [DOMMatrixReadOnly.toFloat32Array()](https://developer.mozilla.org/en-US/docs/Web/API/DOMMatrixReadOnly/toFloat32Array)
  - : Returns a new [Float32Array](../web-javascript/Web-JavaScript-Reference-Global_Objects-Float32Array--86f60272ac.md) of single-precision floating-point numbers, containing all 16 elements which comprise the matrix.
- [DOMMatrixReadOnly.toFloat64Array()](https://developer.mozilla.org/en-US/docs/Web/API/DOMMatrixReadOnly/toFloat64Array)
  - : Returns a new [Float64Array](../web-javascript/Web-JavaScript-Reference-Global_Objects-Float64Array--bbeea2552d.md) of double-precision floating-point numbers, containing all 16 elements which comprise the matrix.
- [DOMMatrixReadOnly.toJSON()](https://developer.mozilla.org/en-US/docs/Web/API/DOMMatrixReadOnly/toJSON)
  - : Returns a JSON-serializable plain object representing the `DOMMatrixReadOnly` object. Automatically called by [JSON.stringify()](../web-javascript/Web-JavaScript-Reference-Global_Objects-JSON-stringify--ccf30de23e.md).
- [DOMMatrixReadOnly.toString()](Web-API-DOMMatrixReadOnly-toString--c2dc7048e0.md)
  - : Creates and returns a string representation of the matrix in CSS matrix syntax, using the appropriate CSS matrix notation.
- [DOMMatrixReadOnly.transformPoint()](Web-API-DOMMatrixReadOnly-transformPoint--93f369d759.md)
  - : Transforms the specified point using the matrix, returning a new [DOMPoint](Web-API-DOMPoint--d32220380e.md) object containing the transformed point. Neither the matrix nor the original point are altered.
- [DOMMatrixReadOnly.translate()](Web-API-DOMMatrixReadOnly-translate--a1ae6df745.md)
  - : Returns a new [DOMMatrix](Web-API-DOMMatrix--9a7c72b90f.md) containing a matrix calculated by translating the source matrix using the specified vector. By default, the vector is `(0, 0, 0)`. The original matrix is not changed.

## Static methods

- [fromFloat32Array()](https://developer.mozilla.org/en-US/docs/Web/API/DOMMatrixReadOnly/fromFloat32Array_static)
  - : Creates a new `DOMMatrixReadOnly` object given a [Float32Array](../web-javascript/Web-JavaScript-Reference-Global_Objects-Float32Array--86f60272ac.md) of 6 or 16 single-precision (32-bit) floating-point values.
- [fromFloat64Array()](https://developer.mozilla.org/en-US/docs/Web/API/DOMMatrixReadOnly/fromFloat64Array_static)
  - : Creates a new `DOMMatrixReadOnly` object given a [Float64Array](../web-javascript/Web-JavaScript-Reference-Global_Objects-Float64Array--bbeea2552d.md) of 6 or 16 double-precision (64-bit) floating-point values.
- [fromMatrix()](Web-API-DOMMatrixReadOnly-fromMatrix_static--3cd64f573f.md)
  - : Creates a new `DOMMatrixReadOnly` object given an existing matrix or an object which provides the values for its properties.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/DOMMatrixReadOnly)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/DOMMatrixReadOnly)

## See also

- The mutable matrix type, [DOMMatrix](Web-API-DOMMatrix--9a7c72b90f.md), which is based on this one.
- The CSS [matrix()](../web-css/Web-CSS-Reference-Values-transform-function-matrix--409eee6451.md) and [matrix3d()](../web-css/Web-CSS-Reference-Values-transform-function-matrix3d--0b1c0f21dc.md) functional notation that can be generated from this interface to be used in a CSS [transform](../web-css/Web-CSS-Reference-Properties-transform--5b65cb0acf.md).
