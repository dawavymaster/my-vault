---
title: MDN — CSSMathMin
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/CSSMathMin
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 5ddc759ea1d65fa8294e0f657d8df5d0b64ba0acaa679584585339255b6c601f
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 373
---

# MDN — CSSMathMin

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSSMathValue](Web-API-CSSMathValue--106e03b669.md) · [CSSNumericArray](Web-API-CSSNumericArray--2150ed415d.md) · [CSSNumericValue](Web-API-CSSNumericValue--0ed5d82d1b.md) · [CSSUnitValue](Web-API-CSSUnitValue--933ef64299.md) · [CSS Object Model (CSSOM)](Web-API-CSS_Object_Model--bfdc281145.md) · [Window: getComputedStyle() method](Web-API-Window-getComputedStyle--102473702f.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/CSSMathMin) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/cssmathmin/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/cssmathmin/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.CSSMathMin`

## Reference text

*[worker availability: see upstream page]*

The **`CSSMathMin`** interface of the [CSS Typed Object Model API](Web-API-CSS_Object_Model--bfdc281145.md) represents the CSS [min()](../web-css/Web-CSS-Reference-Values-min--9752f840bf.md) function.

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/CSSMathMin)

## Constructor

- [CSSMathMin()](https://developer.mozilla.org/en-US/docs/Web/API/CSSMathMin/CSSMathMin) *[experimental]*
  - : Creates a new `CSSMathMin` object.

## Instance properties

_Also inherits properties from its parent interface, [CSSMathValue](Web-API-CSSMathValue--106e03b669.md)._

- [CSSMathMin.values](https://developer.mozilla.org/en-US/docs/Web/API/CSSMathMin/values) *[read-only]*
  - : Returns a [CSSNumericArray](Web-API-CSSNumericArray--2150ed415d.md) object which contains one or more [CSSNumericValue](Web-API-CSSNumericValue--0ed5d82d1b.md) objects.

## Static methods

_Also inherits methods from its parent interface, [CSSMathValue](Web-API-CSSMathValue--106e03b669.md)._

## Instance methods

_Also inherits methods from its parent interface, [CSSMathValue](Web-API-CSSMathValue--106e03b669.md)._

## Description

The CSS [min()](../web-css/Web-CSS-Reference-Values-min--9752f840bf.md) function takes one or more comma-separated values as arguments and returns the smallest of them.

If all arguments are absolute values, such as pixel lengths, `min()` is resolved to a single value at parse time, represented by the CSS Typed Object Model as a [CSSUnitValue](Web-API-CSSUnitValue--933ef64299.md).
If the `min()` expression can't be resolved to a single value at parse time (say, because one of its arguments uses a relative unit like `vw` or `%`), the function is represented as a `CSSMathMin` object, and the arguments passed to `min()` (or to the `CSSMathMin()` constructor) are exposed as the `values` property.

Note that `CSSMathMin` represents the `min()` function, not its resolved value.
In order to determine the value of a property using `min()`, you need to read its computed style (for example with [getComputedStyle()](Web-API-Window-getComputedStyle--102473702f.md)).

## Examples

### Basic usage

The following code creates a `CSSMathMin` instance from three values, then reads back its `operator` and `values` properties.

```js
const min = new CSSMathMin(CSS.px(10), CSS.em(5), CSS.percent(50));

console.log(min.constructor.name); // "CSSMathMin"
console.log(min.operator); // 'min'
console.log(min.values);
// CSSNumericArray {0: CSSUnitValue, 1: CSSUnitValue, 2: CSSUnitValue, length: 3}
console.log(min.values[0]); // CSSUnitValue {value: 10, unit: "px"}
```

### `min()` representations

This example shows how [min()](../web-css/Web-CSS-Reference-Values-min--9752f840bf.md) is represented by a [CSSUnitValue](Web-API-CSSUnitValue--933ef64299.md) or a `CSSMathMin`, depending on whether all of its arguments are absolute values.

#### HTML

```html
<div id="demoBox">Text</div>
```

```html hidden
<pre id="log"></pre>
```

#### CSS

`width` is set using a `min()` whose arguments are all absolute lengths, so the browser can resolve it to a single fixed value immediately.
`font-size` is set using a `min()` where one argument uses the relative unit `vw`, so the browser can't resolve it until layout (this will be represented by a `CSSMathMin`).

```css
#demoBox {
  width: min(10px, 50px);
  font-size: min(1rem, 5vw);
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
`font-size` is represented by a `CSSMathMin` object that exposes the `min()` function's original operands.

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/CSSMathMin)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/CSSMathMin)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/CSSMathMin)
