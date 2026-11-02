---
title: MDN — CSS Declaration Block
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/CSS_Object_Model/CSS_Declaration_Block
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 55365f4c1c9ebd5f80ece69ade9eb4e018b25fb79e7afe5c6221ac2f4f67576f
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 197
---

# MDN — CSS Declaration Block

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSSRule](Web-API-CSSRule--b0ce4dbfc0.md) · [CSSStyleDeclaration](Web-API-CSSStyleDeclaration--15c4761d27.md) · [CSSStyleRule: style property](Web-API-CSSStyleRule-style--59004613b7.md) · [CSS Object Model (CSSOM)](Web-API-CSS_Object_Model--bfdc281145.md) · [Element](Web-API-Element--269bf6482f.md) · [`<h1>–<h6>` HTML section heading elements](../web-html/Web-HTML-Reference-Elements-Heading_Elements--6534e8f235.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/CSS_Object_Model/CSS_Declaration_Block) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/css_object_model/css_declaration_block/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/css_object_model/css_declaration_block/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `guide`
- spec-urls: `https://drafts.csswg.org/cssom/#css-declaration-blocks`

## Reference text

[MDN DefaultAPISidebar — CSSOM](https://developer.mozilla.org/en-US/docs/Web/API/CSS_Object_Model/CSS_Declaration_Block)

A **CSS declaration block** is an ordered collection of CSS properties and values. It is represented in the DOM as a [CSSStyleDeclaration](Web-API-CSSStyleDeclaration--15c4761d27.md).

Each property and value pairing is known as a [CSS declaration](https://developer.mozilla.org/en-US/docs/Web/API/CSS_Object_Model/CSS_Declaration). The CSS declaration block has the following associated properties:

- computed flag
  - : Set if the [CSSStyleDeclaration](Web-API-CSSStyleDeclaration--15c4761d27.md) object is a computed rather than specified style. Unset by default.
- declarations
  - : The [CSS declarations](https://developer.mozilla.org/en-US/docs/Web/API/CSS_Object_Model/CSS_Declaration) associated with this object.
- parent CSS rule
  - : The [CSSRule](Web-API-CSSRule--b0ce4dbfc0.md) that the CSS declaration block is associated with, otherwise null.
- owner node
  - : The [element](Web-API-Element--269bf6482f.md) that the CSS declaration block is associated with, otherwise null.
- updating flag
  - : Set when the CSS declaration block is updating the owner node's [`style`](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Global_attributes/style) attribute.

When a [CSSStyleDeclaration](Web-API-CSSStyleDeclaration--15c4761d27.md) is returned by a [CSS Object Model (CSSOM)](Web-API-CSS_Object_Model--bfdc281145.md) interface these properties are set to appropriate values as defined by the specification.

## Basic example

The following example shows a CSS rule with a declaration block for the [h1](../web-html/Web-HTML-Reference-Elements-Heading_Elements--6534e8f235.md) element. The CSS declaration block is the lines between the curly braces.

```css
h1 {
  margin: 0 auto;
  font-family: "Helvetica Neue", "Arial", sans-serif;
  font-style: italic;
  color: rebeccapurple;
}
```

We can return a [CSSStyleDeclaration](Web-API-CSSStyleDeclaration--15c4761d27.md) representing this CSS declaration block using [CSSStyleRule.style](Web-API-CSSStyleRule-style--59004613b7.md).

```js
let myRules = document.styleSheets[0].cssRules;
let rule = myRules[0]; // a CSSStyleRule
console.log(rule.style); // a CSSStyleDeclaration object
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/CSS_Object_Model/CSS_Declaration_Block)
