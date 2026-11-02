---
title: MDN — CSS syntax
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Syntax
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 391140a5750bc05f12fa8e028536cda4c1713d21a59e5a708039bcf9c042e8a9
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 569
---

# MDN — CSS syntax

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Parse](../glossary/Glossary-Parse--f9d910a246.md) · [What is CSS?](../learn_web_development/Learn_web_development-Core-Styling_basics-What_is_CSS--e240e22020.md) · [CSSStyleSheet: insertRule() method](../web-api/Web-API-CSSStyleSheet-insertRule--34e1738300.md) · [CSSStyleSheet: replace() method](../web-api/Web-API-CSSStyleSheet-replace--2ca7ad05de.md) · [CSS Object Model (CSSOM)](../web-api/Web-API-CSS_Object_Model--bfdc281145.md) · [CSS Declaration Block](../web-api/Web-API-CSS_Object_Model-CSS_Declaration_Block--e21c48512d.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Syntax) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/guides/syntax/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/guides/syntax/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-module`
- spec-urls: `https://drafts.csswg.org/css-syntax`

## Reference text

The **CSS syntax** module describes, in general terms, the structure and syntax of cascading stylesheets, or CSS. It defines CSS as the language for describing the rendering of structured documents (such as HTML and XML), on the web and elsewhere.

This module doesn't define any properties, [data types](Web-CSS-Reference-Values-Data_types--2bc94b08f9.md), [functions](Web-CSS-Reference-Values-Functions--3a99218b28.md), or [at-rules](Web-CSS-Guides-Syntax-At-rules--2742f2b06e.md). Rather, it elaborates on how all of these features should be defined and how user agents should parse CSS.

## Reference

### At-rules and descriptors

- none

> [!NOTE]
> The module explicitly states that [@charset](Web-CSS-Reference-At-rules--charset--0f36d83046.md) is not an actual at-rule, but rather an unrecognized legacy rule that should be omitted when a stylesheet is grammar-checked. The only valid `@charset` usage is at the very beginning of a stylesheet, where it is interpreted as a special byte sequence stripped before processing the content.

### Key concepts

- [At-rules](Web-CSS-Guides-Syntax-At-rules--2742f2b06e.md)
- [character escaping](Web-CSS-Reference-Values-custom-ident--632ccc44ab.md)
- [CSS comments](Web-CSS-Guides-Syntax-Comments--cdec8e075c.md)
- [CSS declaration](https://developer.mozilla.org/en-US/docs/Web/API/CSS_Object_Model/CSS_Declaration)
- [CSS declaration block](../web-api/Web-API-CSS_Object_Model-CSS_Declaration_Block--e21c48512d.md)
- [CSS function](Web-CSS-Reference-Values-Functions--3a99218b28.md)
- [Invalid](Web-CSS-Guides-Syntax-Error_handling--fdbab564ee.md)
- [Style rule](https://developer.mozilla.org/en-US/docs/Web/API/CSSStyleRule)

### Glossary terms

- [CSS descriptor](https://developer.mozilla.org/en-US/docs/Glossary/CSS%20descriptor)
- [Parse](../glossary/Glossary-Parse--f9d910a246.md)
- [Style sheet](https://developer.mozilla.org/en-US/docs/Glossary/Style%20sheet)
- [Whitespace](https://developer.mozilla.org/en-US/docs/Glossary/Whitespace)

## Guides

- [Introduction to CSS syntax: declarations, rulesets, and statements](Web-CSS-Guides-Syntax-Introduction--bff64a3652.md)
  - : Explains the overall CSS syntax and how declarations, declaration blocks, rulesets, and statements form the style rules.

- [Value definition syntax](Web-CSS-Guides-Values_and_units-Value_definition_syntax--a8a021cc13.md)
  - : Explains the formal grammar for defining valid values for CSS properties and functions, along with semantic constraints. A guide for understanding CSS component value types, combinators, and multipliers.

- [CSS error handling](Web-CSS-Guides-Syntax-Error_handling--fdbab564ee.md)
  - : Overview of how browsers handle invalid CSS.

- [Learn CSS first steps: CSS syntax](../learn_web_development/Learn_web_development-Core-Styling_basics-What_is_CSS--e240e22020.md)
  - : Introductory guide to CSS, including an introduction to CSS syntax.

## Related concepts

[CSS selectors](Web-CSS-Guides-Selectors--7e03e72fb3.md) module:

- [CSS specificity](Web-CSS-Guides-Cascade-Specificity--2b981d7af4.md)

[CSS cascading and inheritance](Web-CSS-Guides-Cascade--6872787679.md) module:

- [@import](Web-CSS-Reference-At-rules--import--95293e565f.md) at-rule
- [important](Web-CSS-Reference-Values-important--6b6df3ee0b.md) flag
- [Initial values](Web-CSS-Guides-Cascade-Property_value_processing--f9a4ec6dc3.md)
- [Computed values](Web-CSS-Guides-Cascade-Property_value_processing--f9a4ec6dc3.md)
- [Used values](Web-CSS-Guides-Cascade-Property_value_processing--f9a4ec6dc3.md)
- [Actual values](Web-CSS-Guides-Cascade-Property_value_processing--f9a4ec6dc3.md)
- [CSS inheritance](Web-CSS-Guides-Cascade-Inheritance--9f998281b2.md)
- [CSS property](https://developer.mozilla.org/en-US/docs/Glossary/Property/CSS)

[CSS custom properties for cascading variables](Web-CSS-Guides-Cascading_variables--d0a7c59b54.md) module:

- [custom property (`--*`)](Web-CSS-Reference-Properties--bc5a3da729.md)
- [var](Web-CSS-Reference-Values-var--5d74ca948d.md) function

[CSS conditional rules](Web-CSS-Guides-Conditional_rules--99d1fddca4.md) module:

- [@media](Web-CSS-Reference-At-rules--media--680d5f3b8d.md) at-rule
- [@supports](Web-CSS-Reference-At-rules--supports--839e2c398e.md) at-rule

[CSS Object Model (CSSOM)](../web-api/Web-API-CSS_Object_Model--bfdc281145.md) API:

- [cssText](https://developer.mozilla.org/en-US/docs/Web/API/CSSValue/cssText) property
- [insertRule(rule)](../web-api/Web-API-CSSStyleSheet-insertRule--34e1738300.md) method
- [replace(text)](../web-api/Web-API-CSSStyleSheet-replace--2ca7ad05de.md) method

[WHATWG](https://developer.mozilla.org/en-US/docs/Glossary/WHATWG) specification:

- [style](../web-html/Web-HTML-Reference-Elements-style--95c6887f65.md) element
- [link](../web-html/Web-HTML-Reference-Elements-link--3d96bb0983.md) element
- [`class`](../web-html/Web-HTML-Reference-Global_attributes-class--f803e7f4f8.md) attribute
- [`rel`](../web-html/Web-HTML-Reference-Attributes-rel--a25936ab9e.md) attribute

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Syntax)

## See also

- [CSS at-rule functions](Web-CSS-Reference-At-rules-At-rule_functions--d007570d32.md)
- [CSS selectors](Web-CSS-Guides-Selectors--7e03e72fb3.md) module
- [CSS values and units](Web-CSS-Guides-Values_and_units--907911575e.md) module
