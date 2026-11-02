---
title: 'MDN — DOMPointReadOnly: fromPoint() static method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/DOMPointReadOnly/fromPoint_static
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 341791594adcf933ec59ccd02a459e525b90b071300a785eea42b0d6d8f41725
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 284
---

# MDN — DOMPointReadOnly: fromPoint() static method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DOMPoint](Web-API-DOMPoint--d32220380e.md) · [DOMPointReadOnly](Web-API-DOMPointReadOnly--180b993b4a.md) · [DOMPointReadOnly: DOMPointReadOnly() constructor](Web-API-DOMPointReadOnly-DOMPointReadOnly--bd421ed6db.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/DOMPointReadOnly/fromPoint_static) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/dompointreadonly/frompoint_static/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/dompointreadonly/frompoint_static/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-static-method`
- browser-compat: `api.DOMPointReadOnly.fromPoint_static`

## Reference text

*[worker availability: see upstream page]*

The static **[DOMPointReadOnly](Web-API-DOMPointReadOnly--180b993b4a.md)**
method `fromPoint()` creates and returns a new
`DOMPointReadOnly` object given a source point.

You can also create a new `DOMPointReadOnly` object using the
[DOMPointReadOnly()](Web-API-DOMPointReadOnly-DOMPointReadOnly--bd421ed6db.md) constructor.

## Syntax

```js-nolint
DOMPointReadOnly.fromPoint(sourcePoint)
```

### Parameters

- `sourcePoint`
  - : A [DOMPoint](Web-API-DOMPoint--d32220380e.md) or [DOMPointReadOnly](Web-API-DOMPointReadOnly--180b993b4a.md) instance, or an object containing the following properties, from which to take the
    values of the new point's properties:
    - `x`
      - : An unrestricted floating-point value indicating the `x`-coordinate of the point in space. This is generally the horizontal coordinate, with positive values being to the right and negative values to the left. The default value is `0`.
    - `y`
      - : An unrestricted floating-point number providing the point's `y`-coordinate. This is the vertical coordinate, and barring any transforms applied to the coordinate system, positive values are downward and negative values upward toward the top of the screen. The default is `0`.
    - `z`
      - : An unrestricted floating-point value which gives the point's `z`-coordinate, which is (assuming no transformations that alter the situation) the depth coordinate; positive values are closer to the user and negative values retreat back into the screen. The default value is `0`.
    - `w`
      - : The point's `w` perspective value, given as an unrestricted floating-point number. The default is `1`.

### Return value

A new [DOMPointReadOnly](Web-API-DOMPointReadOnly--180b993b4a.md) object (which is identical to the source point).

## Examples

### Creating a 2D point

This sample creates a 2D point, specifying an inline object that includes the values to
use for [x](https://developer.mozilla.org/en-US/docs/Web/API/DOMPointReadOnly/x) and [y](https://developer.mozilla.org/en-US/docs/Web/API/DOMPointReadOnly/y).
The `z` and `w` properties are allowed to keep their
default values (`0` and `1` respectively).

```js
const point2D = DOMPointReadOnly.fromPoint({ x: 25, y: 25 });
```

### Creating a 3D point using an existing point

This example creates a point, `origPoint`, of type
[DOMPoint](Web-API-DOMPoint--d32220380e.md), using [DOMPoint()](https://developer.mozilla.org/en-US/docs/Web/API/DOMPoint/DOMPoint). That
point is then used as the input for `fromPoint()` to create a new point,
`newPoint`.

```js
const origPoint = new DOMPoint(25, 25, 100, 0.5);

const newPoint = DOMPointReadOnly.fromPoint(origPoint);
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/DOMPointReadOnly/fromPoint_static)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/DOMPointReadOnly/fromPoint_static)
