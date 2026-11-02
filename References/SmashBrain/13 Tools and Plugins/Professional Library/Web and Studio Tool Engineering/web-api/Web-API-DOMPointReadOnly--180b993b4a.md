---
title: MDN — DOMPointReadOnly
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/DOMPointReadOnly
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 315d1d25fe5eb6bf0d160c8441dc5c1e123bd2be97cf416be0ba902cc7b08e18
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 163
---

# MDN — DOMPointReadOnly

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DOMMatrix](Web-API-DOMMatrix--9a7c72b90f.md) · [DOMPoint](Web-API-DOMPoint--d32220380e.md) · [DOMPointReadOnly: DOMPointReadOnly() constructor](Web-API-DOMPointReadOnly-DOMPointReadOnly--bd421ed6db.md) · [DOMPointReadOnly: fromPoint() static method](Web-API-DOMPointReadOnly-fromPoint_static--1841e0ea8c.md) · [DOMRect](Web-API-DOMRect--644afed58e.md) · [JSON.stringify()](../web-javascript/Web-JavaScript-Reference-Global_Objects-JSON-stringify--ccf30de23e.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/DOMPointReadOnly) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/dompointreadonly/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/dompointreadonly/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.DOMPointReadOnly`

## Reference text

*[worker availability: see upstream page]*

The **`DOMPointReadOnly`** interface specifies the coordinate and perspective fields used by [DOMPoint](Web-API-DOMPoint--d32220380e.md) to define a 2D or 3D point in a coordinate system.

There are two ways to create a new `DOMPointReadOnly` instance. First, you can use its constructor, passing in the values of the parameters for each dimension and, optionally, the perspective:

```js
/* 2D */
const point2D = new DOMPointReadOnly(50, 50);

/* 3D */
const point3D = new DOMPointReadOnly(50, 50, 25);

/* 3D with perspective */
const point3DPerspective = new DOMPointReadOnly(100, 100, 100, 1.0);
```

The other option is to use the static [DOMPointReadOnly.fromPoint()](Web-API-DOMPointReadOnly-fromPoint_static--1841e0ea8c.md) method:

```js
const point = DOMPointReadOnly.fromPoint({ x: 100, y: 100, z: 50, w: 1.0 });
```

## Constructor

- [DOMPointReadOnly()](Web-API-DOMPointReadOnly-DOMPointReadOnly--bd421ed6db.md)
  - : Creates a new `DOMPointReadOnly` object given the values of its coordinates and perspective. To create a point using an object, you can instead use [DOMPointReadOnly.fromPoint()](Web-API-DOMPointReadOnly-fromPoint_static--1841e0ea8c.md).

## Instance properties

- [DOMPointReadOnly.x](https://developer.mozilla.org/en-US/docs/Web/API/DOMPointReadOnly/x) *[read-only]*
  - : The point's horizontal coordinate, `x`.
- [DOMPointReadOnly.y](https://developer.mozilla.org/en-US/docs/Web/API/DOMPointReadOnly/y) *[read-only]*
  - : The point's vertical coordinate, `y`.
- [DOMPointReadOnly.z](https://developer.mozilla.org/en-US/docs/Web/API/DOMPointReadOnly/z) *[read-only]*
  - : The point's depth coordinate, `z`.
- [DOMPointReadOnly.w](https://developer.mozilla.org/en-US/docs/Web/API/DOMPointReadOnly/w) *[read-only]*
  - : The point's perspective value, `w`.

## Static methods

- [DOMPointReadOnly.fromPoint()](Web-API-DOMPointReadOnly-fromPoint_static--1841e0ea8c.md)
  - : A static method that creates a new `DOMPointReadOnly` object given the coordinates provided in the specified object.

## Instance methods

- [matrixTransform()](https://developer.mozilla.org/en-US/docs/Web/API/DOMPointReadOnly/matrixTransform)
  - : Applies a matrix transform specified as an object to the `DOMPointReadOnly` object.
- [toJSON()](https://developer.mozilla.org/en-US/docs/Web/API/DOMPointReadOnly/toJSON)
  - : Returns a JSON-serializable plain object representing the `DOMPointReadOnly` object. Automatically called by [JSON.stringify()](../web-javascript/Web-JavaScript-Reference-Global_Objects-JSON-stringify--ccf30de23e.md).

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/DOMPointReadOnly)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/DOMPointReadOnly)

## See also

- [DOMPoint](Web-API-DOMPoint--d32220380e.md)
- [DOMRect](Web-API-DOMRect--644afed58e.md)
- [DOMMatrix](Web-API-DOMMatrix--9a7c72b90f.md)
