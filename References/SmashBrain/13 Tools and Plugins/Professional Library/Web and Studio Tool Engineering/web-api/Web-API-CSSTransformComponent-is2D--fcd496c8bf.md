---
title: 'MDN — CSSTransformComponent: is2D property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/CSSTransformComponent/is2D
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: e758fa671ad6d4fe1b057712585be7c9be30146b855bca593190384e09e0cf73
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 163
---

# MDN — CSSTransformComponent: is2D property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSSRotate](Web-API-CSSRotate--f0ae8e976a.md) · [CSSTransformComponent](Web-API-CSSTransformComponent--afe9d9326c.md) · [CSSTransformComponent: toMatrix() method](Web-API-CSSTransformComponent-toMatrix--5798f6a330.md) · [CSS Typed Object Model API](Web-API-CSS_Typed_OM_API--1bdf47c04d.md) · [Using the CSS Typed Object Model](Web-API-CSS_Typed_OM_API-Guide--207bca4a54.md) · [`rotate()` CSS function](../web-css/Web-CSS-Reference-Values-transform-function-rotate--537bed9523.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/CSSTransformComponent/is2D) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/csstransformcomponent/is2d/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/csstransformcomponent/is2d/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.CSSTransformComponent.is2D`

## Reference text

*[worker availability: see upstream page]*

The **`is2D`** property of the [CSSTransformComponent](Web-API-CSSTransformComponent--afe9d9326c.md) interface represents whether the transform is 2D or 3D.

## Value

A boolean.
`true` if the transform is a 2D transform, `false` if it is a 3D transform.

## Description

The property can be both read and written, and is used in other methods to determine the form of the output.

For example, if the component represents [CSSRotate](Web-API-CSSRotate--f0ae8e976a.md) and `is2D` is `false`, then the string returned by [CSSTransformComponent.toString()](https://developer.mozilla.org/en-US/docs/Web/API/CSSTransformComponent/toString) will be in the form of the CSS transformation [rotate3d()](../web-css/Web-CSS-Reference-Values-transform-function-rotate3d--3c0ff6a364.md) function.
If the value is `true`, the string returned will be in the form of the 2-dimensional [rotate()](../web-css/Web-CSS-Reference-Values-transform-function-rotate--537bed9523.md) function.

More generally, when `is2D` is `true`, any attributes of the component that are only relevant to 3D transforms (such as [CSSTranslate.z](https://developer.mozilla.org/en-US/docs/Web/API/CSSTranslate/z)) are ignored, and have no effect on the component's serialization ([CSSTransformComponent.toString()](https://developer.mozilla.org/en-US/docs/Web/API/CSSTransformComponent/toString)) or its [matrix](Web-API-CSSTransformComponent-toMatrix--5798f6a330.md).

## Examples

### Reading and setting is2D

```js
const translate = new CSSTranslate(CSS.px(10), CSS.px(20), CSS.px(30));

console.log(translate.is2D); // false
console.log(translate.toString()); // "translate3d(10px, 20px, 30px)"

translate.is2D = true;

console.log(translate.toString()); // "translate(10px, 20px)"
console.log(translate.z.toString()); // "30px" — z is still set, just ignored
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/CSSTransformComponent/is2D)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/CSSTransformComponent/is2D)

## See also

- [CSSTransformComponent.toString()](https://developer.mozilla.org/en-US/docs/Web/API/CSSTransformComponent/toString)
- [CSSTransformComponent.toMatrix()](Web-API-CSSTransformComponent-toMatrix--5798f6a330.md)
- [CSSTransformValue.is2D](https://developer.mozilla.org/en-US/docs/Web/API/CSSTransformValue/is2D)
- [Using the CSS Typed OM](Web-API-CSS_Typed_OM_API-Guide--207bca4a54.md)
- [CSS Typed Object Model API](Web-API-CSS_Typed_OM_API--1bdf47c04d.md)
