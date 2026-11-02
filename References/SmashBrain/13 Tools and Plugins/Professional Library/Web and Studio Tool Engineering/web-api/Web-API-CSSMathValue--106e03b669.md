---
title: MDN — CSSMathValue
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/CSSMathValue
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 8786b34cd98eca2ab97d9b3021ff17014b8365d323fb8dd913a386582fa2aaac
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 197
---

# MDN — CSSMathValue

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSSMathClamp](Web-API-CSSMathClamp--56b53ae4dc.md) · [CSSMathInvert](Web-API-CSSMathInvert--31d117ee0e.md) · [CSSMathMax](Web-API-CSSMathMax--04ef9718b3.md) · [CSSMathMin](Web-API-CSSMathMin--8c25312be7.md) · [CSSMathNegate](Web-API-CSSMathNegate--8dda015f0c.md) · [CSSMathProduct](Web-API-CSSMathProduct--ce564d8f31.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/CSSMathValue) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/cssmathvalue/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/cssmathvalue/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.CSSMathValue`

## Reference text

*[worker availability: see upstream page]*

The **`CSSMathValue`** interface of the [CSS Typed Object Model API](Web-API-CSS_Object_Model--bfdc281145.md) is the base interface for objects representing complex numeric values produced by the CSS [calc()](../web-css/Web-CSS-Reference-Values-calc--245cca13e0.md), [min()](../web-css/Web-CSS-Reference-Values-min--9752f840bf.md), [max()](../web-css/Web-CSS-Reference-Values-max--d4ae5c5429.md), and [clamp()](../web-css/Web-CSS-Reference-Values-clamp--d7af24e866.md) functions.

> [!NOTE]
> `CSSMathValue` cannot be constructed directly.
> Instances are returned by the platform (for example via [StylePropertyMapReadOnly.get()](Web-API-StylePropertyMapReadOnly-get--679165a657.md)) as one of its subtypes, listed below.

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/CSSMathValue)

## Instance properties

- [CSSMathValue.operator](Web-API-CSSMathValue-operator--893cc6324a.md) *[read-only]*
  - : Returns the operator that the current subtype represents.

## Static methods

_Also inherits methods from its parent interface, [CSSNumericValue](Web-API-CSSNumericValue--0ed5d82d1b.md)._

## Instance methods

_Also inherits methods from its parent interface, [CSSNumericValue](Web-API-CSSNumericValue--0ed5d82d1b.md)._

## Interfaces based on CSSMathValue

- [CSSMathClamp](Web-API-CSSMathClamp--56b53ae4dc.md)
- [CSSMathInvert](Web-API-CSSMathInvert--31d117ee0e.md)
- [CSSMathMax](Web-API-CSSMathMax--04ef9718b3.md)
- [CSSMathMin](Web-API-CSSMathMin--8c25312be7.md)
- [CSSMathNegate](Web-API-CSSMathNegate--8dda015f0c.md)
- [CSSMathProduct](Web-API-CSSMathProduct--ce564d8f31.md)
- [CSSMathSum](Web-API-CSSMathSum--a00f97c593.md)

## Examples

### `calc()` representations

This example shows how the [operator](Web-API-CSSMathValue-operator--893cc6324a.md) property identifies the operation represented by a [calc()](../web-css/Web-CSS-Reference-Values-calc--245cca13e0.md) value's `CSSMathValue` subtype, including for a nested value.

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
  width: calc(30% - 20px);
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

log(`type: ${width.constructor.name}`);
log(`operator: ${width.operator}`);
log(`nested value type: ${width.values[1].constructor.name}`);
log(`nested value operator: ${width.values[1].operator}`);
```

#### Result

`width` is represented by a `CSSMathSum` object whose `operator` is `"sum"`, because `calc(30% - 20px)` is represented as an addition of `30%` and the negation of `20px`.
The second nested value's type is `CSSMathNegate` and its `operator` is `"negate"` (reflecting that negation).

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/CSSMathValue)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/CSSMathValue)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/CSSMathValue)
