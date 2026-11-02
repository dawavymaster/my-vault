---
title: MDN — CSSFunctionRule
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/CSSFunctionRule
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: c7f07bf9b2b15ed0dde53495b8c6d63560a1295f0057663100f2cdb2124f1ca8
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 235
upstream_status:
- experimental
---

# MDN — CSSFunctionRule

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSSFunctionDeclarations](Web-API-CSSFunctionDeclarations--66cde73cd7.md) · [CSSFunctionDescriptors](Web-API-CSSFunctionDescriptors--5e89877188.md) · [CSS Object Model (CSSOM)](Web-API-CSS_Object_Model--bfdc281145.md) · [Using relative colors](../web-css/Web-CSS-Guides-Colors-Using_relative_colors--b82cdf33ee.md) · [At-rules](../web-css/Web-CSS-Guides-Syntax-At-rules--2742f2b06e.md) · [`@function` CSS at-rule](../web-css/Web-CSS-Reference-At-rules--function--8f78c6ac1e.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/CSSFunctionRule) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/cssfunctionrule/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/cssfunctionrule/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.CSSFunctionRule`

## Reference text

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/CSSFunctionRule)

The **`CSSFunctionRule`** interface of the [CSS Object Model](Web-API-CSS_Object_Model--bfdc281145.md) represents CSS [@function](../web-css/Web-CSS-Reference-At-rules--function--8f78c6ac1e.md) (custom function) [at-rules](../web-css/Web-CSS-Guides-Syntax-At-rules--2742f2b06e.md).

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/CSSFunctionRule)

## Instance properties

_This interface also inherits properties from [CSSGroupingRule](https://developer.mozilla.org/en-US/docs/Web/API/CSSGroupingRule)._

- [CSSFunctionRule.name](https://developer.mozilla.org/en-US/docs/Web/API/CSSFunctionRule/name) *[read-only]* *[experimental]*
  - : Returns a string representing the custom function's name.
- [CSSFunctionRule.returnType](https://developer.mozilla.org/en-US/docs/Web/API/CSSFunctionRule/returnType) *[read-only]* *[experimental]*
  - : Returns a string representing the custom function's return type.

## Instance methods

_This interface also inherits methods from [CSSGroupingRule](https://developer.mozilla.org/en-US/docs/Web/API/CSSGroupingRule)._

- [CSSFunctionRule.getParameters()](https://developer.mozilla.org/en-US/docs/Web/API/CSSFunctionRule/getParameters) *[experimental]*
  - : Returns an array of objects representing the custom function's parameters.

## Examples

### Basic `CSSFunctionRule` usage

In this example, we define a CSS custom function and then access it using the CSSOM.

#### CSS

Our CSS defines a custom function using the [@function](../web-css/Web-CSS-Reference-At-rules--function--8f78c6ac1e.md) at-rule. The function is called `--lighter()`, and outputs a lightened version of an input color. `--lighter()` accepts two parameters, a [&lt;color&gt;](https://developer.mozilla.org/en-US/docs/Web/CSS/color) and a [&lt;number&gt;](../web-css/Web-CSS-Reference-Values-number--b3ba697ee0.md). It returns an [oklch()](../web-css/Web-CSS-Reference-Values-color_value-oklch--6989f29d70.md) color created using [relative color syntax](../web-css/Web-CSS-Guides-Colors-Using_relative_colors--b82cdf33ee.md); the input color is transformed into an `oklch()` color and its lightness channel is increased by the input number.

```css live-sample___cssfunctionrule-basics
@function --lighter(--color <color>, --lightness-adjust <number>: 0.2) returns
  <color> {
  result: oklch(from var(--color) calc(l + var(--lightness-adjust)) c h);
}
```

#### JavaScript

Our script starts by getting a reference to the stylesheet attached to our document using [HTMLStyleElement.sheet](https://developer.mozilla.org/en-US/docs/Web/API/HTMLStyleElement/sheet), then getting a reference to the only rule in the stylesheet, the `CSSFunctionRule` — via [CSSStylesheet.cssRules](https://developer.mozilla.org/en-US/docs/Web/API/CSSStylesheet/cssRules). We then log each of the `CSSFunctionRule` members to the console.

```js live-sample___cssfunctionrule-basics
// Get a CSSFunctionRule
const cssFunc = document.getElementById("css-output").sheet.cssRules[0];

// Accessing CSSFunctionRule members
console.log(cssFunc.name);
console.log(cssFunc.returnType);
console.log(cssFunc.getParameters());
```

- The `name` property is equal to `--lighter`.
- The `returnType` property is equal to `<color>`.
- The `getParameters()` method returns an array that looks like so:
  ```js
  [
    { name: "--color", type: "<color>" },
    { defaultValue: "0.2", name: "--lightness-adjust", type: "<number>" },
  ];
  ```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/CSSFunctionRule)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/CSSFunctionRule)

## See also

- [@function](../web-css/Web-CSS-Reference-At-rules--function--8f78c6ac1e.md)
- [CSSFunctionDescriptors](Web-API-CSSFunctionDescriptors--5e89877188.md)
- [CSSFunctionDeclarations](Web-API-CSSFunctionDeclarations--66cde73cd7.md)
