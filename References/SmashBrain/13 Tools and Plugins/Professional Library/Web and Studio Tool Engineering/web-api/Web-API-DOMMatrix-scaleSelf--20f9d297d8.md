---
title: 'MDN — DOMMatrix: scaleSelf() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/DOMMatrix/scaleSelf
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 9b841b31ab853c204da9101c90cf30ec3e03d3bb7098dba974f7beea22261edc
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 316
---

# MDN — DOMMatrix: scaleSelf() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CanvasRenderingContext2D](Web-API-CanvasRenderingContext2D--5eedd329b2.md) · [CanvasRenderingContext2D: transform() method](Web-API-CanvasRenderingContext2D-transform--c7107b285a.md) · [DOMMatrix](Web-API-DOMMatrix--9a7c72b90f.md) · [DOMMatrix: scale3dSelf() method](Web-API-DOMMatrix-scale3dSelf--08739515ab.md) · [DOMMatrixReadOnly: scale() method](Web-API-DOMMatrixReadOnly-scale--575546e416.md) · [CSS transforms](../web-css/Web-CSS-Guides-Transforms--03ddaefe3c.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/DOMMatrix/scaleSelf) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/dommatrix/scaleself/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/dommatrix/scaleself/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.DOMMatrix.scaleSelf`

## Reference text

*[worker availability: see upstream page]*

The **`scaleSelf()`** method of the [DOMMatrix](Web-API-DOMMatrix--9a7c72b90f.md) interface is a mutable transformation method that modifies a matrix by applying a specified scaling factor, centered on the given origin, with a default origin of `(0, 0)`, returning the scaled matrix.

To scale a matrix without mutating it, see [DOMMatrixReadOnly.scale()](Web-API-DOMMatrixReadOnly-scale--575546e416.md), which creates a new scaled matrix while leaving the original unchanged.

## Syntax

```js-nolint
scaleSelf()
scaleSelf(scaleX)
scaleSelf(scaleX, scaleY)
scaleSelf(scaleX, scaleY, scaleZ)
scaleSelf(scaleX, scaleY, scaleZ, originX)
scaleSelf(scaleX, scaleY, scaleZ, originX, originY)
scaleSelf(scaleX, scaleY, scaleZ, originX, originY, originZ)
```

### Parameters

- `scaleX` *[optional]*
  - : A multiplier for the scale value on the x-axis. If not supplied, this defaults to `1`.
- `scaleY` *[optional]*
  - : A multiplier for the scale value on the y-axis. If not supplied, this defaults to the value of `scaleX`.
- `scaleZ` *[optional]*
  - : A multiplier for the scale value on the z-axis. If this value is anything other than 1, the resulting matrix will be 3D.
- `originX` *[optional]*
  - : An x-coordinate for the origin of the transformation. If no origin is supplied, this defaults to 0.
- `originY` *[optional]*
  - : A y-coordinate for the origin of the transformation. If no origin is supplied, this defaults to 0.
- `originZ` *[optional]*
  - : A z-coordinate for the origin of the transformation. If no origin is supplied, this defaults to 0. If this value is anything other than 0, the resulting matrix will be 3D.

### Return value

Returns itself; a [DOMMatrix](Web-API-DOMMatrix--9a7c72b90f.md).

If a scale is applied about the z-axis, the matrix will be a 4✕4 3D matrix.

## Examples

This SVG contains two semi-opaque squares, one red and one blue, each positioned at the document origin:

```html
<svg viewBox="0 0 50 50" height="200">
  <rect width="25" height="25" fill="#ff000099" />
  <rect id="transformed" width="25" height="25" fill="#0000ff99" />
</svg>
```

This JavaScript first creates a matrix, then scales the matrix to one that halves the width and doubles the height, using the `scaleSelf()` method.

The matrix is then applied to the blue square as a
`transform`, changing its dimensions and position. The red square is left
unchanged.

```js
const matrix = new DOMMatrix();
matrix.scaleSelf(0.5, 2);

document
  .querySelector("#transformed")
  .setAttribute("transform", matrix.toString());
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/DOMMatrix/scaleSelf)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/DOMMatrix/scaleSelf)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/DOMMatrix/scaleSelf)

## See also

- [DOMMatrixReadOnly.scale()](Web-API-DOMMatrixReadOnly-scale--575546e416.md)
- [DOMMatrix.scale3dSelf()](Web-API-DOMMatrix-scale3dSelf--08739515ab.md)
- CSS [transform](../web-css/Web-CSS-Reference-Properties-transform--5b65cb0acf.md) property and the [scaleSelf()](../web-css/Web-CSS-Reference-Values-transform-function-scale--4bcdc86f93.md) and [matrix()](../web-css/Web-CSS-Reference-Values-transform-function-matrix--409eee6451.md) functions
- [CSS transforms](../web-css/Web-CSS-Guides-Transforms--03ddaefe3c.md) module
- SVG [`transform`](../web-svg/Web-SVG-Reference-Attribute-transform--b3403bd6de.md) attribute
- [CanvasRenderingContext2D](Web-API-CanvasRenderingContext2D--5eedd329b2.md) interface [transform()](Web-API-CanvasRenderingContext2D-transform--c7107b285a.md) method
