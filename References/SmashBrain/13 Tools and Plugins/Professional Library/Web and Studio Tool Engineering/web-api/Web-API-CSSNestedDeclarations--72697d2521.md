---
title: MDN — CSSNestedDeclarations
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/CSSNestedDeclarations
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: a8393fec6a18a223ff1cb7e4fee69f2b5b648574f2b6722d6f04a747a382b5d9
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 304
---

# MDN — CSSNestedDeclarations

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSSRule](Web-API-CSSRule--b0ce4dbfc0.md) · [CSS Object Model (CSSOM)](Web-API-CSS_Object_Model--bfdc281145.md) · [Using CSS nesting](../web-css/Web-CSS-Guides-Nesting-Using--369e006ea9.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/CSSNestedDeclarations) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/cssnesteddeclarations/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/cssnesteddeclarations/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.CSSNestedDeclarations`

## Reference text

The **`CSSNestedDeclarations`** interface of the [CSS Rule API](Web-API-CSSRule--b0ce4dbfc0.md) is used to group nested [CSSRule](Web-API-CSSRule--b0ce4dbfc0.md)s.

The interface allows the [CSS Object Model (CSSOM)](Web-API-CSS_Object_Model--bfdc281145.md) to mirror the structure of CSS documents with nested CSS rules, and ensure that rules are parsed and evaluated in the order that they are declared.

> [!NOTE]
> Implementations that do not support this interface may parse nested rules in the wrong order.
> See [Browser compatibility](#browser_compatibility) for more information.

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/CSSNestedDeclarations)

## Instance properties

_Inherits properties from its ancestor [CSSRule](Web-API-CSSRule--b0ce4dbfc0.md)._

- [CSSNestedDeclarations.style](https://developer.mozilla.org/en-US/docs/Web/API/CSSNestedDeclarations/style) *[read-only]*
  - : Returns the values of the nested rules.

## Instance methods

_No specific methods; inherits methods from its ancestor [CSSRule](Web-API-CSSRule--b0ce4dbfc0.md)._

## Examples

### CSS

The CSS below includes a selector `.foo` that contains two declarations and a media query.

```css
.foo {
  background-color: silver;
  @media screen {
    color: tomato;
  }
  color: black;
}
```

This is represented by a number of JavaScript objects in the [CSS Object Model](Web-API-CSS_Object_Model--bfdc281145.md):

- A [CSSStyleRule](https://developer.mozilla.org/en-US/docs/Web/API/CSSStyleRule) object that represents the `background-color: silver` rule.
  This can be returned via `document.styleSheets[0].cssRules[0]`.
- A [CSSMediaRule](https://developer.mozilla.org/en-US/docs/Web/API/CSSMediaRule) object that represents the `@media screen` rule, and which can be returned via `document.styleSheets[0].cssRules[0].cssRules[0]`.
  - The `CSSMediaRule` object contains a `CSSNestedDeclaration` object which represents the `color: tomato` rule nested by the `@media screen` rule.
    This can be returned via `document.styleSheets[0].cssRules[0].cssRules[0].cssRules[0]`.
- The final rule is a `CSSNestedDeclaration` object that represents the `color: black` rule in the stylesheet, and which can be returned via `document.styleSheets[0].cssRules[0].cssRules[1]`.

> [!NOTE]
> All top-level styles after the first `CSSNestedDeclaration` must also be represented as `CSSNestedDeclaration` objects in order to follow the [CSS nested declarations rule](../web-css/Web-CSS-Guides-Nesting-Using--369e006ea9.md)

### CSSOM (CSS Object Model)

```plain
↳ CSSStyleRule
  .style
    - background-color: silver
  ↳ CSSMediaRule
    ↳ CSSNestedDeclarations
      .style (CSSStyleDeclaration, 1) =
      - color: tomato
  ↳ CSSNestedDeclarations
    .style (CSSStyleDeclaration, 1) =
      - color: black
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/CSSNestedDeclarations)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/CSSNestedDeclarations)

## See Also

- [CSSNestedDeclarations.style](https://developer.mozilla.org/en-US/docs/Web/API/CSSNestedDeclarations/style)
- [The Nested Declarations Rule](../web-css/Web-CSS-Guides-Nesting-Using--369e006ea9.md)
