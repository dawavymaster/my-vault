---
title: 'MDN — ElementInternals: ariaErrorMessageElements property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/ElementInternals/ariaErrorMessageElements
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: e8b32764b754eff27928dd03716c2f5cd1c9a0f7e2596fc0736ebd758875635b
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 304
---

# MDN — ElementInternals: ariaErrorMessageElements property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Attribute reflection](Web-API-Document_Object_Model-Reflected_attributes--062df0b9a3.md) · [Element: ariaErrorMessageElements property](Web-API-Element-ariaErrorMessageElements--13b795ead9.md) · [ElementInternals](Web-API-ElementInternals--16e3c71127.md) · [HTMLElement](Web-API-HTMLElement--e83df8ee38.md) · [ARIA: aria-errormessage attribute](../web-accessibility/Web-Accessibility-ARIA-Reference-Attributes-aria-errormessage--f73e8c1eda.md) · [`id` HTML global attribute](../web-html/Web-HTML-Reference-Global_attributes-id--d3003a89cd.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/ElementInternals/ariaErrorMessageElements) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/elementinternals/ariaerrormessageelements/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/elementinternals/ariaerrormessageelements/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.ElementInternals.ariaErrorMessageElements`

## Reference text

The **`ariaErrorMessageElements`** property of the [ElementInternals](Web-API-ElementInternals--16e3c71127.md) interface is an array containing the element (or elements) that provide an error message for the element it is applied to.

The [`aria-errormessage`](../web-accessibility/Web-Accessibility-ARIA-Reference-Attributes-aria-errormessage--f73e8c1eda.md) topic contains additional information about how the attribute and property should be used.

## Value

An array of subclasses of [HTMLElement](Web-API-HTMLElement--e83df8ee38.md).
The inner text of these elements can be joined with spaces to get the error message.

When read, the returned array is a static and read-only.
When written, the assigned array is copied: subsequent changes to the array do not affect the value of the property.

## Description

The property is a flexible alternative to using the [`aria-errormessage`](../web-accessibility/Web-Accessibility-ARIA-Reference-Attributes-aria-errormessage--f73e8c1eda.md) attribute to set the error message for an element.
Unlike `aria-errormessage`, the elements assigned to this property do not have to have an [`id`](../web-html/Web-HTML-Reference-Global_attributes-id--d3003a89cd.md) attribute.

The property reflects the element's [`aria-errormessage`](../web-accessibility/Web-Accessibility-ARIA-Reference-Attributes-aria-errormessage--f73e8c1eda.md) attribute when it is defined, but only for listed reference `id` values that match valid in-scope elements.
If the property is set, then the corresponding attribute is cleared.
For more information about reflected element references and scope see [Reflected element references](Web-API-Document_Object_Model-Reflected_attributes--062df0b9a3.md) in the _Reflected attributes_ guide.

## Examples

The examples in the following documents are relevant:

- [Element.ariaErrorMessageElements](Web-API-Element-ariaErrorMessageElements--13b795ead9.md) is the DOM equivalent of this property.
  It is used in the same way, but within the DOM instead of a shadow DOM and/or custom element.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/ElementInternals/ariaErrorMessageElements)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/ElementInternals/ariaErrorMessageElements)

## See also

- [`aria-errormessage`](../web-accessibility/Web-Accessibility-ARIA-Reference-Attributes-aria-errormessage--f73e8c1eda.md) attribute
- [Element.ariaErrorMessageElements](Web-API-Element-ariaErrorMessageElements--13b795ead9.md)
- [Reflected element references](Web-API-Document_Object_Model-Reflected_attributes--062df0b9a3.md) in the _Attribute reflection_ guide.
