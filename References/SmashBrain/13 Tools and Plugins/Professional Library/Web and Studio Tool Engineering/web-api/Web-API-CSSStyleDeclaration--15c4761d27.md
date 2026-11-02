---
title: MDN — CSSStyleDeclaration
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/CSSStyleDeclaration
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: c346979008221185857f924ddaad887df4752200b314d4543f14f07eee15aaa5
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 323
---

# MDN — CSSStyleDeclaration

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSSPageDescriptors](Web-API-CSSPageDescriptors--163eb195c1.md) · [CSSRule](Web-API-CSSRule--b0ce4dbfc0.md) · [CSSStyleDeclaration: getPropertyValue() method](Web-API-CSSStyleDeclaration-getPropertyValue--32d30748a0.md) · [CSSStyleDeclaration: setProperty() method](Web-API-CSSStyleDeclaration-setProperty--a73b22047e.md) · [CSSStyleProperties](Web-API-CSSStyleProperties--38b0ff3ae1.md) · [CSSStyleRule: style property](Web-API-CSSStyleRule-style--59004613b7.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/CSSStyleDeclaration) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/cssstyledeclaration/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/cssstyledeclaration/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.CSSStyleDeclaration`

## Reference text

The **`CSSStyleDeclaration`** interface is the base class for objects that represent CSS declaration blocks with different supported sets of CSS style information:

- [CSSStyleProperties](Web-API-CSSStyleProperties--38b0ff3ae1.md) — CSS styles declared in stylesheet ([CSSStyleRule.style](Web-API-CSSStyleRule-style--59004613b7.md)), inline styles for an element such as [HTMLElement](Web-API-HTMLElement-style--e3fa4f3b49.md), [SVGElement](Web-API-SVGElement-style--22a561b6a9.md), and [MathMLElement](Web-API-MathMLElement-style--a7861ad903.md), or the computed style for an element returned by [Window.getComputedStyle()](Web-API-Window-getComputedStyle--102473702f.md).
- [CSSPageDescriptors](Web-API-CSSPageDescriptors--163eb195c1.md) — Styles for CSS [at-rules](../web-css/Web-CSS-Guides-Syntax-At-rules--2742f2b06e.md).

The interface exposes style information and various style-related methods and properties.
For example, it provides [getPropertyValue()](Web-API-CSSStyleDeclaration-getPropertyValue--32d30748a0.md) for getting the value of a dash-named CSS property, such as `border-top`, which can't be directly accessed using dot notation because of the hyphens in its name.

> [!NOTE]
> Earlier versions of the specification used `CSSStyleDeclaration` to represent all CSS declaration blocks, and some browsers and browser versions may still do so (check the browser compatibility tables for the above APIs).
> Generally the same website code will be functional in both old and new versions, but some properties returned in a `CSSStyleDeclaration` may not be relevant in a particular context.

## Attributes

- [CSSStyleDeclaration.cssText](https://developer.mozilla.org/en-US/docs/Web/API/CSSStyleDeclaration/cssText)
  - : Textual representation of the declaration block, if and only if it is exposed via [HTMLElement.style](Web-API-HTMLElement-style--e3fa4f3b49.md).
    Setting this attribute changes the inline style.
    If you want a text representation of a computed declaration block, you can get it with `JSON.stringify()`.
- [CSSStyleDeclaration.length](https://developer.mozilla.org/en-US/docs/Web/API/CSSStyleDeclaration/length) *[read-only]*
  - : The number of properties.
    See the [item()](https://developer.mozilla.org/en-US/docs/Web/API/CSSStyleDeclaration/item) method below.
- [CSSStyleDeclaration.parentRule](https://developer.mozilla.org/en-US/docs/Web/API/CSSStyleDeclaration/parentRule) *[read-only]*
  - : The containing [CSSRule](Web-API-CSSRule--b0ce4dbfc0.md).

### CSS Properties

- [CSSStyleDeclaration.cssFloat](https://developer.mozilla.org/en-US/docs/Web/API/CSSStyleDeclaration/cssFloat) *[deprecated]*
  - : Special alias for the [float](../web-css/Web-CSS-Reference-Properties-float--aff2662e61.md) CSS property.
- `CSSStyleDeclaration` named properties
  - : Dashed and camel-cased attributes for all supported CSS properties.

## Instance methods

- [CSSStyleDeclaration.getPropertyPriority()](https://developer.mozilla.org/en-US/docs/Web/API/CSSStyleDeclaration/getPropertyPriority)
  - : Returns the optional priority, "important".
- [CSSStyleDeclaration.getPropertyValue()](Web-API-CSSStyleDeclaration-getPropertyValue--32d30748a0.md)
  - : Returns the property value given a property name.
- [CSSStyleDeclaration.item()](https://developer.mozilla.org/en-US/docs/Web/API/CSSStyleDeclaration/item)
  - : Returns a CSS property name by its index, or the empty string if the index is out-of-bounds.
- [CSSStyleDeclaration.removeProperty()](https://developer.mozilla.org/en-US/docs/Web/API/CSSStyleDeclaration/removeProperty)
  - : Removes a property from the CSS declaration block.
- [CSSStyleDeclaration.setProperty()](Web-API-CSSStyleDeclaration-setProperty--a73b22047e.md)
  - : Modifies an existing CSS property or creates a new CSS property in the declaration block.
- [CSSStyleDeclaration.getPropertyCSSValue()](https://developer.mozilla.org/en-US/docs/Web/API/CSSStyleDeclaration/getPropertyCSSValue) *[deprecated]* [Upstream template: non-standard_inline]
  - : **Only supported via getComputedStyle in Firefox.** Returns the property value as a [CSSPrimitiveValue](https://developer.mozilla.org/en-US/docs/Web/API/CSSPrimitiveValue) or `null` for [shorthand properties](../web-css/Web-CSS-Guides-Cascade-Shorthand_properties--25222d9387.md).

## Example

```js
const styleObj = document.styleSheets[0].cssRules[0].style;
console.log(styleObj.cssText);

for (let i = styleObj.length; i--;) {
  const nameString = styleObj[i];
  styleObj.removeProperty(nameString);
}

console.log(styleObj.cssText);
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/CSSStyleDeclaration)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/CSSStyleDeclaration)
