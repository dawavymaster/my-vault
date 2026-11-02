---
title: 'MDN — ElementInternals: ariaControlsElements property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/ElementInternals/ariaControlsElements
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 297d06e7168b7cd796a49f3c88ee7cbf23637046acc4e4dc1ecca50df9d7ddc3
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 302
---

# MDN — ElementInternals: ariaControlsElements property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Attribute reflection](Web-API-Document_Object_Model-Reflected_attributes--062df0b9a3.md) · [Element: ariaControlsElements property](Web-API-Element-ariaControlsElements--080d43359d.md) · [ElementInternals](Web-API-ElementInternals--16e3c71127.md) · [HTMLElement](Web-API-HTMLElement--e83df8ee38.md) · [ARIA: aria-controls attribute](../web-accessibility/Web-Accessibility-ARIA-Reference-Attributes-aria-controls--636dad82c8.md) · [ARIA: combobox role](../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-combobox_role--41d05d56c1.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/ElementInternals/ariaControlsElements) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/elementinternals/ariacontrolselements/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/elementinternals/ariacontrolselements/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.ElementInternals.ariaControlsElements`

## Reference text

The **`ariaControlsElements`** property of the [ElementInternals](Web-API-ElementInternals--16e3c71127.md) interface is an array containing the element (or elements) that are controlled by the element it is applied to.
For example, this might be set on a [combobox](../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-combobox_role--41d05d56c1.md) to indicate the element that it pops up, or on a [`scrollbar`](../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-scrollbar_role--cf11673ee3.md) to indicate the ID of the element it controls.

The [`aria-controls`](../web-accessibility/Web-Accessibility-ARIA-Reference-Attributes-aria-controls--636dad82c8.md) topic contains additional information about how the attribute and property should be used.

## Value

An array of subclasses of [HTMLElement](Web-API-HTMLElement--e83df8ee38.md), representing the elements that are controlled by this element.

When read, the returned array is a static and read-only.
When written, the assigned array is copied: subsequent changes to the array do not affect the value of the property.

## Description

The property is a flexible alternative to using the [`aria-controls`](../web-accessibility/Web-Accessibility-ARIA-Reference-Attributes-aria-controls--636dad82c8.md) attribute to set the controlled elements.
Unlike `aria-controls`, the elements assigned to this property do not have to have an [`id`](../web-html/Web-HTML-Reference-Global_attributes-id--d3003a89cd.md) attribute.

The property reflects the [`aria-controls`](../web-accessibility/Web-Accessibility-ARIA-Reference-Attributes-aria-controls--636dad82c8.md) attribute when it is defined, but only for listed reference `id` values that match valid in-scope elements.
If the property is set, then the corresponding attribute is cleared.
For more information about reflected element references and scope see [Reflected element references](Web-API-Document_Object_Model-Reflected_attributes--062df0b9a3.md) in the _Reflected attributes_ guide.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/ElementInternals/ariaControlsElements)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/ElementInternals/ariaControlsElements)

## See also

- [`aria-controls`](../web-accessibility/Web-Accessibility-ARIA-Reference-Attributes-aria-controls--636dad82c8.md) attribute
- [Element.ariaControlsElements](Web-API-Element-ariaControlsElements--080d43359d.md)
- [Reflected element references](Web-API-Document_Object_Model-Reflected_attributes--062df0b9a3.md) in the _Attribute reflection_ guide
