---
title: MDN — CSS shadow parts
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Shadow_parts
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: ef3cf51dc04cc2b1b5ff6e8066d84597a4c78f843facad027cb96275adad3dd0
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 239
---

# MDN — CSS shadow parts

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Shadow tree](../glossary/Glossary-Shadow_tree--e6682f756e.md) · [Element: attachShadow() method](../web-api/Web-API-Element-attachShadow--bf9aad782b.md) · [Element: part property](../web-api/Web-API-Element-part--05bdf80c59.md) · [Element: shadowRoot property](../web-api/Web-API-Element-shadowRoot--b736c65181.md) · [ShadowRoot](../web-api/Web-API-ShadowRoot--5907a1a93f.md) · [Web Components](../web-api/Web-API-Web_components--580fd5e452.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Shadow_parts) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/guides/shadow_parts/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/guides/shadow_parts/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-module`
- spec-urls: `https://drafts.csswg.org/css-shadow-parts/`

## Reference text

The **CSS shadow parts** module defines the [::part()](Web-CSS-Reference-Selectors--part--625ff4ec86.md) pseudo-element that can be set on a [shadow host](../glossary/Glossary-Shadow_tree--e6682f756e.md). Using this pseudo-element, you can enable shadow hosts to expose the selected element in the shadow tree to the outside page for styling purposes.

By default, elements in a shadow tree can be styled only within their respective shadow roots. The CSS shadow parts module enables including a [`part`](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Global_attributes/part) attribute on [template](../web-html/Web-HTML-Reference-Elements-template--d459404402.md) descendants that make up the custom element, exposing the shadow tree node to external styling via the `::part()` pseudo-element.

## Reference

### Selectors

- [::part()](Web-CSS-Reference-Selectors--part--625ff4ec86.md)

### HTML attributes

- [`part`](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Global_attributes/part)
- [`exportparts`](../web-html/Web-HTML-Reference-Global_attributes-exportparts--2d868fc194.md)

### Definitions

- [Shadow tree](https://developer.mozilla.org/en-US/docs/Glossary/Shadow%20tree)

## Guides

- [CSS pseudo-elements](Web-CSS-Reference-Selectors-Pseudo-elements--4bf71bd00a.md)
  - : Alphabetical list of pseudo-elements defined by all the CSS specifications and WebVTT

- [Web components](../web-api/Web-API-Web_components--580fd5e452.md)
  - : Overview of the different APIs that enable creating reusable custom elements or web components.

## Related concepts

- HTML [template](../web-html/Web-HTML-Reference-Elements-template--d459404402.md) element
- HTML [slot](../web-html/Web-HTML-Reference-Elements-slot--1bd9bf8307.md) element
- [Element.part](../web-api/Web-API-Element-part--05bdf80c59.md) property
- [Element.shadowRoot](../web-api/Web-API-Element-shadowRoot--b736c65181.md) property
- [Element.attachShadow()](../web-api/Web-API-Element-attachShadow--bf9aad782b.md) method
- [ShadowRoot](../web-api/Web-API-ShadowRoot--5907a1a93f.md) interface
- [CSS scoping](Web-CSS-Guides-Scoping--cc160388a4.md) module
  - [:host](Web-CSS-Reference-Selectors--host--38d10f8446.md)
  - [:host()](Web-CSS-Reference-Selectors--host--38d10f8446.md)
  - [:host-context()](https://developer.mozilla.org/en-US/docs/Web/CSS/:host-context)
  - [::slotted](Web-CSS-Reference-Selectors--slotted--f44f75f69b.md)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Shadow_parts)

## See also

- [CSS pseudo elements](Web-CSS-Guides-Pseudo-elements--65c0340b34.md) module
- [CSS selectors](Web-CSS-Guides-Selectors--7e03e72fb3.md) module
- [Using shadow DOM](../web-api/Web-API-Web_components-Using_shadow_DOM--cde695e6be.md)
- [Templates: Styling outside of the current scope](https://web.dev/learn/html/template/#styling_outside_of_the_current_scope) on web.dev (2023)
