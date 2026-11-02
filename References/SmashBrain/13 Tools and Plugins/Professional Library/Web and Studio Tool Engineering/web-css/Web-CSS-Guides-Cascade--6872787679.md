---
title: MDN — CSS cascading and inheritance
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Cascade
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: a219177f80274efcba2f5d1edb66c4cfb8e5b6bae3c5ff99c837054665e5bd0d
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 588
---

# MDN — CSS cascading and inheritance

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Cascade layers](../learn_web_development/Learn_web_development-Core-Styling_basics-Cascade_layers--8c9c6a1a87.md) · [Handling conflicts](../learn_web_development/Learn_web_development-Core-Styling_basics-Handling_conflicts--9c6edff36c.md) · [CSSRule](../web-api/Web-API-CSSRule--b0ce4dbfc0.md) · [Inheritance](Web-CSS-Guides-Cascade-Inheritance--9f998281b2.md) · [Introduction to the CSS cascade](Web-CSS-Guides-Cascade-Introduction--7e4399a250.md) · [CSS property value processing](Web-CSS-Guides-Cascade-Property_value_processing--f9a4ec6dc3.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Cascade) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/guides/cascade/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/guides/cascade/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-module`
- spec-urls: `['https://drafts.csswg.org/css-cascade/', 'https://drafts.csswg.org/css-cascade-5/', 'https://drafts.csswg.org/css-cascade-6/']`

## Reference text

The **CSS cascading and inheritance** module defines the rules for assigning values to properties by way of cascading and inheritance. This module specifies the rules for finding the specified value for all properties on all elements.

One of the fundamental design principles of CSS is cascading of rules. It allows several style sheets to influence the presentation of a document. CSS property-value declarations define how a document is rendered. Multiple declarations may set different values for the same element and property combination, but only one value can be applied to any CSS property. The CSS cascade module defines how these conflicts are resolved.

The opposite also occurs. Sometimes there are no declarations defining the value of a property. The CSS cascade module defines how these missing values should be set via inheritance or from the property's initial value.

> [!NOTE]
> The rules for finding the specified values in the page context and its margin boxes are described in the [CSS page module](Web-CSS-Guides-Paged_media--7933629505.md).

## Reference

### Properties

- [all](Web-CSS-Reference-Properties-all--368d1e3bb1.md)

### At-rules and descriptors

- [@import](Web-CSS-Reference-At-rules--import--95293e565f.md)
- [@layer](Web-CSS-Reference-At-rules--layer--f3dc42e736.md)

### Keywords

- [initial](Web-CSS-Reference-Values-initial--d348bd4396.md)
- [inherit](Web-CSS-Reference-Values-inherit--3446314b8e.md)
- [revert](Web-CSS-Reference-Values-revert--2246e4698c.md)
- [revert-layer](Web-CSS-Reference-Values-revert-layer--11c6f5ff4b.md)
- [unset](Web-CSS-Reference-Values-unset--e193069961.md)
- [!important](Web-CSS-Reference-Values-important--6b6df3ee0b.md) flag

### Interfaces

- [CSSLayerBlockRule](https://developer.mozilla.org/en-US/docs/Web/API/CSSLayerBlockRule)
- [CSSGroupingRule](https://developer.mozilla.org/en-US/docs/Web/API/CSSGroupingRule)
- [CSSLayerStatementRule](https://developer.mozilla.org/en-US/docs/Web/API/CSSLayerStatementRule)
- [CSSRule](../web-api/Web-API-CSSRule--b0ce4dbfc0.md)

### Glossary terms and definitions

- [Actual value](Web-CSS-Guides-Cascade-Property_value_processing--f9a4ec6dc3.md)
- [Anonymous layer](../learn_web_development/Learn_web_development-Core-Styling_basics-Cascade_layers--8c9c6a1a87.md)
- [Author origin](Web-CSS-Guides-Cascade-Introduction--7e4399a250.md)
- [Cascade](Web-CSS-Guides-Cascade-Introduction--7e4399a250.md)
- [Computed value](Web-CSS-Guides-Cascade-Property_value_processing--f9a4ec6dc3.md)
- [Initial value](Web-CSS-Guides-Cascade-Property_value_processing--f9a4ec6dc3.md)
- [Named layer](../learn_web_development/Learn_web_development-Core-Styling_basics-Cascade_layers--8c9c6a1a87.md)
- [Resolved value](Web-CSS-Guides-Cascade-Property_value_processing--f9a4ec6dc3.md)
- [Shorthand properties](Web-CSS-Guides-Cascade-Shorthand_properties--25222d9387.md)
- [Specificity](Web-CSS-Guides-Cascade-Specificity--2b981d7af4.md)
- [Specified value](Web-CSS-Guides-Cascade-Property_value_processing--f9a4ec6dc3.md)
- [style origin](https://developer.mozilla.org/en-US/docs/Glossary/style%20origin)
- [Used value](Web-CSS-Guides-Cascade-Property_value_processing--f9a4ec6dc3.md)
- [User origin](Web-CSS-Guides-Cascade-Introduction--7e4399a250.md)
- [User-agent origin](Web-CSS-Guides-Cascade-Introduction--7e4399a250.md)

## Guides

- [Introducing the CSS Cascade](Web-CSS-Guides-Cascade-Introduction--7e4399a250.md)
  - : Guide to the cascade algorithm that defines how user agents combine property values originating from different sources.

- [CSS inheritance](Web-CSS-Guides-Cascade-Inheritance--9f998281b2.md)
  - : A guide to CSS inheritance.

- [Learn: Handling conflicts](../learn_web_development/Learn_web_development-Core-Styling_basics-Handling_conflicts--9c6edff36c.md)
  - : The most fundamental concepts of CSS — the cascade, specificity, and inheritance — which control how CSS is applied to HTML and how conflicts are resolved.

- [Learn: Cascade layers](../learn_web_development/Learn_web_development-Core-Styling_basics-Cascade_layers--8c9c6a1a87.md)
  - : Introduction to [cascade layers](Web-CSS-Reference-At-rules--layer--f3dc42e736.md), a more advanced feature that builds on the fundamental concepts of the [CSS cascade](Web-CSS-Guides-Cascade-Introduction--7e4399a250.md) and [CSS specificity](Web-CSS-Guides-Cascade-Specificity--2b981d7af4.md).

## Related concepts

- [Element-attached styles](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Global_attributes/style)
- [Inline styles and the cascade](Web-CSS-Guides-Cascade-Introduction--7e4399a250.md)
- [Conditional rules for @imports](Web-CSS-Reference-At-rules--import--95293e565f.md)
- [Value definition syntax](Web-CSS-Guides-Values_and_units-Value_definition_syntax--a8a021cc13.md)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Cascade)

## See also

- [CSS selectors module](Web-CSS-Guides-Selectors--7e03e72fb3.md)
- [CSS pseudo-elements module](Web-CSS-Guides-Pseudo-elements--65c0340b34.md)
- [CSS paged media module](Web-CSS-Guides-Paged_media--7933629505.md)
- [CSS conditional rules module](Web-CSS-Guides-Conditional_rules--99d1fddca4.md)
- [CSS nesting module](Web-CSS-Guides-Nesting--06bde183d7.md)
- [Shorthand properties](Web-CSS-Guides-Cascade-Shorthand_properties--25222d9387.md)
