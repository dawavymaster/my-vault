---
title: 'MDN — CSSStyleRule: style property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/CSSStyleRule/style
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 1808b61d67ce6b742313df66d1caca1bab99799d5bd08240a1b63145990548eb
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 239
---

# MDN — CSSStyleRule: style property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSSRule](Web-API-CSSRule--b0ce4dbfc0.md) · [CSSStyleDeclaration](Web-API-CSSStyleDeclaration--15c4761d27.md) · [CSSStyleDeclaration: setProperty() method](Web-API-CSSStyleDeclaration-setProperty--a73b22047e.md) · [CSSStyleProperties](Web-API-CSSStyleProperties--38b0ff3ae1.md) · [CSS properties](../web-css/Web-CSS-Reference-Properties--f760a64d3d.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/CSSStyleRule/style) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/cssstylerule/style/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/cssstylerule/style/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.CSSStyleRule.style`

## Reference text

The read-only **`style`** property of the [CSSStyleRule](https://developer.mozilla.org/en-US/docs/Web/API/CSSStyleRule) interface contains a [CSSStyleProperties](Web-API-CSSStyleProperties--38b0ff3ae1.md) object representing the properties list in this style rule's body.

Each [CSS property](../web-css/Web-CSS-Reference-Properties--f760a64d3d.md) supported by the browser is present on the object.
The properties that are not defined inline in the corresponding CSS declaration are set to the empty string (`""`).

## Value

A [CSSStyleProperties](Web-API-CSSStyleProperties--38b0ff3ae1.md) object.

> [!NOTE]
> Earlier versions of the specification returned a [CSSStyleDeclaration](Web-API-CSSStyleDeclaration--15c4761d27.md), which is now the base class of [CSSStyleProperties](Web-API-CSSStyleProperties--38b0ff3ae1.md).
> See the [browser compatibility](#browser_compatibility) table for browser support information.

Although the `style` property itself is read-only in the sense that you can't replace the `CSSStyleProperties` object, you can still assign to the `style` property directly, which is equivalent to assigning to its [cssText](https://developer.mozilla.org/en-US/docs/Web/API/CSSStyleDeclaration/cssText) property. You can also modify the `CSSStyleProperties` object using the [setProperty()](Web-API-CSSStyleDeclaration-setProperty--a73b22047e.md) and [removeProperty()](https://developer.mozilla.org/en-US/docs/Web/API/CSSStyleDeclaration/removeProperty) methods.

## Examples

### Getting the styles for a style rule

The CSS below defines the style rule for the `h1` selector, which is represented in code by a [CSSStyleRule](https://developer.mozilla.org/en-US/docs/Web/API/CSSStyleRule) instance.
The declaration block is that part of the style rule that appears within the braces and that actually provides the style definitions (for the selector, the part that comes before the braces), which is represented in code by the `style` property.

```css
h1 {
  color: pink;
}
```

Assuming the above style rule is the first rule in the document, it will be the first [CSSRule](Web-API-CSSRule--b0ce4dbfc0.md) returned by `document.styleSheets[0].cssRules`.
`myRules[0].style` returns a [CSSStyleProperties](Web-API-CSSStyleProperties--38b0ff3ae1.md) object representing the declarations defined for `h1`.

```js
const myRules = document.styleSheets[0].cssRules;
console.log(myRules[0].style); // a CSSStyleProperties representing the declarations on the h1.
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/CSSStyleRule/style)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/CSSStyleRule/style)
