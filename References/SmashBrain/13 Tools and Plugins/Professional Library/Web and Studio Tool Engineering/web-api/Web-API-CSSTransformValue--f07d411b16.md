---
title: MDN — CSSTransformValue
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/CSSTransformValue
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: ab6fee470bfff40d95155a30b229098cd4319ec2b13f2f06bdad44c7564504dc
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 354
---

# MDN — CSSTransformValue

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSSImageValue](Web-API-CSSImageValue--1c55720565.md) · [CSSKeywordValue](Web-API-CSSKeywordValue--bfc7ba42ad.md) · [CSSNumericValue](Web-API-CSSNumericValue--0ed5d82d1b.md) · [CSSTransformComponent](Web-API-CSSTransformComponent--afe9d9326c.md) · [CSSUnparsedValue](Web-API-CSSUnparsedValue--f2fb6a9488.md) · [CSS Object Model (CSSOM)](Web-API-CSS_Object_Model--bfdc281145.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/CSSTransformValue) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/csstransformvalue/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/csstransformvalue/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.CSSTransformValue`

## Reference text

*[worker availability: see upstream page]*

The **`CSSTransformValue`** interface of the [CSS Typed Object Model API](Web-API-CSS_Object_Model--bfdc281145.md) represents `transform-list` values as used by the CSS [transform](../web-css/Web-CSS-Reference-Properties-transform--5b65cb0acf.md) property.
It is an iterable of [CSSTransformComponent](Web-API-CSSTransformComponent--afe9d9326c.md) objects, each representing a single [transform-function](../web-css/Web-CSS-Reference-Values-transform-function--b633cc70ef.md).

The items can be accessed and set by index (`transformValue[0]`), and as an iterable it can be used with a [for...of](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Statements/for///of) loop or the spread syntax.

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/CSSTransformValue)

## Constructor

- [CSSTransformValue()](https://developer.mozilla.org/en-US/docs/Web/API/CSSTransformValue/CSSTransformValue)
  - : Creates a new `CSSTransformValue` object.

## Instance properties

- [CSSTransformValue.length](https://developer.mozilla.org/en-US/docs/Web/API/CSSTransformValue/length) *[read-only]*
  - : Returns the number of items in the object.
- [CSSTransformValue.is2D](https://developer.mozilla.org/en-US/docs/Web/API/CSSTransformValue/is2D) *[read-only]*
  - : Returns a boolean indicating whether the transform is 2D or 3D.

## Instance methods

_Also inherits methods from its parent interface, [CSSStyleValue](https://developer.mozilla.org/en-US/docs/Web/API/CSSStyleValue)._

- [CSSTransformValue.toMatrix()](https://developer.mozilla.org/en-US/docs/Web/API/CSSTransformValue/toMatrix)
  - : Returns a new [DOMMatrix](Web-API-DOMMatrix--9a7c72b90f.md) object.
- [CSSTransformValue.entries()](https://developer.mozilla.org/en-US/docs/Web/API/CSSTransformValue/entries)
  - : Returns a new _array iterator_ that yields `[index, value]` pairs for each item in the object.
- [CSSTransformValue.forEach()](https://developer.mozilla.org/en-US/docs/Web/API/CSSTransformValue/forEach)
  - : Executes a provided function once for each item in the object.
- [CSSTransformValue.keys()](https://developer.mozilla.org/en-US/docs/Web/API/CSSTransformValue/keys)
  - : Returns a new _array iterator_ that yields the index of each item in the object.
- [CSSTransformValue.values()](https://developer.mozilla.org/en-US/docs/Web/API/CSSTransformValue/values)
  - : Returns a new _array iterator_ that yields each item in the object.

## Description

Each item in a `CSSTransformValue` is a [CSSTransformComponent](Web-API-CSSTransformComponent--afe9d9326c.md)-derived object, such as a [CSSScale](https://developer.mozilla.org/en-US/docs/Web/API/CSSScale) or [CSSTranslate](https://developer.mozilla.org/en-US/docs/Web/API/CSSTranslate), representing a single [transform function](../web-css/Web-CSS-Reference-Values-transform-function--b633cc70ef.md) object.

The [CSSTransformValue()](https://developer.mozilla.org/en-US/docs/Web/API/CSSTransformValue/CSSTransformValue) constructor throws a [TypeError](../web-javascript/Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md) if given an empty array — a `CSSTransformValue` always contains at least one component.

[CSSTransformValue.is2D](https://developer.mozilla.org/en-US/docs/Web/API/CSSTransformValue/is2D) is `true` only if every component's own `is2D` is `true`; if any component is a 3D transform, the whole `CSSTransformValue` is treated as 3D.

## Examples

### Creating, reading, and updating a `CSSTransformValue`

This example creates a `CSSTransformValue`, then reads its items via `length`, indexed access, and iteration, and finally replaces one of the items by assigning to its index.

```js
const transform = new CSSTransformValue([
  new CSSTranslate(CSS.px(10), CSS.px(20)),
  new CSSScale(2, 3),
]);

console.log(transform.length); // 2
console.log(transform[0].toString()); // "translate(10px, 20px)"

for (const component of transform) {
  console.log(component.toString());
}
// "translate(10px, 20px)"
// "scale(2, 3)"

transform[1] = new CSSScale(4, 5);
console.log(transform[1].toString()); // "scale(4, 5)"
```

### Reading a transform from a computed style map

A `CSSTransformValue` instance is returned when you read the value of the [transform](../web-css/Web-CSS-Reference-Properties-transform--5b65cb0acf.md) property from a [StylePropertyMapReadOnly](Web-API-StylePropertyMapReadOnly--e04c2d4314.md).
This example reads the computed `transform` of a button styled with `transform: scale(0.95)`.
See the [`CSSTransformValue` with `CSSScale`](Web-API-CSS_Typed_OM_API-Guide--207bca4a54.md) section of the CSS Typed OM guide for more detail on this example.

```html
<button id="btn">Styled button</button>
```

```css
#btn {
  display: inline-block;
  transform: scale(0.95);
}
```

```js
const styleMap = document.getElementById("btn").computedStyleMap();
const transform = styleMap.get("transform");

console.log(transform); // CSSTransformValue {0: CSSScale, length: 1, is2D: true}
console.log(transform.length); // 1
console.log(transform[0].x); // CSSUnitValue {value: 0.95, unit: "number"}
console.log(transform.is2D); // true
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/CSSTransformValue)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/CSSTransformValue)

## See also

- [CSSTransformComponent](Web-API-CSSTransformComponent--afe9d9326c.md)
- [CSSImageValue](Web-API-CSSImageValue--1c55720565.md)
- [CSSKeywordValue](Web-API-CSSKeywordValue--bfc7ba42ad.md)
- [CSSNumericValue](Web-API-CSSNumericValue--0ed5d82d1b.md)
- [CSSPositionValue](https://developer.mozilla.org/en-US/docs/Web/API/CSSPositionValue)
- [CSSUnparsedValue](Web-API-CSSUnparsedValue--f2fb6a9488.md)
- [Using the CSS Typed OM](Web-API-CSS_Typed_OM_API-Guide--207bca4a54.md)
- [CSS Typed Object Model API](Web-API-CSS_Typed_OM_API--1bdf47c04d.md)
