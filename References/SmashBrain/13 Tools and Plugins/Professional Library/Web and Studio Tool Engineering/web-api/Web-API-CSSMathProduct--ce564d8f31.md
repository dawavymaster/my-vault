---
title: MDN — CSSMathProduct
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/CSSMathProduct
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 4e49a5cdefd681210b6c088e8770d73099363fb597f741c82849b42a5610fdc6
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 412
---

# MDN — CSSMathProduct

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSSMathInvert](Web-API-CSSMathInvert--31d117ee0e.md) · [CSSMathProduct: CSSMathProduct() constructor](Web-API-CSSMathProduct-CSSMathProduct--40532ea122.md) · [CSSMathSum](Web-API-CSSMathSum--a00f97c593.md) · [CSSMathValue](Web-API-CSSMathValue--106e03b669.md) · [CSSMathValue: operator property](Web-API-CSSMathValue-operator--893cc6324a.md) · [CSSNumericArray](Web-API-CSSNumericArray--2150ed415d.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/CSSMathProduct) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/cssmathproduct/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/cssmathproduct/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.CSSMathProduct`

## Reference text

*[worker availability: see upstream page]*

The **`CSSMathProduct`** interface of the [CSS Typed Object Model API](Web-API-CSS_Object_Model--bfdc281145.md) represents the product of two or more [CSSNumericValue](Web-API-CSSNumericValue--0ed5d82d1b.md) values — in cases where the result can't be represented as a single value.

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/CSSMathProduct)

## Constructor

- [CSSMathProduct()](Web-API-CSSMathProduct-CSSMathProduct--40532ea122.md) *[experimental]*
  - : Creates a new `CSSMathProduct` object.

## Instance properties

_Also inherits properties from its parent interface, [CSSMathValue](Web-API-CSSMathValue--106e03b669.md)._

- [CSSMathProduct.values](https://developer.mozilla.org/en-US/docs/Web/API/CSSMathProduct/values) *[read-only]*
  - : Returns a [CSSNumericArray](Web-API-CSSNumericArray--2150ed415d.md) object which contains one or more [CSSNumericValue](Web-API-CSSNumericValue--0ed5d82d1b.md) objects.

## Static methods

_Also inherits methods from its parent interface, [CSSMathValue](Web-API-CSSMathValue--106e03b669.md)._

## Instance methods

_Also inherits methods from its parent interface, [CSSMathValue](Web-API-CSSMathValue--106e03b669.md)._

## Description

A `CSSMathProduct` is produced whenever a multiplication or division can't be resolved to a single value — this happens when more than one operand carries a unit, for example, multiplying two lengths (`10px * 20px`) or a length by a percentage, rather than a value and a plain number.

Calling [mul()](https://developer.mozilla.org/en-US/docs/Web/API/CSSNumericValue/mul) or [div()](https://developer.mozilla.org/en-US/docs/Web/API/CSSNumericValue/div) on operands that can't be combined returns a `CSSMathProduct`; if every operand is a plain number, or all but one of them are, they resolve immediately to a single [CSSUnitValue](Web-API-CSSUnitValue--933ef64299.md) instead.

[`StylePropertyMapReadOnly.get()`](Web-API-StylePropertyMapReadOnly-get--679165a657.md) returns a `CSSMathProduct` the same way — for a [calc()](../web-css/Web-CSS-Reference-Values-calc--245cca13e0.md) value that resolves to a multiplication or division it can't combine into one value.

`CSSMathProduct` represents the product expression itself, not a resolved value.
To get the resolved value, use [getComputedStyle()](Web-API-Window-getComputedStyle--102473702f.md).

## Examples

### Basic usage

The following code creates a `CSSMathProduct` instance from two values, then reads back its `operator` and `values` properties.

```js
const product = new CSSMathProduct(CSS.px(10), CSS.percent(50));

console.log(product.constructor.name); // "CSSMathProduct"
console.log(product.operator); // 'product'
console.log(product.values); // CSSNumericArray {0: CSSUnitValue, 1: CSSUnitValue, length: 2}
console.log(product.values[0]); // CSSUnitValue {value: 10, unit: "px"}
```

### `calc()` representations

This example shows how a [calc()](../web-css/Web-CSS-Reference-Values-calc--245cca13e0.md) multiplication is represented by a [CSSUnitValue](Web-API-CSSUnitValue--933ef64299.md) or a `CSSMathProduct`, depending on whether it can be resolved to a single value.

#### HTML

```html
<div id="demoBox">Text</div>
```

```html hidden
<pre id="log"></pre>
```

#### CSS

`width` is set using a `calc()` product of a length and a plain number, so the browser can resolve it to a single fixed value immediately.
`font-size` is set using a `calc()` product that multiplies a plain number by a parenthesized sum of `1rem` and `5vw`; since the sum itself can't be combined into a single value (it mixes units), the product can't either, and this will be represented by a `CSSMathProduct`.

```css
#demoBox {
  width: calc(10px * 2);
  font-size: calc(2 * (1rem + 5vw));
}
```

```css hidden
#log {
  height: 200px;
  overflow: scroll;
  padding: 0.5rem;
  border: 1px solid black;
}
```

#### JavaScript

```js hidden
const logElement = document.querySelector("#log");
function log(text) {
  logElement.innerText += `${text}\n`;
}
```

First we find the demo box's style rule and read its `width` and `font-size` values using [styleMap](https://developer.mozilla.org/en-US/docs/Web/API/CSSStyleRule/styleMap).

```js
const demoBox = document.querySelector("#demoBox");

const rules = document.getElementById("css-output").sheet.cssRules;
const rule = [...rules].find((r) => r.selectorText === "#demoBox");
const styleMap = rule.styleMap;
const width = styleMap.get("width");
const fontSize = styleMap.get("font-size");
```

We then log the type and value of the CSS Typed OM representations, followed by the computed (resolved) values.

```js
log("width");
log(` type: ${width.constructor.name}`);
log(` value: ${width}`);
log(` resolved: ${getComputedStyle(demoBox).width}`);

log("\nfont-size");
log(` type: ${fontSize.constructor.name}`);
log(` values: [${[...fontSize.values].join(", ")}]`);
log(` resolved: ${getComputedStyle(demoBox).fontSize}`);
```

#### Result

`width` is represented by a `CSSUnitValue` object, which has a value that matches the resolved width.
`font-size` is represented by a `CSSMathProduct` object that exposes the `calc()` product's original terms.

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/CSSMathProduct)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/CSSMathProduct)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/CSSMathProduct)

## See also

- [mul()](https://developer.mozilla.org/en-US/docs/Web/API/CSSNumericValue/mul)
- [div()](https://developer.mozilla.org/en-US/docs/Web/API/CSSNumericValue/div)
- [CSSMathValue.operator](Web-API-CSSMathValue-operator--893cc6324a.md)
- [CSSMathInvert](Web-API-CSSMathInvert--31d117ee0e.md)
- [CSSMathSum](Web-API-CSSMathSum--a00f97c593.md)
