---
title: 'MDN — ElementInternals: ariaDetailsElements property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/ElementInternals/ariaDetailsElements
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 0b26b3dad134e261837a49e332db2eb9f5d2c4925fc76c94e6aab1c8f6b5dc13
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 317
---

# MDN — ElementInternals: ariaDetailsElements property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Attribute reflection](Web-API-Document_Object_Model-Reflected_attributes--062df0b9a3.md) · [Element: ariaDetailsElements property](Web-API-Element-ariaDetailsElements--cca143aa51.md) · [ElementInternals](Web-API-ElementInternals--16e3c71127.md) · [ElementInternals: ariaDescribedByElements property](Web-API-ElementInternals-ariaDescribedByElements--8ed319e5c9.md) · [HTMLElement](Web-API-HTMLElement--e83df8ee38.md) · [ARIA: aria-details attribute](../web-accessibility/Web-Accessibility-ARIA-Reference-Attributes-aria-details--57f78f3e94.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/ElementInternals/ariaDetailsElements) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/elementinternals/ariadetailselements/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/elementinternals/ariadetailselements/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.ElementInternals.ariaDetailsElements`

## Reference text

The **`ariaDetailsElements`** property of the [ElementInternals](Web-API-ElementInternals--16e3c71127.md) interface is an array containing the element (or elements) that provide an accessible details for the element it is applied to.
The accessible details are similar to the accessible description (see [ariaDescribedByElements](Web-API-ElementInternals-ariaDescribedByElements--8ed319e5c9.md)), but provides more verbose information.

The [`aria-details`](../web-accessibility/Web-Accessibility-ARIA-Reference-Attributes-aria-details--57f78f3e94.md) topic contains additional information about how the attribute and property should be used.

## Value

An array of subclasses of [HTMLElement](Web-API-HTMLElement--e83df8ee38.md).
The inner text of these elements can be joined with spaces to get the accessible details.

When read, the returned array is a static and read-only.
When written, the assigned array is copied: subsequent changes to the array do not affect the value of the property.

## Description

The property is a flexible alternative to using the [`aria-details`](../web-accessibility/Web-Accessibility-ARIA-Reference-Attributes-aria-details--57f78f3e94.md) attribute to set the accessible details information.
Unlike `aria-details`, the elements assigned to this property do not have to have an [`id`](../web-html/Web-HTML-Reference-Global_attributes-id--d3003a89cd.md) attribute.

The property reflects the element's [`aria-details`](../web-accessibility/Web-Accessibility-ARIA-Reference-Attributes-aria-details--57f78f3e94.md) attribute when it is defined, but only for listed reference `id` values that match valid in-scope elements.
If the property is set, then the corresponding attribute is cleared.
For more information about reflected element references and scope see [Reflected element references](Web-API-Document_Object_Model-Reflected_attributes--062df0b9a3.md) in the _Reflected attributes_ guide.

## Examples

The examples in the following documents are relevant:

- [Element.ariaDetailsElements](Web-API-Element-ariaDetailsElements--cca143aa51.md) is the DOM equivalent of this property.
  It is used in the same way, but within the DOM instead of a shadow DOM and/or custom element.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/ElementInternals/ariaDetailsElements)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/ElementInternals/ariaDetailsElements)

## See also

- [`aria-details`](../web-accessibility/Web-Accessibility-ARIA-Reference-Attributes-aria-details--57f78f3e94.md) attribute
- [Element.ariaDetailsElements](Web-API-Element-ariaDetailsElements--cca143aa51.md)
- [Reflected element references](Web-API-Document_Object_Model-Reflected_attributes--062df0b9a3.md) in the _Attribute reflection_ guide.
