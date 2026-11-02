---
title: MDN — CSSFunctionDescriptors
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/CSSFunctionDescriptors
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 556ef73e7b878e9732726a9ca7e039d4022c640f152c8de7b51fcb6842c62eb8
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 251
upstream_status:
- experimental
---

# MDN — CSSFunctionDescriptors

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSSFunctionDeclarations](Web-API-CSSFunctionDeclarations--66cde73cd7.md) · [CSSFunctionRule](Web-API-CSSFunctionRule--2b92dcd7ed.md) · [CSSStyleDeclaration](Web-API-CSSStyleDeclaration--15c4761d27.md) · [CSS Object Model (CSSOM)](Web-API-CSS_Object_Model--bfdc281145.md) · [Using relative colors](../web-css/Web-CSS-Guides-Colors-Using_relative_colors--b82cdf33ee.md) · [`@function` CSS at-rule](../web-css/Web-CSS-Reference-At-rules--function--8f78c6ac1e.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/CSSFunctionDescriptors) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/cssfunctiondescriptors/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/cssfunctiondescriptors/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.CSSFunctionDescriptors`

## Reference text

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/CSSFunctionDescriptors)

The **`CSSFunctionDescriptors`** interface of the [CSS Object Model](Web-API-CSS_Object_Model--bfdc281145.md) represents the descriptors contained within a set of CSS declarations represented by a [CSSFunctionDeclarations](Web-API-CSSFunctionDeclarations--66cde73cd7.md) object.

A `CSSFunctionDescriptors` object is accessed via the [CSSFunctionDeclarations.style](https://developer.mozilla.org/en-US/docs/Web/API/CSSFunctionDeclarations/style) property.

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/CSSFunctionDescriptors)

## Instance properties

_This interface also inherits properties from [CSSStyleDeclaration](Web-API-CSSStyleDeclaration--15c4761d27.md)._

- [CSSFunctionDescriptors.result](https://developer.mozilla.org/en-US/docs/Web/API/CSSFunctionDescriptors/result) *[read-only]* *[experimental]*
  - : Returns a string representing a `result` descriptor, if one exists in the associated set of declarations.

## Examples

### Basic `CSSFunctionDescriptors` usage

In this example, we define a CSS custom function and then access its declarations using the CSSOM.

#### CSS

Our CSS defines a custom function using the [@function](../web-css/Web-CSS-Reference-At-rules--function--8f78c6ac1e.md) at-rule. The function is called `--lighter()`, and outputs a lightened version of an input color. `--lighter()` accepts two parameters, a [&lt;color&gt;](https://developer.mozilla.org/en-US/docs/Web/CSS/color) and a [&lt;number&gt;](../web-css/Web-CSS-Reference-Values-number--b3ba697ee0.md). It returns an [oklch()](../web-css/Web-CSS-Reference-Values-color_value-oklch--6989f29d70.md) color created using [relative color syntax](../web-css/Web-CSS-Guides-Colors-Using_relative_colors--b82cdf33ee.md); the input color is transformed into an `oklch()` color and its lightness channel is increased by the input number.

```css live-sample___cssfunctiondescriptors-basics
@function --lighter(--color <color>, --lightness-adjust <number>: 0.2) returns
  <color> {
  result: oklch(from var(--color) calc(l + var(--lightness-adjust)) c h);
}
```

#### JavaScript

Our script starts by getting a reference to the stylesheet attached to our document using [HTMLStyleElement.sheet](https://developer.mozilla.org/en-US/docs/Web/API/HTMLStyleElement/sheet), then getting a reference to the only rule in the stylesheet, the `CSSFunctionRule` — via [CSSStylesheet.cssRules](https://developer.mozilla.org/en-US/docs/Web/API/CSSStylesheet/cssRules).

We then access the `CSSFunctionDeclarations` object representing the only continuous run of declarations inside the function using [cssRules\[0\]](https://developer.mozilla.org/en-US/docs/Web/API/CSSGroupingRule/cssRules), access its descriptor's information using [CSSFunctionDeclarations.style](https://developer.mozilla.org/en-US/docs/Web/API/CSSFunctionDeclarations/style), and then access the descriptor style information. All of this information is logged to the console.

```js live-sample___cssfunctiondescriptors-basics
// Get a CSSFunctionRule
const cssFunc = document.getElementById("css-output").sheet.cssRules[0];

// Accessing CSSFunctionDeclarations and CSSFunctionDescriptors
console.log(cssFunc.cssRules[0]); // CSSFunctionDeclarations
console.log(cssFunc.cssRules[0].style); // CSSFunctionDescriptors
console.log(cssFunc.cssRules[0].style.result);
```

Most notably, the `result` property is equal to the `@function` body's `result` descriptor, which is `oklch(from var(--color) calc(l + var(--lightness-adjust)) c h)`.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/CSSFunctionDescriptors)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/CSSFunctionDescriptors)

## See also

- [@function](../web-css/Web-CSS-Reference-At-rules--function--8f78c6ac1e.md)
- [CSSFunctionRule](Web-API-CSSFunctionRule--2b92dcd7ed.md)
- [CSSFunctionDeclarations](Web-API-CSSFunctionDeclarations--66cde73cd7.md)
