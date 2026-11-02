---
title: 'MDN — XRRay: XRRay() constructor'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/XRRay/XRRay
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 338248ce3a7118b981d27a69e075171469f836dfac73d1fe83dbe6d7f882efcd
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 211
upstream_status:
- experimental
---

# MDN — XRRay: XRRay() constructor

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DOMPoint](Web-API-DOMPoint--d32220380e.md) · [DOMPoint: fromPoint() static method](Web-API-DOMPoint-fromPoint_static--c444f33fe8.md) · [XRRay](Web-API-XRRay--125c01a004.md) · [XRRigidTransform](Web-API-XRRigidTransform--33fbef5b34.md) · [TypeError](../web-javascript/Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/XRRay/XRRay) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/xrray/xrray/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/xrray/xrray/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-constructor`
- browser-compat: `api.XRRay.XRRay`

## Reference text

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/XRRay/XRRay)*[secure context required]*

The **`XRRay()`** constructor creates a new [XRRay](Web-API-XRRay--125c01a004.md) object which is a geometric ray described by an origin point and a direction vector.

## Syntax

```js-nolint
new XRRay()
new XRRay(origin)
new XRRay(origin, direction)
new XRRay(transform)
```

### Parameters

- `origin` *[optional]*
  - : A point object defining the 3-dimensional point in space that the ray originates from, in meters. All dimensions are optional, however, if provided, the origin's `w` property must be 1.0. The object is initialized to `{ x: 0.0, y: 0.0, z: 0.0, w: 1.0 }` by default.
- `direction` *[optional]*
  - : A vector object defining the ray's 3-dimensional directional vector. All dimensions are optional, however, if provided, the direction's `w` property must be 0.0. The object is initialized to: `{ x: 0.0, y: 0.0, z: -1.0, w: 0.0 }` by default.
- `transform` *[optional]*
  - : An [XRRigidTransform](Web-API-XRRigidTransform--33fbef5b34.md) object representing the position and orientation of the ray.

### Return value

A newly-created [XRRay](Web-API-XRRay--125c01a004.md) object.

### Exceptions

- [TypeError](../web-javascript/Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md)
  - : Thrown if one of the following conditions is met:
    - all of `direction`'s `x`, `y`, and `z` coordinates are zero.
    - `direction`'s `w` coordinate is not 0.0.
    - `origin`'s `w` coordinate is not 1.0.

## Examples

### Creating `XRRay` objects

The `XRRay()` constructor allows you to create new rays by either providing an `origin` point and a `direction` vector, or by passing in an [XRRigidTransform](Web-API-XRRigidTransform--33fbef5b34.md) object.

```js
// Default configuration
let ray1 = new XRRay();

// Specifying origin, leaving direction as default
let ray2 = new XRRay({ y: 0.5 });

// Specifying both, origin and direction
let origin = { x: 10.0, y: 10.0, z: 10.0, w: 1.0 };
let direction = { x: 10.0, y: 0.0, z: 0.0, w: 0.0 };
let ray3 = new XRRay(origin, direction);

// Using DOMPoint.fromPoint
let ray4 = new XRRay(DOMPoint.fromPoint(origin), DOMPoint.fromPoint(direction));

// Using rigid transform
let rigidTransform = new XRRigidTransform(
  DOMPoint.fromPoint(origin),
  DOMPoint.fromPoint(direction),
);
let ray5 = new XRRay(rigidTransform);
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/XRRay/XRRay)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/XRRay/XRRay)

## See also

- [DOMPoint](Web-API-DOMPoint--d32220380e.md)
- [DOMPoint.fromPoint()](Web-API-DOMPoint-fromPoint_static--c444f33fe8.md)
