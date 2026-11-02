---
title: MDN — CSSTransformComponent
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/CSSTransformComponent
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 03fe02a9cc1a77913054b8f9c38697219d88e644d1d669284c0c222d1d6903d7
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 296
---

# MDN — CSSTransformComponent

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSSRotate](Web-API-CSSRotate--f0ae8e976a.md) · [CSSTransformComponent: is2D property](Web-API-CSSTransformComponent-is2D--fcd496c8bf.md) · [CSSTransformComponent: toMatrix() method](Web-API-CSSTransformComponent-toMatrix--5798f6a330.md) · [CSSTransformValue](Web-API-CSSTransformValue--f07d411b16.md) · [CSS Object Model (CSSOM)](Web-API-CSS_Object_Model--bfdc281145.md) · [CSS Typed Object Model API](Web-API-CSS_Typed_OM_API--1bdf47c04d.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/CSSTransformComponent) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/csstransformcomponent/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/csstransformcomponent/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.CSSTransformComponent`

## Reference text

*[worker availability: see upstream page]*

The **`CSSTransformComponent`** interface of the [CSS Typed Object Model API](Web-API-CSS_Object_Model--bfdc281145.md) is the base interface for objects that represent individual [transform functions](../web-css/Web-CSS-Reference-Values-transform-function--b633cc70ef.md), such as [`rotate()`](../web-css/Web-CSS-Reference-Values-transform-function-rotate--537bed9523.md) and [`scale()`](../web-css/Web-CSS-Reference-Values-transform-function-scale--4bcdc86f93.md).

## Instance properties

- [CSSTransformComponent.is2D](Web-API-CSSTransformComponent-is2D--fcd496c8bf.md)
  - : A boolean that represents whether the transform is 2D or 3D.

## Instance methods

- [CSSTransformComponent.toMatrix()](Web-API-CSSTransformComponent-toMatrix--5798f6a330.md)
  - : Returns a new [DOMMatrix](Web-API-DOMMatrix--9a7c72b90f.md) object.
- [CSSTransformComponent.toString()](https://developer.mozilla.org/en-US/docs/Web/API/CSSTransformComponent/toString)
  - : A string in the form of a CSS [transform function](../web-css/Web-CSS-Reference-Values-transform-function--b633cc70ef.md).

## Interfaces based on `CSSTransformComponent`

- [CSSTranslate](https://developer.mozilla.org/en-US/docs/Web/API/CSSTranslate)
- [CSSRotate](Web-API-CSSRotate--f0ae8e976a.md)
- [CSSScale](https://developer.mozilla.org/en-US/docs/Web/API/CSSScale)
- [CSSSkew](https://developer.mozilla.org/en-US/docs/Web/API/CSSSkew)
- [CSSSkewX](https://developer.mozilla.org/en-US/docs/Web/API/CSSSkewX)
- [CSSSkewY](https://developer.mozilla.org/en-US/docs/Web/API/CSSSkewY)
- [CSSPerspective](https://developer.mozilla.org/en-US/docs/Web/API/CSSPerspective)
- [CSSMatrixComponent](https://developer.mozilla.org/en-US/docs/Web/API/CSSMatrixComponent)

## Description

The `CSSTransformComponent` interface is the abstract base interface for objects that represent a single [transform-function](../web-css/Web-CSS-Reference-Values-transform-function--b633cc70ef.md) in the `transform-list` of values as used by the CSS [transform](../web-css/Web-CSS-Reference-Properties-transform--5b65cb0acf.md) property.

A `CSSTransformComponent` in isolation can't represent a CSS property value.
Instead, the [CSSTransformValue](Web-API-CSSTransformValue--f07d411b16.md) interface represents the `transform-list` itself, and can be iterated to get each of the values in the transform.

The [concrete interfaces representing each transform function](#interfaces_based_on_csstransformcomponent) are listed in the previous section (the interface has no constructor of its own, so it can't be instantiated directly).

The interface has an `is2D` property for determining whether a component is a 2D or 3D transform.
This is used to format the output, ignoring 3D attributes when a component represents a 2D transform.
This allows a single interface to represent both the 2D and 3D forms of a given transform function.

## Examples

### Basic usage

This example shows how you might construct a [CSSTranslate](https://developer.mozilla.org/en-US/docs/Web/API/CSSTranslate) instance (one of the `CSSTransformComponent`-derived types) and read its matrix and string forms.

```js
const translate = new CSSTranslate(CSS.px(10), CSS.px(20));

console.log(translate.is2D); // true
console.log(translate.toString()); // "translate(10px, 20px)"

const matrix = translate.toMatrix();
console.log(matrix.e, matrix.f); // 10 20
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/CSSTransformComponent)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/CSSTransformComponent)

## See also

- [CSSTransformValue](Web-API-CSSTransformValue--f07d411b16.md)
- [DOMMatrix](Web-API-DOMMatrix--9a7c72b90f.md)
- [Using the CSS Typed OM](Web-API-CSS_Typed_OM_API-Guide--207bca4a54.md)
- [CSS Typed Object Model API](Web-API-CSS_Typed_OM_API--1bdf47c04d.md)
