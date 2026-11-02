---
title: 'MDN — DOMPoint: fromPoint() static method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/DOMPoint/fromPoint_static
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 8f9dc28107ab8ef9e4d6ab8ce00898ee5c7d704afca37cab2066e13c9087ce51
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 318
---

# MDN — DOMPoint: fromPoint() static method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DOMPoint](Web-API-DOMPoint--d32220380e.md) · [DOMPointReadOnly](Web-API-DOMPointReadOnly--180b993b4a.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/DOMPoint/fromPoint_static) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/dompoint/frompoint_static/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/dompoint/frompoint_static/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-static-method`
- browser-compat: `api.DOMPoint.fromPoint_static`

## Reference text

*[worker availability: see upstream page]*

The **`fromPoint()`** static method of the [DOMPoint](Web-API-DOMPoint--d32220380e.md) interface creates and returns a new mutable `DOMPoint` object given a source point.

You can also create a new `DOMPoint` object using the
[DOMPoint()](https://developer.mozilla.org/en-US/docs/Web/API/DOMPoint/DOMPoint) constructor.

Although this interface is based on `DOMPointReadOnly`, it is not read-only;
the properties within may be changed at will.

## Syntax

```js-nolint
DOMPoint.fromPoint(sourcePoint)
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

A new [DOMPoint](Web-API-DOMPoint--d32220380e.md) object whose coordinate and perspective values are
identical to those in the source point. The point's properties are mutable and may be
changed at any time.

## Examples

### Creating a mutable point from a read-only point

If you have a [DOMPointReadOnly](Web-API-DOMPointReadOnly--180b993b4a.md) object, you can easily create a mutable
copy of that point:

```js
const mutablePoint = DOMPoint.fromPoint(readOnlyPoint);
```

### Creating a 2D point

This sample creates a 2D point, specifying an inline object that includes the values to
use for [x](https://developer.mozilla.org/en-US/docs/Web/API/DOMPointReadOnly/x) and [y](https://developer.mozilla.org/en-US/docs/Web/API/DOMPointReadOnly/y).
The _z_ and _w_ properties are allowed to keep their default values (0 and 1 respectively).

```js
const center = DOMPoint.fromPoint({ x: 75, y: -50 });
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/DOMPoint/fromPoint_static)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/DOMPoint/fromPoint_static)
