---
title: 'MDN — DOMMatrixReadOnly: flipY() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/DOMMatrixReadOnly/flipY
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: df1f221068b350018a7a7f0b8333a2a973fc8f7f66e3e928354439c3c51879c8
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 178
---

# MDN — DOMMatrixReadOnly: flipY() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DOMMatrix](Web-API-DOMMatrix--9a7c72b90f.md) · [DOMMatrixReadOnly](Web-API-DOMMatrixReadOnly--bdf6670e1a.md) · [d](../web-svg/Web-SVG-Reference-Attribute-d--44968ae390.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/DOMMatrixReadOnly/flipY) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/dommatrixreadonly/flipy/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/dommatrixreadonly/flipy/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.DOMMatrixReadOnly.flipY`

## Reference text

*[worker availability: see upstream page]*

The **`flipY()`** method of the [DOMMatrixReadOnly](Web-API-DOMMatrixReadOnly--bdf6670e1a.md) interface creates a new matrix being the result of the original matrix flipped about the y-axis. This is equivalent to multiplying the matrix by `DOMMatrix(1, 0, 0, -1, 0, 0)`. The original matrix is not modified.

## Syntax

```js-nolint
flipY()
```

### Parameters

None.

### Return value

A [`DOMMatrix`](Web-API-DOMMatrix--9a7c72b90f.md).

## Examples

### Inverting a triangle

In this example, the SVG contains two identical [paths](../web-svg/Web-SVG-Reference-Attribute-d--44968ae390.md) in the shape of a triangle; they are both drawn to have the same size and position. The view box has a negative y value showing us content from both sides of the y-axis. This enables the flipped triangle to be within the viewport after it is transformed.

#### HTML

```html
<svg height="200" width="100" viewBox="0 -100 100 200">
  <path fill="red" d="M 0 0 L 100 0 L 50 100 Z" />
  <path fill="blue" d="M 0 0 L 100 0 L 50 100 Z" id="flipped" />
</svg>
```

#### JavaScript

The JavaScript creates an [identity matrix](https://developer.mozilla.org/en-US/docs/Web/API/DOMMatrixReadOnly/isIdentity), then uses the `flipY()` method to create a new matrix, which is then applied to the blue triangle, inverting it across the y-axis. The red triangle is left in place.

```js
const flipped = document.getElementById("flipped");
const matrix = new DOMMatrix();
const flippedMatrix = matrix.flipY();
flipped.setAttribute("transform", flippedMatrix.toString());
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/DOMMatrixReadOnly/flipY)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/DOMMatrixReadOnly/flipY)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/DOMMatrixReadOnly/flipY)

## See also

- [DOMMatrixReadOnly.flipX()](https://developer.mozilla.org/en-US/docs/Web/API/DOMMatrixReadOnly/flipX)
