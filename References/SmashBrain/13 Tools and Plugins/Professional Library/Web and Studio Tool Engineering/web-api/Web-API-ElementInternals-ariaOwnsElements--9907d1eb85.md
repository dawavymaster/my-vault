---
title: 'MDN — ElementInternals: ariaOwnsElements property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/ElementInternals/ariaOwnsElements
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 53d5cd775628b249f86f3ad9739de502ebac537cddc60e98b3e6bd0bbb56dc66
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 320
---

# MDN — ElementInternals: ariaOwnsElements property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Attribute reflection](Web-API-Document_Object_Model-Reflected_attributes--062df0b9a3.md) · [Element: ariaOwnsElements property](Web-API-Element-ariaOwnsElements--ca57c353e1.md) · [ElementInternals](Web-API-ElementInternals--16e3c71127.md) · [HTMLElement](Web-API-HTMLElement--e83df8ee38.md) · [ARIA: aria-owns attribute](../web-accessibility/Web-Accessibility-ARIA-Reference-Attributes-aria-owns--de5d1c397a.md) · [`id` HTML global attribute](../web-html/Web-HTML-Reference-Global_attributes-id--d3003a89cd.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/ElementInternals/ariaOwnsElements) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/elementinternals/ariaownselements/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/elementinternals/ariaownselements/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.ElementInternals.ariaOwnsElements`

## Reference text

The **`ariaOwnsElements`** property of the [ElementInternals](Web-API-ElementInternals--16e3c71127.md) interface is an array containing the element (or elements) that define a visual, functional, or contextual relationship between a parent element that it is applied to, and its child elements.
This is used when the shadow DOM hierarchy cannot be used to represent the relationship, and it would not otherwise be available to assistive technology,

The [`aria-owns`](../web-accessibility/Web-Accessibility-ARIA-Reference-Attributes-aria-owns--de5d1c397a.md) topic contains additional information about how the attribute and property should be used.

## Value

An array of subclasses of [HTMLElement](Web-API-HTMLElement--e83df8ee38.md).

When read, the returned array is a static and read-only.
When written, the assigned array is copied: subsequent changes to the array do not affect the value of the property.

## Description

The property is a flexible alternative to using the [`aria-owns`](../web-accessibility/Web-Accessibility-ARIA-Reference-Attributes-aria-owns--de5d1c397a.md) attribute to indicate ownership of an element.
Unlike `aria-owns`, the elements assigned to this property do not have to have an [`id`](../web-html/Web-HTML-Reference-Global_attributes-id--d3003a89cd.md) attribute.

The property reflects the element's [`aria-owns`](../web-accessibility/Web-Accessibility-ARIA-Reference-Attributes-aria-owns--de5d1c397a.md) attribute when it is defined, but only for listed reference `id` values that match valid in-scope elements.
If the property is set, then the corresponding attribute is cleared.
For more information about reflected element references and scope see [Reflected element references](Web-API-Document_Object_Model-Reflected_attributes--062df0b9a3.md) in the _Reflected attributes_ guide.

## Examples

The examples in the following documents are relevant:

- [Element.ariaOwnsElements](Web-API-Element-ariaOwnsElements--ca57c353e1.md) is the DOM equivalent of this property.
  It is used in the same way, but within the DOM instead of a shadow DOM and/or custom element.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/ElementInternals/ariaOwnsElements)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/ElementInternals/ariaOwnsElements)

## See also

- [`aria-owns`](../web-accessibility/Web-Accessibility-ARIA-Reference-Attributes-aria-owns--de5d1c397a.md) attribute
- [Element.ariaOwnsElements](Web-API-Element-ariaOwnsElements--ca57c353e1.md)
- [Reflected element references](Web-API-Document_Object_Model-Reflected_attributes--062df0b9a3.md) in the _Attribute reflection_ guide.
