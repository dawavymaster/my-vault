---
title: 'MDN — CSSMathValue: operator property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/CSSMathValue/operator
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 5d602e3204109fca417db6d0543e85f87b3d73df7d966f35ea31054bb7e59f48
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 150
---

# MDN — CSSMathValue: operator property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSSMathClamp](Web-API-CSSMathClamp--56b53ae4dc.md) · [CSSMathInvert](Web-API-CSSMathInvert--31d117ee0e.md) · [CSSMathMax](Web-API-CSSMathMax--04ef9718b3.md) · [CSSMathMin](Web-API-CSSMathMin--8c25312be7.md) · [CSSMathNegate](Web-API-CSSMathNegate--8dda015f0c.md) · [CSSMathProduct](Web-API-CSSMathProduct--ce564d8f31.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/CSSMathValue/operator) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/cssmathvalue/operator/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/cssmathvalue/operator/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.CSSMathValue.operator`

## Reference text

*[worker availability: see upstream page]*

The **`operator`** read-only property of the [CSSMathValue](Web-API-CSSMathValue--106e03b669.md) interface returns the operator that the current subtype represents.
For example, if the current `CSSMathValue` subtype is `CSSMathSum`, this property will return the string `"sum"`.

## Value

A [String](../web-javascript/Web-JavaScript-Reference-Global_Objects-String--f51671f85b.md).

| Interface                     | Value       |
| ----------------------------- | ----------- |
| [CSSMathSum](Web-API-CSSMathSum--a00f97c593.md)     | `"sum"`     |
| [CSSMathProduct](Web-API-CSSMathProduct--ce564d8f31.md) | `"product"` |
| [CSSMathMin](Web-API-CSSMathMin--8c25312be7.md)     | `"min"`     |
| [CSSMathMax](Web-API-CSSMathMax--04ef9718b3.md)     | `"max"`     |
| [CSSMathClamp](Web-API-CSSMathClamp--56b53ae4dc.md)   | `"clamp"`   |
| [CSSMathNegate](Web-API-CSSMathNegate--8dda015f0c.md)  | `"negate"`  |
| [CSSMathInvert](Web-API-CSSMathInvert--31d117ee0e.md)  | `"invert"`  |

## Examples

### Basic usage

This example shows how the `operator` property identifies the operation represented by a [calc()](../web-css/Web-CSS-Reference-Values-calc--245cca13e0.md) value's `CSSMathValue` subtype, including for a nested value.

#### HTML

```html
<div id="demoBox">Text</div>
```

```html hidden
<pre id="log"></pre>
```

#### CSS

`width` is set using a `calc()` subtraction, which is represented as a `CSSMathSum` whose second term is negated.

```css
#demoBox {
  width: calc(50% - 0.5vw);
}
```

```css hidden
#log {
  height: 80px;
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

We read the `width` value using [computedStyleMap()](Web-API-Element-computedStyleMap--6c8e23d983.md), then log its `operator` and the `operator` of its nested value.

```js
const styleMap = document.querySelector("#demoBox").computedStyleMap();
const width = styleMap.get("width");

log(`operator: ${width.operator}`);
log(`nested value operator: ${width.values[1].operator}`);
```

#### Result

`width` is represented by a `CSSMathSum` object whose `operator` is `"sum"`, because `calc(50% - 0.5vw)` is represented as an addition of `50%` and the negation of `0.5vw`.
The second nested value's `operator` is `"negate"`, reflecting that negation.

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/CSSMathValue/operator)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/CSSMathValue/operator)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/CSSMathValue/operator)
