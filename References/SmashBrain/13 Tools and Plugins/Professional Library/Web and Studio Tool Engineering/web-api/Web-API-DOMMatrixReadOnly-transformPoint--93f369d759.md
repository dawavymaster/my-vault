---
title: 'MDN — DOMMatrixReadOnly: transformPoint() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/DOMMatrixReadOnly/transformPoint
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 045763b2fb33437c4318cbaf2c92d9a516969aae6fed93f7c0e863598f55f0f2
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 172
---

# MDN — DOMMatrixReadOnly: transformPoint() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DOMMatrixReadOnly](Web-API-DOMMatrixReadOnly--bdf6670e1a.md) · [DOMPoint](Web-API-DOMPoint--d32220380e.md) · [DOMPointReadOnly](Web-API-DOMPointReadOnly--180b993b4a.md) · [`matrix()` CSS function](../web-css/Web-CSS-Reference-Values-transform-function-matrix--409eee6451.md) · [`matrix3d()` CSS function](../web-css/Web-CSS-Reference-Values-transform-function-matrix3d--0b1c0f21dc.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/DOMMatrixReadOnly/transformPoint) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/dommatrixreadonly/transformpoint/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/dommatrixreadonly/transformpoint/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.DOMMatrixReadOnly.transformPoint`

## Reference text

*[worker availability: see upstream page]*

The **`transformPoint`** method of the
[DOMMatrixReadOnly](Web-API-DOMMatrixReadOnly--bdf6670e1a.md) interface creates a new [DOMPoint](Web-API-DOMPoint--d32220380e.md) object, transforming a specified point by the matrix. Neither the matrix nor the original point are altered.

You can also create a new `DOMPoint` by applying a matrix to a point with the [DOMPointReadOnly.matrixTransform()](https://developer.mozilla.org/en-US/docs/Web/API/DOMPointReadOnly/matrixTransform) method.

## Syntax

```js-nolint
transformPoint()
transformPoint(point)
```

### Parameters

- `point`
  - : A [DOMPoint](Web-API-DOMPoint--d32220380e.md) or [DOMPointReadOnly](Web-API-DOMPointReadOnly--180b993b4a.md) instance, or an object containing up to four of the following properties:
    - `x`
      - : The `x`-coordinate of the point in space as a number. The default value is `0`.
    - `y`
      - : The `y`-coordinate of the point in space as a number. The default value is `0`.
    - `z`
      - : The `z`-coordinate, or depth coordinate, of the point in space as a number. The default value is `0`.; positive values are closer to the user and negative values retreat back into the screen.
    - `w`
      - : The `w` perspective value of the point, as a number. The default is `1`.

### Return value

A [DOMPoint](Web-API-DOMPoint--d32220380e.md).

## Examples

### 2D transform

```js
const matrix = new DOMMatrixReadOnly();
const point = new DOMPointReadOnly(10, 20); // DOMPointReadOnly {x: 10, y: 20, z: 0, w: 1}
let newPoint = matrix.transformPoint(point); // DOMPoint {x: 10, y: 20, z: 0, w: 1}
```

### 3D transform

In this example, we apply a 3D point to a 3D matrix:

```js
// Matrix with translate(22, 37, 10) applied
const matrix3D = new DOMMatrixReadOnly([
  1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1, 0, 22, 37, 10, 1,
]);
const point3D = new DOMPointReadOnly(5, 10, 3); // DOMPointReadOnly {x: 5, y: 10, z: 3, w: 1}
const transformedPoint3D = point3D.matrixTransform(matrix3D); // DOMPoint {x: 27, y: 47, z: 13, w: 1}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/DOMMatrixReadOnly/transformPoint)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/DOMMatrixReadOnly/transformPoint)

## See also

- [DOMPointReadOnly.matrixTransform()](https://developer.mozilla.org/en-US/docs/Web/API/DOMPointReadOnly/matrixTransform)
- CSS [matrix()](../web-css/Web-CSS-Reference-Values-transform-function-matrix--409eee6451.md) and [matrix3d()](../web-css/Web-CSS-Reference-Values-transform-function-matrix3d--0b1c0f21dc.md) functions
