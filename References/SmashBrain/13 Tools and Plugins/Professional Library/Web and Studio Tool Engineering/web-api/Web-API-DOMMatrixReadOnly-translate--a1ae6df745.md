---
title: 'MDN — DOMMatrixReadOnly: translate() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/DOMMatrixReadOnly/translate
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 5da8a0c02358c4d6bfcfb940d317986b03395c9c91509d660243c6ed6683896e
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 186
---

# MDN — DOMMatrixReadOnly: translate() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DOMMatrix](Web-API-DOMMatrix--9a7c72b90f.md) · [DOMMatrixReadOnly](Web-API-DOMMatrixReadOnly--bdf6670e1a.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/DOMMatrixReadOnly/translate) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/dommatrixreadonly/translate/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/dommatrixreadonly/translate/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.DOMMatrixReadOnly.translate`

## Reference text

*[worker availability: see upstream page]*

The `translate()` method of the [DOMMatrixReadOnly](Web-API-DOMMatrixReadOnly--bdf6670e1a.md) interface
creates a new matrix being the result of the original matrix with a translation applied.

## Syntax

```js-nolint
translate(translateX, translateY)
translate(translateX, translateY, translateZ)
```

### Parameters

- `translateX`
  - : A number representing the abscissa (x-coordinate) of the translating vector.
- `translateY`
  - : A number representing the ordinate (y-coordinate) of the translating vector.
- `translateZ` *[optional]*
  - : A number representing the z component of the translating vector. If not supplied,
    this defaults to 0. If this is anything other than 0, the resulting matrix will be
    3D.

### Return value

Returns a [`DOMMatrix`](Web-API-DOMMatrix--9a7c72b90f.md)
containing a new matrix being the result of the matrix being translated by the given
vector. The original matrix is not modified.

If a translation is applied about the z-axis, the resulting matrix will be a 4x4 3D
matrix.

## Examples

This SVG contains two squares, one red and one blue, each positioned at the document
origin:

```html
<svg width="250" height="250" viewBox="0 0 50 50">
  <rect width="25" height="25" fill="red" />
  <rect id="transformed" width="25" height="25" fill="blue" />
</svg>
```

The following JavaScript first creates an identity matrix, then uses the
`translate()` method to create a new, translated matrix — which is then
applied to the blue square as a `transform`. The red square is left in place.

```js
const matrix = new DOMMatrixReadOnly().translate(25, 25);

document
  .querySelector("#transformed")
  .setAttribute("transform", matrix.toString());
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/DOMMatrixReadOnly/translate)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/DOMMatrixReadOnly/translate)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/DOMMatrixReadOnly/translate)
