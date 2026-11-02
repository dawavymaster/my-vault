---
title: MDN — DOMMatrix
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/DOMMatrix
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: d42d1b80143550b78740978f654c3ff4e0d8f84675d7ea47efff6bbd8f3adcfe
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 837
---

# MDN — DOMMatrix

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DOMMatrix: DOMMatrix() constructor](Web-API-DOMMatrix-DOMMatrix--9d5b2da884.md) · [DOMMatrix: fromMatrix() static method](Web-API-DOMMatrix-fromMatrix_static--7f0ec2c161.md) · [DOMMatrix: rotateAxisAngleSelf() method](Web-API-DOMMatrix-rotateAxisAngleSelf--a0f2b9050a.md) · [DOMMatrix: rotateFromVectorSelf() method](Web-API-DOMMatrix-rotateFromVectorSelf--229e866553.md) · [DOMMatrix: rotateSelf() method](Web-API-DOMMatrix-rotateSelf--4872ee5167.md) · [DOMMatrix: scale3dSelf() method](Web-API-DOMMatrix-scale3dSelf--08739515ab.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/DOMMatrix) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/dommatrix/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/dommatrix/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.DOMMatrix`

## Reference text

*[worker availability: see upstream page]*

The **`DOMMatrix`** interface represents 4×4 matrices, suitable for 2D and 3D operations including rotation and translation. It is a mutable version of the [DOMMatrixReadOnly](Web-API-DOMMatrixReadOnly--bdf6670e1a.md) interface.
The interface is available inside [web workers](Web-API-Web_Workers_API--375311b38e.md).

**`WebKitCSSMatrix`** and **`SVGMatrix`** are aliases to **`DOMMatrix`**.

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/DOMMatrix)

## Constructor

- [DOMMatrix()](Web-API-DOMMatrix-DOMMatrix--9d5b2da884.md)
  - : Creates and returns a new `DOMMatrix` object.

## Instance properties

_This interface inherits properties from [DOMMatrixReadOnly](Web-API-DOMMatrixReadOnly--bdf6670e1a.md), though some of these properties are altered to be mutable._

- `m11`, `m12`, `m13`, `m14`, `m21`, `m22`, `m23`, `m24`, `m31`, `m32`, `m33`, `m34`, `m41`, `m42`, `m43`, `m44`
  - : Double-precision floating-point values representing each component of a 4×4 matrix, where `m11` through `m14` are the first column, `m21` through `m24` are the second column, and so forth.
- `a`, `b`, `c`, `d`, `e`, `f`
  - : Double-precision floating-point values representing the components of a 4×4 matrix which are required in order to perform 2D rotations and translations. These are aliases for specific components of a 4×4 matrix, as shown below.

    | `2D` | `3D equivalent` |
    | ---- | --------------- |
    | `a`  | `m11`           |
    | `b`  | `m12`           |
    | `c`  | `m21`           |
    | `d`  | `m22`           |
    | `e`  | `m41`           |
    | `f`  | `m42`           |

## Instance methods

_This interface includes the following methods, as well as the methods it inherits from [DOMMatrixReadOnly](Web-API-DOMMatrixReadOnly--bdf6670e1a.md)._

- [DOMMatrix.invertSelf()](https://developer.mozilla.org/en-US/docs/Web/API/DOMMatrix/invertSelf)
  - : Modifies the matrix by inverting it. If the matrix can't be inverted, its components are all set to `NaN`, and [`is2D`](https://developer.mozilla.org/en-US/docs/Web/API/DOMMatrixReadOnly/is2D) returns `false`.
- [DOMMatrix.multiplySelf()](https://developer.mozilla.org/en-US/docs/Web/API/DOMMatrix/multiplySelf)
  - : Modifies the matrix by post-multiplying it with the specified `DOMMatrix`. This is equivalent to the dot product `A⋅B`, where matrix `A` is the source matrix and `B` is the matrix given as an input to the method. Returns itself.
- [DOMMatrix.preMultiplySelf()](https://developer.mozilla.org/en-US/docs/Web/API/DOMMatrix/preMultiplySelf)
  - : Modifies the matrix by pre-multiplying it with the specified `DOMMatrix`. Returns itself.
- [DOMMatrix.translateSelf()](https://developer.mozilla.org/en-US/docs/Web/API/DOMMatrix/translateSelf)
  - : Modifies the matrix by applying the specified vector. The default vector is `[0, 0, 0]`. Returns itself.
- [DOMMatrix.scaleSelf()](Web-API-DOMMatrix-scaleSelf--20f9d297d8.md)
  - : Modifies the matrix by applying the specified scaling factors, with the center located at the specified origin. Also returns itself. By default, the scaling factor is `1` for all three axes, and the origin is `(0, 0, 0)`. Returns itself.
- [DOMMatrix.scale3dSelf()](Web-API-DOMMatrix-scale3dSelf--08739515ab.md)
  - : Modifies the matrix by applying the specified scaling factor to all three axes, centered on the given origin. Returns itself.
- [DOMMatrix.rotateSelf()](Web-API-DOMMatrix-rotateSelf--4872ee5167.md)
  - : Modifies the matrix by rotating itself around each axis by the specified number of degrees. Returns itself.
- [DOMMatrix.rotateAxisAngleSelf()](Web-API-DOMMatrix-rotateAxisAngleSelf--a0f2b9050a.md)
  - : Modifies the matrix by rotating it by the specified angle around the given vector. Returns itself.
- [DOMMatrix.rotateFromVectorSelf()](Web-API-DOMMatrix-rotateFromVectorSelf--229e866553.md)
  - : Modifies the matrix by rotating it by the angle between the specified vector and `(1, 0)`. Returns itself.
- [DOMMatrix.setMatrixValue()](https://developer.mozilla.org/en-US/docs/Web/API/DOMMatrix/setMatrixValue)
  - : Replaces the contents of the matrix with the matrix described by the specified transform or transforms. Returns itself.
- [DOMMatrix.skewXSelf()](https://developer.mozilla.org/en-US/docs/Web/API/DOMMatrix/skewXSelf)
  - : Modifies the matrix by applying the specified skew transformation along the X-axis. Returns itself.
- [DOMMatrix.skewYSelf()](https://developer.mozilla.org/en-US/docs/Web/API/DOMMatrix/skewYSelf)
  - : Modifies the matrix by applying the specified skew transformation along the Y-axis. Returns itself.

## Static methods

- [fromFloat32Array()](https://developer.mozilla.org/en-US/docs/Web/API/DOMMatrix/fromFloat32Array_static)
  - : Creates a new `DOMMatrix` object given a [Float32Array](../web-javascript/Web-JavaScript-Reference-Global_Objects-Float32Array--86f60272ac.md) of 6 or 16 single-precision (32-bit) floating-point values.
- [fromFloat64Array()](https://developer.mozilla.org/en-US/docs/Web/API/DOMMatrix/fromFloat64Array_static)
  - : Creates a new `DOMMatrix` object given a [Float64Array](../web-javascript/Web-JavaScript-Reference-Global_Objects-Float64Array--bbeea2552d.md) of 6 or 16 double-precision (64-bit) floating-point values.
- [fromMatrix()](Web-API-DOMMatrix-fromMatrix_static--7f0ec2c161.md)
  - : Creates a new `DOMMatrix` object given an existing matrix or an object which provides the values for its properties.

## Usage notes

The matrix defined by the `DOMMatrix` interface is comprised of four rows of four columns each. While it's beyond the scope of this article to explain the mathematics involved, this 4×4 size is enough to describe any transformation you might apply to either 2D or 3D geometries.

Here are the positions of the 16 elements (m_11 through m_44) which comprise the 4×4 abstract matrix:

<!-- prettier-ignore-start -->
<math display="block">
  <semantics><mrow><mo>[</mo><mtable rowspacing="0.5ex"><mtr><mtd><msub><mi>m</mi><mn>11</mn></msub></mtd><mtd><msub><mi>m</mi><mn>21</mn></msub></mtd><mtd><msub><mi>m</mi><mn>31</mn></msub></mtd><mtd><msub><mi>m</mi><mn>41</mn></msub></mtd></mtr><mtr><mtd><msub><mi>m</mi><mn>12</mn></msub></mtd><mtd><msub><mi>m</mi><mn>22</mn></msub></mtd><mtd><msub><mi>m</mi><mn>32</mn></msub></mtd><mtd><msub><mi>m</mi><mn>42</mn></msub></mtd></mtr><mtr><mtd><msub><mi>m</mi><mn>13</mn></msub></mtd><mtd><msub><mi>m</mi><mn>23</mn></msub></mtd><mtd><msub><mi>m</mi><mn>33</mn></msub></mtd><mtd><msub><mi>m</mi><mn>43</mn></msub></mtd></mtr><mtr><mtd><msub><mi>m</mi><mn>14</mn></msub></mtd><mtd><msub><mi>m</mi><mn>24</mn></msub></mtd><mtd><msub><mi>m</mi><mn>34</mn></msub></mtd><mtd><msub><mi>m</mi><mn>44</mn></msub></mtd></mtr></mtable><mo>]</mo></mrow><annotation encoding="TeX">\left [ \begin{matrix} m_{11} & m_{21} & m_{31} & m_{41} \\ m_{12} & m_{22} & m_{32} & m_{42} \\ m_{13} & m_{23} & m_{33} & m_{43} \\ m_{14} & m_{24} & m_{34} & m_{44} \end{matrix} \right ]</annotation></semantics>
</math>
<!-- prettier-ignore-end -->

The `DOMMatrix` interface is designed with the intent that it will be used for all matrices within markup.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/DOMMatrix)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/DOMMatrix)

## See also

- [DOMMatrixReadOnly.is2D](https://developer.mozilla.org/en-US/docs/Web/API/DOMMatrixReadOnly/is2D)
- [DOMMatrixReadOnly.isIdentity](https://developer.mozilla.org/en-US/docs/Web/API/DOMMatrixReadOnly/isIdentity)
