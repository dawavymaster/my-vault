---
title: 'MDN — ARIA: aria-flowto attribute'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Attributes/aria-flowto
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 0113175edc80cf0a1d37871db6b6a2060cb9b2037ee32829445697b56810dc37
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 479
---

# MDN — ARIA: aria-flowto attribute

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Attribute reflection](../web-api/Web-API-Document_Object_Model-Reflected_attributes--062df0b9a3.md) · [Element](../web-api/Web-API-Element--269bf6482f.md) · [Element: ariaFlowToElements property](../web-api/Web-API-Element-ariaFlowToElements--e09c7e9e12.md) · [ElementInternals: ariaFlowToElements property](../web-api/Web-API-ElementInternals-ariaFlowToElements--8fd367d19a.md) · [Operable](Web-Accessibility-Guides-Understanding_WCAG-Operable--458c657409.md) · [`order` CSS property](../web-css/Web-CSS-Reference-Properties-order--b618d756a5.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Attributes/aria-flowto) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/accessibility/aria/reference/attributes/aria-flowto/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/accessibility/aria/reference/attributes/aria-flowto/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `aria-attribute`
- spec-urls: `https://w3c.github.io/aria/#aria-flowto`

## Reference text

The global `aria-flowto` attribute identifies the next element (or elements) in an alternate reading order of content. This allows assistive technology to override the general default of reading in document source order at the user's discretion.

## Description

Web pages should be sequentially navigable. For this reason, developers are dissuaded from using the global [tabindex](../web-html/Web-HTML-Reference-Global_attributes-tabindex--fee3aa52d1.md) attribute which can change tab order and the CSS [order](../web-css/Web-CSS-Reference-Properties-order--b618d756a5.md) property, which can change visual order from the DOM order. However, in rare circumstances a reading path different from the source order is required. For such cases, the `aria-flowto` attribute can make the content more accessible for users of assistive technologies.

The global `aria-flowto` attribute lets the author indicate to assistive technology users which element or elements might want to be focused on next, providing an alternate reading order to the source order. This allows assistive technology to read a document in an order other than the default document source reading order.

When `aria-flowto` has a single [id](../web-html/Web-HTML-Reference-Global_attributes-id--d3003a89cd.md) reference, it allows assistive technologies to, at the user's request, go to the element targeted via that `id` instead of reading the document in the order of the DOM. When the `aria-flowto` value uses a space separated list of multiple `id` references, assistive technology can provide the user with a list of path choices, with each `id` referenced being a choice. The path choice names are determined by the accessible name of each target element of the `aria-flowto` attribute.

> [!NOTE]
> Setting `aria-flowto` does not impact the content's tab order. It only provides users the option to follow a content path that doesn't match the DOM order when using tech that supports this attribute.

## Values

- `id`
  - : The `id` of the next element in the alternate reading order.
- `id` list
  - : Space separated list of values referencing the `id` values of elements the user may want to go to next in the alternate reading order of content.

## Associated interfaces

- [Element.ariaFlowToElements](../web-api/Web-API-Element-ariaFlowToElements--e09c7e9e12.md)
  - : The `ariaFlowToElements` property is part of each element's interface.
    Its value is an array of instances of subclasses of [Element](../web-api/Web-API-Element--269bf6482f.md) that reflect the `id` references in the `aria-flowto` attribute ([with some caveats](../web-api/Web-API-Document_Object_Model-Reflected_attributes--062df0b9a3.md)).
- [ElementInternals.ariaFlowToElements](../web-api/Web-API-ElementInternals-ariaFlowToElements--8fd367d19a.md)
  - : The `ariaFlowToElements` property is part of each custom element's interface.
    Its value is an array of instances of subclasses of [Element](../web-api/Web-API-Element--269bf6482f.md) that reflect the `id` references in the `aria-flowto` attribute ([with some caveats](../web-api/Web-API-Document_Object_Model-Reflected_attributes--062df0b9a3.md)).

## Associated roles

Used in **ALL** roles.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Attributes/aria-flowto)

## See also

- HTML [id](../web-html/Web-HTML-Reference-Global_attributes-id--d3003a89cd.md) attribute
- HTML [tabindex](../web-html/Web-HTML-Reference-Global_attributes-tabindex--fee3aa52d1.md) attribute
- CSS [order](../web-css/Web-CSS-Reference-Properties-order--b618d756a5.md) property
- [WCAG: source order](Web-Accessibility-Guides-Understanding_WCAG-Operable--458c657409.md)
- [Using aria-flowto](https://www.w3.org/WAI/GL/wiki/Using_aria-flowto) - W3 Wiki
