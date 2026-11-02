---
title: 'MDN — DOMMatrixReadOnly: toString() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/DOMMatrixReadOnly/toString
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: b801e165fba9400dd7cc3cb8ce3934b5e7e76d97ed48b1df4c40644bb4b83eb6
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 172
---

# MDN — DOMMatrixReadOnly: toString() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DOMMatrix](Web-API-DOMMatrix--9a7c72b90f.md) · [DOMMatrixReadOnly](Web-API-DOMMatrixReadOnly--bdf6670e1a.md) · [`<transform-function>` CSS type](../web-css/Web-CSS-Reference-Values-transform-function--b633cc70ef.md) · [`matrix()` CSS function](../web-css/Web-CSS-Reference-Values-transform-function-matrix--409eee6451.md) · [`matrix3d()` CSS function](../web-css/Web-CSS-Reference-Values-transform-function-matrix3d--0b1c0f21dc.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/DOMMatrixReadOnly/toString) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/dommatrixreadonly/tostring/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/dommatrixreadonly/tostring/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.DOMMatrixReadOnly.toString`

## Reference text

The **`toString()`** [stringifier](https://developer.mozilla.org/en-US/docs/Glossary/stringifier) of the [DOMMatrixReadOnly](Web-API-DOMMatrixReadOnly--bdf6670e1a.md) interface returns the value of the matrix as a string in the form of a `matrix()` or `matrix3d()` CSS [transform function](../web-css/Web-CSS-Reference-Values-transform-function--b633cc70ef.md); comma-separated lists of 6 or 16 coordinate values, prepended by `"matrix(` or `"matrix3d(` respectively, appended by `)"`.

For a 2D matrix, the elements [`a` through `f`](Web-API-DOMMatrix--9a7c72b90f.md) are listed, for a total of six values and the form `matrix(a, b, c, d, e, f)`. See the [matrix()](../web-css/Web-CSS-Reference-Values-transform-function-matrix--409eee6451.md) CSS function for details on this syntax.

For a 3D matrix, the returned string contains all [16 elements](Web-API-DOMMatrix--9a7c72b90f.md) and takes the form `matrix3d(m11, m12, m13, m14, m21, m22, m23, m24, m31, m32, m33, m34, m41, m42, m43, m44)`. See the CSS [matrix3d()](../web-css/Web-CSS-Reference-Values-transform-function-matrix3d--0b1c0f21dc.md) function for details on the 3D notation's syntax.

## Syntax

```js-nolint
toString()
```

### Parameters

None.

### Return value

A string; the values of the list separated by commas, within `matrix()` or `matrix3d()` function syntax.

## Examples

```js
const matrix = new DOMMatrixReadOnly();
console.log(matrix.translate(20, 30).toString()); // matrix(1, 0, 0, 1, 20, 30)
console.log(matrix.translate(30, 40, 50).toString()); // matrix3d(1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1, 0, 30, 40, 50, 1)
console.log(matrix.skewY(15).skewX(5).rotate(3).translate(20, 50).toString());
// matrix(1.003, 0.321, 0.035, 1.01, 21.816, 56.824)
console.log(
  matrix.skewY(15).skewX(5).rotate(3).translate(20, 50, 60).toString(),
);
// matrix3d(1.003, 0.321, 0, 0, 0.0350, 1.008, 0, 0, 0, 0, 1, 0, 21.816, 56.824, 60, 1)
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/DOMMatrixReadOnly/toString)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/DOMMatrixReadOnly/toString)

## See also

- [DOMMatrixReadOnly.toJSON()](https://developer.mozilla.org/en-US/docs/Web/API/DOMMatrixReadOnly/toJSON)
- [DOMMatrix.setMatrixValue()](https://developer.mozilla.org/en-US/docs/Web/API/DOMMatrix/setMatrixValue)
