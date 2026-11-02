---
title: MDN — CSS scoping
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Scoping
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 5f41b6a8173b30509c63815c9abdb4ae1e830606f4cd8592947435baa750093c
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 498
---

# MDN — CSS scoping

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CustomElementRegistry](../web-api/Web-API-CustomElementRegistry--9b36c8b90f.md) · [Element](../web-api/Web-API-Element--269bf6482f.md) · [Element: assignedSlot property](../web-api/Web-API-Element-assignedSlot--d8dc5e4e7c.md) · [Element: attachShadow() method](../web-api/Web-API-Element-attachShadow--bf9aad782b.md) · [Element: slot property](../web-api/Web-API-Element-slot--1ead5e3c51.md) · [HTMLSlotElement](../web-api/Web-API-HTMLSlotElement--1cfefa2487.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Scoping) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/guides/scoping/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/guides/scoping/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-module`
- spec-urls: `https://drafts.csswg.org/css-scoping/`

## Reference text

The **CSS scoping** module defines the CSS scoping and encapsulation mechanisms, focusing on the [Shadow DOM](../web-api/Web-API-Web_components-Using_shadow_DOM--cde695e6be.md) [scoping](https://css.oddbird.net/scope/) mechanism.

CSS styles are either global in scope or scoped to a [shadow tree](https://developer.mozilla.org/en-US/docs/Glossary/shadow%20tree). Globally scoped styles apply to all the elements in the node tree that match the selector, including custom elements in that tree, but not to the shadow trees composing each custom element. Selectors and their associated style definitions don't bleed between scopes.

Within the CSS of a shadow tree, selectors don't select elements outside the tree, either in the global scope or in other shadow trees. Each custom element has its own shadow tree, which contains all the components that make up the custom element (but not the custom element, or "host", itself).

Sometimes it's useful to be able to style a host from inside the shadow tree context. The CSS scoping module makes this possible by defining selectors that:

- Enable a shadow tree to style its host.
- Enable external CSS to style elements within a shadow DOM (but only if the associated custom element is set up to accept external styles).

## Reference

### Selectors

- [:host](Web-CSS-Reference-Selectors--host--38d10f8446.md)
- [:host()](Web-CSS-Reference-Selectors--host--38d10f8446.md)
- [:host-context()](https://developer.mozilla.org/en-US/docs/Web/CSS/:host-context)
- [::slotted](Web-CSS-Reference-Selectors--slotted--f44f75f69b.md)

## Guides

- [Web components](../web-api/Web-API-Web_components--580fd5e452.md)
  - : An introduction to the different technologies used to create reusable web components — custom elements whose functionality is encapsulated away from the rest of your code.

- [Using shadow DOM](../web-api/Web-API-Web_components-Using_shadow_DOM--cde695e6be.md)
  - : Shadow DOM fundamentals, including attaching a shadow DOM to an element, adding to the shadow DOM tree, and styling.

- [Using templates and slots](../web-api/Web-API-Web_components-Using_templates_and_slots--35b78cee69.md)
  - : Defining reusable HTML structure using [template](../web-html/Web-HTML-Reference-Elements-template--d459404402.md) and [slot](../web-html/Web-HTML-Reference-Elements-slot--1bd9bf8307.md) elements, and using that structure inside web components.

- [Using custom elements](../web-api/Web-API-Web_components-Using_custom_elements--210be53cd4.md)
  - : Introduction to the Custom Elements API, the JavaScript API used to create custom elements that encapsulate functionality.

## Related concepts

- CSS [:defined](Web-CSS-Reference-Selectors--defined--f1e6003e52.md) pseudo-class
- CSS [::part](Web-CSS-Reference-Selectors--part--625ff4ec86.md) pseudo-element

- HTML [template](../web-html/Web-HTML-Reference-Elements-template--d459404402.md) element
- HTML [slot](../web-html/Web-HTML-Reference-Elements-slot--1bd9bf8307.md) element
- HTML [`slot`](../web-html/Web-HTML-Reference-Global_attributes-slot--957543d162.md) attribute

- [Shadow tree](https://developer.mozilla.org/en-US/docs/Glossary/Shadow%20tree) glossary term
- [DOM](https://developer.mozilla.org/en-US/docs/Glossary/DOM) glossary term
- [Compound selector](Web-CSS-Guides-Selectors-Selector_structure--812e621b00.md) term
- [Selector list](Web-CSS-Reference-Selectors-Selector_list--074a40ebe6.md) term

- [Web components](../web-api/Web-API-Web_components--580fd5e452.md) interfaces, properties, and methods
  - [CustomElementRegistry](../web-api/Web-API-CustomElementRegistry--9b36c8b90f.md) interface
  - [Element](../web-api/Web-API-Element--269bf6482f.md) API
    - [Element.slot](../web-api/Web-API-Element-slot--1ead5e3c51.md) property
    - [Element.assignedSlot](../web-api/Web-API-Element-assignedSlot--d8dc5e4e7c.md) property
    - [Element.attachShadow()](../web-api/Web-API-Element-attachShadow--bf9aad782b.md) method
  - [HTMLSlotElement](../web-api/Web-API-HTMLSlotElement--1cfefa2487.md) interface
  - [HTMLTemplateElement](../web-api/Web-API-HTMLTemplateElement--b44ba541ea.md) interface
  - [ShadowRoot](../web-api/Web-API-ShadowRoot--5907a1a93f.md) interface

> [!NOTE]
> Despite the name, the [:scope](Web-CSS-Reference-Selectors--scope--3142de7e72.md) pseudo-class, which represents elements that are a reference point (or scope) for selectors to match against, is defined in the [Selectors](Web-CSS-Guides-Selectors--7e03e72fb3.md) module. It is otherwise unrelated to the CSS scoping module, which is focused on scoping as it pertains to the Shadow DOM scoping mechanism.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Scoping)

## See also

- [CSS selectors](Web-CSS-Guides-Selectors--7e03e72fb3.md) module
- [CSS pseudo elements](Web-CSS-Guides-Pseudo-elements--65c0340b34.md) module
- [CSS namespaces](Web-CSS-Guides-Namespaces--e14b4fa6cf.md) module
- [CSS shadow-parts](Web-CSS-Guides-Shadow_parts--d695c26759.md) module
- [Template, slot, and shadow](https://web.dev/learn/html/template/) on web.dev (2023)
- [Custom element best practices](https://web.dev/articles/custom-elements-best-practices) on web.dev (2019)
