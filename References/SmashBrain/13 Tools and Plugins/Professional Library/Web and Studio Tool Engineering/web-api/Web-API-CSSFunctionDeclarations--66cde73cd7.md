---
title: MDN — CSSFunctionDeclarations
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/CSSFunctionDeclarations
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: b2be5f73a9425a2b990c6407b800cb641b1c879af07352f0abbbb28737078247
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 555
upstream_status:
- experimental
---

# MDN — CSSFunctionDeclarations

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSSFunctionDescriptors](Web-API-CSSFunctionDescriptors--5e89877188.md) · [CSSFunctionRule](Web-API-CSSFunctionRule--2b92dcd7ed.md) · [CSSRule](Web-API-CSSRule--b0ce4dbfc0.md) · [CSSRuleList](Web-API-CSSRuleList--57b9f27c03.md) · [CSS Object Model (CSSOM)](Web-API-CSS_Object_Model--bfdc281145.md) · [Using CSS custom properties (variables)](../web-css/Web-CSS-Guides-Cascading_variables-Using_custom_properties--46efc5bf2c.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/CSSFunctionDeclarations) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/cssfunctiondeclarations/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/cssfunctiondeclarations/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.CSSFunctionDeclarations`

## Reference text

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/CSSFunctionDeclarations)

The **`CSSFunctionDeclarations`** interface of the [CSS Object Model](Web-API-CSS_Object_Model--bfdc281145.md) represents a consecutive run of CSS declarations included within a [@function](../web-css/Web-CSS-Reference-At-rules--function--8f78c6ac1e.md) body.

This can include [CSS custom properties](../web-css/Web-CSS-Guides-Cascading_variables-Using_custom_properties--46efc5bf2c.md), and the value of the `results` descriptor inside the `@function` body, but it doesn't include blocks such as [@media](../web-css/Web-CSS-Reference-At-rules--media--680d5f3b8d.md) at-rules that may be included. Such a block, included in the middle of a set of declarations, would cause the body contents to be broken up into separate `CSSFunctionDeclarations` objects, as seen in our [Multiple `CSSFunctionDeclarations`](#multiple_cssfunctiondeclarations) demo.

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/CSSFunctionDeclarations)

## Instance properties

_This interface also inherits properties from [CSSRule](Web-API-CSSRule--b0ce4dbfc0.md)._

- [CSSFunctionDeclarations.style](https://developer.mozilla.org/en-US/docs/Web/API/CSSFunctionDeclarations/style) *[read-only]* *[experimental]*
  - : Returns a [CSSFunctionDescriptors](Web-API-CSSFunctionDescriptors--5e89877188.md) object representing the descriptors available in a [@function](../web-css/Web-CSS-Reference-At-rules--function--8f78c6ac1e.md) body.

## Examples

### Basic `CSSFunctionDeclarations` usage

In this example, we define a CSS custom function and then access its declarations using the CSSOM.

#### CSS

Our CSS defines a custom function using the [@function](../web-css/Web-CSS-Reference-At-rules--function--8f78c6ac1e.md) at-rule. The function is called `--lighter()`, and outputs a lightened version of an input color. `--lighter()` accepts two parameters, a [&lt;color&gt;](https://developer.mozilla.org/en-US/docs/Web/CSS/color) and a [&lt;number&gt;](../web-css/Web-CSS-Reference-Values-number--b3ba697ee0.md). It returns an [oklch()](../web-css/Web-CSS-Reference-Values-color_value-oklch--6989f29d70.md) color created using [relative color syntax](../web-css/Web-CSS-Guides-Colors-Using_relative_colors--b82cdf33ee.md); the input color is transformed into an `oklch()` color and its lightness channel is increased by the input number.

```css live-sample___cssfunctiondeclarations-basics
@function --lighter(--color <color>, --lightness-adjust <number>: 0.2) returns
  <color> {
  --someVar: 100;
  result: oklch(from var(--color) calc(l + var(--lightness-adjust)) c h);
}
```

We've also included a local [custom property](../web-css/Web-CSS-Guides-Cascading_variables-Using_custom_properties--46efc5bf2c.md) inside the function, `--someVar`, which isn't used, but illustrates what happens when multiple declarations are available continuously inside the `@function` body.

#### JavaScript

Our script starts by getting a reference to the stylesheet attached to our document using [HTMLStyleElement.sheet](https://developer.mozilla.org/en-US/docs/Web/API/HTMLStyleElement/sheet), then getting a reference to the only rule in the stylesheet, the `CSSFunctionRule` — via [CSSStylesheet.cssRules](https://developer.mozilla.org/en-US/docs/Web/API/CSSStylesheet/cssRules).

We then access the `CSSFunctionDeclarations` object representing the only continuous run of declarations inside the function using [cssRules\[0\]](https://developer.mozilla.org/en-US/docs/Web/API/CSSGroupingRule/cssRules), access its descriptor's information using [CSSFunctionDeclarations.style](https://developer.mozilla.org/en-US/docs/Web/API/CSSFunctionDeclarations/style), and then access the descriptor length and style information. All of this information is logged to the console.

```js live-sample___cssfunctiondeclarations-basics
// Get a CSSFunctionRule
const cssFunc = document.getElementById("css-output").sheet.cssRules[0];

// Accessing CSSFunctionDeclarations and CSSFunctionDescriptors
console.log(cssFunc.cssRules[0]); // CSSFunctionDeclarations
console.log(cssFunc.cssRules[0].style); // CSSFunctionDescriptors
console.log(cssFunc.cssRules[0].style.length);
console.log(cssFunc.cssRules[0].style.result);
```

Most notably:

- The `length` property is equal to `2`, as there are two parts to the descriptor's text (`--someVar: 100;` and `result: oklch(from var(--color) calc(l + var(--lightness-adjust)) c h);`).
- The `result` property is equal to the `@function` body's `result` descriptor, which is `oklch(from var(--color) calc(l + var(--lightness-adjust)) c h)`.

### Multiple `CSSFunctionDeclarations`

In this example, we show how a `@media` at-rule inserted in the middle of a set of declarations causes two `CSSFunctionDeclarations` objects to be generated.

#### CSS

Our CSS shows a `@function` example taken from the specification, `--bar()`, which doesn't do much, but features a set of declarations separated by a `@media` block.

```css live-sample___multiple-cssfunctiondeclarations
@function --bar() {
  --x: 42;
  result: var(--y);
  @media (width > 1000px) {
    /* ... */
  }
  --y: var(--x);
}
```

#### JavaScript

Our script starts by getting a reference to the stylesheet attached to our document via [HTMLStyleElement.sheet](https://developer.mozilla.org/en-US/docs/Web/API/HTMLStyleElement/sheet), then getting a reference to the only rule in the stylesheet, the `CSSFunctionRule` — via [CSSStylesheet.cssRules](https://developer.mozilla.org/en-US/docs/Web/API/CSSStylesheet/cssRules).

We then access the [CSSGroupingRule.cssRules](https://developer.mozilla.org/en-US/docs/Web/API/CSSGroupingRule/cssRules), logging its value to the console. This returns a [CSSRuleList](Web-API-CSSRuleList--57b9f27c03.md) object containing three objects:

- A `CSSFunctionDeclarations` object representing the `--x: 42;result: var(--y);` portion.
- A [CSSMediaRule](https://developer.mozilla.org/en-US/docs/Web/API/CSSMediaRule) object representing the `@media` at-rule.
- A second `CSSFunctionDeclarations` object representing the `--y: var(--x);` portion.

```js live-sample___multiple-cssfunctiondeclarations
// Get a CSSFunctionRule
const cssFunc = document.getElementById("css-output").sheet.cssRules[0];

// Accessing both CSSFunctionDeclarations
console.log(cssFunc.cssRules);
```

We then log a few details of each `CSSFunctionDeclarations` object to the console — the object itself, the [CSSFunctionDescriptors](Web-API-CSSFunctionDescriptors--5e89877188.md) object contained in its `style` property, and the [CSSFunctionDescriptors.result](https://developer.mozilla.org/en-US/docs/Web/API/CSSFunctionDescriptors/result) property.

```js live-sample___multiple-cssfunctiondeclarations
console.log(cssFunc.cssRules[0]); // First CSSFunctionDeclarations
console.log(cssFunc.cssRules[0].style); // CSSFunctionDescriptors
console.log(cssFunc.cssRules[0].style.result);

console.log(cssFunc.cssRules[2]); // Second CSSFunctionDeclarations
console.log(cssFunc.cssRules[2].style); // CSSFunctionDescriptors
console.log(cssFunc.cssRules[2].style.result);
```

In the second case, `result` returns an empty string, because the second declarations portion does not contain a `result` descriptor.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/CSSFunctionDeclarations)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/CSSFunctionDeclarations)

## See also

- [@function](../web-css/Web-CSS-Reference-At-rules--function--8f78c6ac1e.md)
- [CSSFunctionRule](Web-API-CSSFunctionRule--2b92dcd7ed.md)
- [CSSFunctionDescriptors](Web-API-CSSFunctionDescriptors--5e89877188.md)
