---
title: 'MDN — DOMMatrixReadOnly: scale() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/DOMMatrixReadOnly/scale
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 1f4834b248a2fceff44b18904b6e39546a2afcba7c405543f4ac05a91357f9ad
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 352
---

# MDN — DOMMatrixReadOnly: scale() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DOMMatrix](Web-API-DOMMatrix--9a7c72b90f.md) · [DOMMatrixReadOnly](Web-API-DOMMatrixReadOnly--bdf6670e1a.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/DOMMatrixReadOnly/scale) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/dommatrixreadonly/scale/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/dommatrixreadonly/scale/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.DOMMatrixReadOnly.scale`

## Reference text

*[worker availability: see upstream page]*

The **`scale()`** method of the
[DOMMatrixReadOnly](Web-API-DOMMatrixReadOnly--bdf6670e1a.md) interface creates a new matrix being the result of the
original matrix with a scale transform applied.

## Syntax

```js-nolint
scale(scaleX)
scale(scaleX, scaleY)
scale(scaleX, scaleY, scaleZ)
scale(scaleX, scaleY, scaleZ, originX)
scale(scaleX, scaleY, scaleZ, originX, originY)
scale(scaleX, scaleY, scaleZ, originX, originY, originZ)
```

### Parameters

- `scaleX`
  - : A multiplier for the scale value on the x-axis.
- `scaleY` *[optional]*
  - : A multiplier for the scale value on the y-axis. If not supplied, this defaults to
    the value of `scaleX`.
- `scaleZ` *[optional]*
  - : A multiplier for the scale value on the z-axis. If this value is anything other
    than 1, the resulting matrix will be 3D.
- `originX` *[optional]*
  - : An x-coordinate for the origin of the transformation. If no origin is supplied,
    this defaults to 0.
- `originY` *[optional]*
  - : A y-coordinate for the origin of the transformation. If no origin is supplied, this
    defaults to 0.
- `originZ` *[optional]*
  - : A z-coordinate for the origin of the transformation. If no origin is supplied, this
    defaults to 0. If this value is anything other than 0, the resulting matrix will be
    3D.

### Return value

Returns a [`DOMMatrix`](Web-API-DOMMatrix--9a7c72b90f.md)
containing a new matrix being the result of the matrix x and y dimensions being scaled
by the given factor, centered on the origin given. The original matrix is not modified.

If a scale is applied about the z-axis, the resulting matrix will be a 4✕4 3D matrix.

## Examples

This SVG contains three squares, one red, one blue, and one green, each positioned at
the document origin:

```html
<svg width="250" height="250" viewBox="0 0 25 25">
  <rect width="25" height="25" fill="red" />
  <rect id="transformed" width="25" height="25" fill="blue" />
  <rect id="transformedOrigin" width="25" height="25" fill="green" />
</svg>
```

This JavaScript first creates an identity matrix, then uses the `scale()`
method to create a new matrix with a single parameter.

We test if the browser supports a six parameter `scale()` method by creating
a new matrix using three parameters and observing its `is2D` property. If
this is `false` then the third parameter has been accepted by the browser as
a `scaleZ` parameter, making this a 3D matrix.

We then create a new matrix scaled about a given origin, using either three or six
parameters depending on the browser support.

These new matrices are then applied to the blue and green squares as a
`transform`, changing their dimensions and position. The red square is left
in place.

```js
const matrix = new DOMMatrixReadOnly();
const scaledMatrix = matrix.scale(0.5);

let scaledMatrixWithOrigin = matrix.scale(0.5, 25, 25);

// if the browser has interpreted these parameters as scaleX, scaleY, scaleZ, the resulting matrix is 3D
const browserExpectsSixParamScale = !scaledMatrixWithOrigin.is2D;
if (browserExpectsSixParamScale) {
  scaledMatrixWithOrigin = matrix.scale(0.5, 0.5, 1, 25, 25, 0);
}

document
  .querySelector("#transformed")
  .setAttribute("transform", scaledMatrix.toString());
document
  .querySelector("#transformedOrigin")
  .setAttribute("transform", scaledMatrixWithOrigin.toString());
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/DOMMatrixReadOnly/scale)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/DOMMatrixReadOnly/scale)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/DOMMatrixReadOnly/scale)
