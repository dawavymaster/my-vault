---
title: 'MDN — CSSTransformComponent: toMatrix() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/CSSTransformComponent/toMatrix
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: e512bfae0addf2441f5294e18c8d45d1c680224af9af46bb1d115a1151b2d979
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 152
---

# MDN — CSSTransformComponent: toMatrix() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSSTransformComponent](Web-API-CSSTransformComponent--afe9d9326c.md) · [CSSTransformComponent: is2D property](Web-API-CSSTransformComponent-is2D--fcd496c8bf.md) · [CSS Typed Object Model API](Web-API-CSS_Typed_OM_API--1bdf47c04d.md) · [Using the CSS Typed Object Model](Web-API-CSS_Typed_OM_API-Guide--207bca4a54.md) · [DOMMatrix](Web-API-DOMMatrix--9a7c72b90f.md) · [Using CSS transforms](../web-css/Web-CSS-Guides-Transforms-Using--ad5981b56f.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/CSSTransformComponent/toMatrix) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/csstransformcomponent/tomatrix/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/csstransformcomponent/tomatrix/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.CSSTransformComponent.toMatrix`

## Reference text

*[worker availability: see upstream page]*

The **`toMatrix()`** method of the [CSSTransformComponent](Web-API-CSSTransformComponent--afe9d9326c.md) interface returns a [DOMMatrix](Web-API-DOMMatrix--9a7c72b90f.md) object.

All transform functions can be represented mathematically as a 4x4 transformation matrix.

> [!NOTE]
> The `is2D` property affects what transform, and therefore type of matrix that will be returned.
> CSS 2D and 3D transforms are different for legacy reasons.
> A brief explanation of 2D vs. 3D transforms can be found in [Using CSS transforms](../web-css/Web-CSS-Guides-Transforms-Using--ad5981b56f.md).

## Syntax

```js-nolint
toMatrix()
```

### Parameters

None.

### Return value

A [DOMMatrix](Web-API-DOMMatrix--9a7c72b90f.md) object.

### Exceptions

- [TypeError](../web-javascript/Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md)
  - : Raised if any lengths involved in generating the matrix are not compatible units with px (such as relative lengths or percentages).

## Examples

### Converting a component to a matrix

```js
const translate = new CSSTranslate(CSS.px(10), CSS.px(20));

const matrix = translate.toMatrix();
console.log(matrix.e, matrix.f); // 10 20
```

### Handling incompatible units

`toMatrix()` throws if a length can't be resolved to pixels, such as a percentage:

```js
const translate = new CSSTranslate(CSS.percent(50), CSS.px(20));

try {
  translate.toMatrix();
} catch (e) {
  console.log(e); // TypeError
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/CSSTransformComponent/toMatrix)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/CSSTransformComponent/toMatrix)

## See also

- [CSSTransformComponent.is2D](Web-API-CSSTransformComponent-is2D--fcd496c8bf.md)
- [CSSTransformComponent.toString()](https://developer.mozilla.org/en-US/docs/Web/API/CSSTransformComponent/toString)
- [CSSTransformValue.toMatrix()](https://developer.mozilla.org/en-US/docs/Web/API/CSSTransformValue/toMatrix)
- [Using the CSS Typed OM](Web-API-CSS_Typed_OM_API-Guide--207bca4a54.md)
- [CSS Typed Object Model API](Web-API-CSS_Typed_OM_API--1bdf47c04d.md)
