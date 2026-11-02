---
title: MDN — CSSMathSum
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/CSSMathSum
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: d001d949309133ca407c21ba6dac1ea80cada2e2778624f921d6557feb87809c
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 383
---

# MDN — CSSMathSum

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSSMathNegate](Web-API-CSSMathNegate--8dda015f0c.md) · [CSSMathProduct](Web-API-CSSMathProduct--ce564d8f31.md) · [CSSMathValue](Web-API-CSSMathValue--106e03b669.md) · [CSSMathValue: operator property](Web-API-CSSMathValue-operator--893cc6324a.md) · [CSSNumericArray](Web-API-CSSNumericArray--2150ed415d.md) · [CSSNumericValue](Web-API-CSSNumericValue--0ed5d82d1b.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/CSSMathSum) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/cssmathsum/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/cssmathsum/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.CSSMathSum`

## Reference text

*[worker availability: see upstream page]*

The **`CSSMathSum`** interface of the [CSS Typed Object Model API](Web-API-CSS_Object_Model--bfdc281145.md) represents the sum of two or more [CSSNumericValue](Web-API-CSSNumericValue--0ed5d82d1b.md) values — in cases where the result can't be represented as a single value.

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/CSSMathSum)

## Constructor

- [CSSMathSum()](https://developer.mozilla.org/en-US/docs/Web/API/CSSMathSum/CSSMathSum) *[experimental]*
  - : Creates a new `CSSMathSum` object.

## Instance properties

_Also inherits properties from its parent interface, [CSSMathValue](Web-API-CSSMathValue--106e03b669.md)._

- [CSSMathSum.values](https://developer.mozilla.org/en-US/docs/Web/API/CSSMathSum/values) *[read-only]*
  - : Returns a [CSSNumericArray](Web-API-CSSNumericArray--2150ed415d.md) object which contains one or more [CSSNumericValue](Web-API-CSSNumericValue--0ed5d82d1b.md) objects.

## Static methods

_Also inherits methods from its parent interface, [CSSMathValue](Web-API-CSSMathValue--106e03b669.md)._

## Instance methods

_Also inherits methods from its parent interface, [CSSMathValue](Web-API-CSSMathValue--106e03b669.md)._

## Description

A `CSSMathSum` is produced whenever an addition or subtraction can't be resolved to a single value — for example, when the operands use different units, such as a length and a percentage.

Calling [add()](https://developer.mozilla.org/en-US/docs/Web/API/CSSNumericValue/add) or [sub()](https://developer.mozilla.org/en-US/docs/Web/API/CSSNumericValue/sub) on operands that can't be combined returns a `CSSMathSum`; if every operand shares the same unit, they resolve immediately to a single [CSSUnitValue](Web-API-CSSUnitValue--933ef64299.md) instead.
[toSum()](https://developer.mozilla.org/en-US/docs/Web/API/CSSNumericValue/toSum), by contrast, always returns a `CSSMathSum`, even when its terms could be combined into a single value.

[`StylePropertyMapReadOnly.get()`](Web-API-StylePropertyMapReadOnly-get--679165a657.md) returns a `CSSMathSum` the same way — for a [calc()](../web-css/Web-CSS-Reference-Values-calc--245cca13e0.md) value that resolves to an addition or subtraction it can't combine into one value.

`CSSMathSum` represents the sum expression itself, not a resolved value.
To get the resolved value, use [getComputedStyle()](Web-API-Window-getComputedStyle--102473702f.md).

## Examples

### Basic usage

The following code creates a `CSSMathSum` instance from three values, then reads back its `operator` and `values` properties.

```js
const sum = new CSSMathSum(CSS.px(10), CSS.em(5), CSS.percent(50));

console.log(sum.constructor.name); // "CSSMathSum"
console.log(sum.operator); // 'sum'

console.log(sum.values); // CSSNumericArray {0: CSSUnitValue, 1: CSSUnitValue, 2: CSSUnitValue, length: 3}
console.log(sum.values[0]); // CSSUnitValue {value: 10, unit: "px"}
```

### `calc()` representations

This example shows how a [calc()](../web-css/Web-CSS-Reference-Values-calc--245cca13e0.md) addition is represented by a [CSSUnitValue](Web-API-CSSUnitValue--933ef64299.md) or a `CSSMathSum`, depending on whether its terms share a unit.

#### HTML

```html
<div id="demoBox">Text</div>
```

```html hidden
<pre id="log"></pre>
```

#### CSS

`width` is set using a `calc()` sum whose terms are both `px` lengths, so the browser can resolve it to a single fixed value immediately.
`font-size` is set using a `calc()` sum that mixes `rem` and `vw`, so the browser can't combine the terms until layout (this will be represented by a `CSSMathSum`).

```css
#demoBox {
  width: calc(10px + 5px);
  font-size: calc(1rem + 5vw);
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
`font-size` is represented by a `CSSMathSum` object that exposes the `calc()` sum's original terms.

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/CSSMathSum)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/CSSMathSum)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/CSSMathSum)

## See also

- [add()](https://developer.mozilla.org/en-US/docs/Web/API/CSSNumericValue/add)
- [sub()](https://developer.mozilla.org/en-US/docs/Web/API/CSSNumericValue/sub)
- [toSum()](https://developer.mozilla.org/en-US/docs/Web/API/CSSNumericValue/toSum)
- [CSSMathValue.operator](Web-API-CSSMathValue-operator--893cc6324a.md)
- [CSSMathNegate](Web-API-CSSMathNegate--8dda015f0c.md)
- [CSSMathProduct](Web-API-CSSMathProduct--ce564d8f31.md)
