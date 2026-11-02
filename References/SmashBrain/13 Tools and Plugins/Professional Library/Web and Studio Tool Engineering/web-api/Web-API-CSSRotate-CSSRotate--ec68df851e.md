---
title: 'MDN — CSSRotate: CSSRotate() constructor'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/CSSRotate/CSSRotate
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: c7a4de6979858fac3e3f93273850d99cb10680f70c3537b6ada51d437950c6ac
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 277
---

# MDN — CSSRotate: CSSRotate() constructor

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSSNumericValue](Web-API-CSSNumericValue--0ed5d82d1b.md) · [CSSRotate](Web-API-CSSRotate--f0ae8e976a.md) · [CSSTransformComponent](Web-API-CSSTransformComponent--afe9d9326c.md) · [CSS Typed Object Model API](Web-API-CSS_Typed_OM_API--1bdf47c04d.md) · [Using the CSS Typed Object Model](Web-API-CSS_Typed_OM_API-Guide--207bca4a54.md) · [`transform` CSS property](../web-css/Web-CSS-Reference-Properties-transform--5b65cb0acf.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/CSSRotate/CSSRotate) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/cssrotate/cssrotate/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/cssrotate/cssrotate/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-constructor`
- browser-compat: `api.CSSRotate.CSSRotate`

## Reference text

*[worker availability: see upstream page]*

The **`CSSRotate()`** constructor creates a new [CSSRotate](Web-API-CSSRotate--f0ae8e976a.md) object representing the [rotate()](../web-css/Web-CSS-Reference-Values-transform-function-rotate--537bed9523.md) value of the individual [transform](../web-css/Web-CSS-Reference-Properties-transform--5b65cb0acf.md) property in CSS.

This can be specified as either a 2D rotation by a particular angle, or as a 3D rotation by an angle around a particular axis.

## Syntax

```js-nolint
new CSSRotate(angle)
new CSSRotate(x, y, z, angle)
```

### Parameters

- [angle](https://developer.mozilla.org/en-US/docs/Web/API/CSSRotate/angle)
  - : A value for the angle of rotation of the [CSSRotate](Web-API-CSSRotate--f0ae8e976a.md) object to be constructed.
    This must be a [CSSNumericValue](Web-API-CSSNumericValue--0ed5d82d1b.md).
- [x](https://developer.mozilla.org/en-US/docs/Web/API/CSSRotate/x) *[optional]*
  - : A number or [CSSNumericValue](Web-API-CSSNumericValue--0ed5d82d1b.md) value indicating the x-coordinate of the rotation axis vector of the [CSSRotate](Web-API-CSSRotate--f0ae8e976a.md) object to be constructed.
    Only used, and required, when constructing a 3D rotation; the 2-argument form implies a rotation axis of `(0, 0, 1)` (the z-axis).
- [y](https://developer.mozilla.org/en-US/docs/Web/API/CSSRotate/y) *[optional]*
  - : A number or [CSSNumericValue](Web-API-CSSNumericValue--0ed5d82d1b.md) value indicating the y-coordinate of the rotation axis vector of the [CSSRotate](Web-API-CSSRotate--f0ae8e976a.md) object to be constructed.
    Only used, and required, when constructing a 3D rotation.
- [z](https://developer.mozilla.org/en-US/docs/Web/API/CSSRotate/z) *[optional]*
  - : A number or [CSSNumericValue](Web-API-CSSNumericValue--0ed5d82d1b.md) value indicating the z-coordinate of the rotation axis vector of the [CSSRotate](Web-API-CSSRotate--f0ae8e976a.md) object to be constructed.
    Only used, and required, when constructing a 3D rotation.

### Exceptions

- [TypeError](../web-javascript/Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md)
  - : Raised if the value of the `angle` property is not an [`<angle>`](../web-css/Web-CSS-Reference-Values-angle--351b81e429.md) value or `CSSRotate.x`, `CSSRotate.y`, `CSSRotate.z` are not [`<number>`](../web-css/Web-CSS-Reference-Values-number--b3ba697ee0.md) values.

## Examples

### Constructing a 2D rotation

The 2-argument form takes only an angle, and implies a rotation around the z-axis (equivalent to `rotate3d(0, 0, 1, angle)`):

```js
const rotate2D = new CSSRotate(CSS.deg(45));

console.log(rotate2D.is2D); // true
console.log(rotate2D.toString()); // "rotate(45deg)"
```

### Constructing a 3D rotation

The 4-argument form takes the rotation axis coordinates followed by the angle:

```js
const rotate3D = new CSSRotate(1, 1, 0, CSS.deg(45));

console.log(rotate3D.is2D); // false
console.log(rotate3D.toString()); // "rotate3d(1, 1, 0,45deg)"
```

### Handling an invalid angle

```js
try {
  const rotate = new CSSRotate(CSS.px(45));
} catch (e) {
  console.log(e); // TypeError: px is not an angle
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/CSSRotate/CSSRotate)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/CSSRotate/CSSRotate)

## See also

- [CSSRotate.angle](https://developer.mozilla.org/en-US/docs/Web/API/CSSRotate/angle)
- [CSSRotate.x](https://developer.mozilla.org/en-US/docs/Web/API/CSSRotate/x)
- [CSSRotate.y](https://developer.mozilla.org/en-US/docs/Web/API/CSSRotate/y)
- [CSSRotate.z](https://developer.mozilla.org/en-US/docs/Web/API/CSSRotate/z)
- [CSSTransformComponent](Web-API-CSSTransformComponent--afe9d9326c.md)
- [Using the CSS Typed OM](Web-API-CSS_Typed_OM_API-Guide--207bca4a54.md)
- [CSS Typed Object Model API](Web-API-CSS_Typed_OM_API--1bdf47c04d.md)
