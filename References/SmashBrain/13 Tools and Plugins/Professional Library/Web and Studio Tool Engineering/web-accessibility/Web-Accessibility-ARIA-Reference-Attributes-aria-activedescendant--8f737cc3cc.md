---
title: 'MDN — ARIA: aria-activedescendant attribute'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Attributes/aria-activedescendant
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: d86eaa29cb14295d5581a7ea09f9c6eb8568f581a57b988ce4e1c88aab4557e6
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 678
---

# MDN — ARIA: aria-activedescendant attribute

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Attribute reflection](../web-api/Web-API-Document_Object_Model-Reflected_attributes--062df0b9a3.md) · [Element](../web-api/Web-API-Element--269bf6482f.md) · [Element: ariaActiveDescendantElement property](../web-api/Web-API-Element-ariaActiveDescendantElement--b6debe5324.md) · [Element: ariaActiveDescendantElement property](../web-api/Web-API-ElementInternals-ariaActiveDescendantElement--bd3fdaad0d.md) · [ARIA: aria-controls attribute](Web-Accessibility-ARIA-Reference-Attributes-aria-controls--636dad82c8.md) · [ARIA: aria-owns attribute](Web-Accessibility-ARIA-Reference-Attributes-aria-owns--de5d1c397a.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Attributes/aria-activedescendant) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/accessibility/aria/reference/attributes/aria-activedescendant/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/accessibility/aria/reference/attributes/aria-activedescendant/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `aria-attribute`
- spec-urls: `https://w3c.github.io/aria/#aria-activedescendant`

## Reference text

The `aria-activedescendant` attribute identifies the currently active element when focus is on a [`composite`](Web-Accessibility-ARIA-Reference-Roles-composite_role--344a14b002.md) widget, [`combobox`](Web-Accessibility-ARIA-Reference-Roles-combobox_role--41d05d56c1.md), [`textbox`](Web-Accessibility-ARIA-Reference-Roles-textbox_role--91d5c587d7.md), [`group`](Web-Accessibility-ARIA-Reference-Roles-group_role--654355d62b.md), or [`application`](Web-Accessibility-ARIA-Reference-Roles-application_role--5ff7d5b83b.md).

## Description

The `aria-activedescendant` property provides a method of managing focus for assistive technologies on interactive elements when they contain multiple focusable descendants, such as menus, grids, and toolbars. Instead of the screen reader moving focus between owned elements, `aria-activedescendant` can be used on container elements to refer to the currently active element, informing assistive technology users of the currently active element when focused.

With `aria-activedescendant`, the browser keeps the DOM focus on the container element or on an input element that controls the container element. However, the user agent communicates desktop focus events and states to the assistive technology as if the element referenced by `aria-activedescendant` has focus.

This attribute is only relevant on elements with role of [`composite`](Web-Accessibility-ARIA-Reference-Roles-composite_role--344a14b002.md) widget, [`combobox`](Web-Accessibility-ARIA-Reference-Roles-combobox_role--41d05d56c1.md), [`textbox`](Web-Accessibility-ARIA-Reference-Roles-textbox_role--91d5c587d7.md), [`group`](Web-Accessibility-ARIA-Reference-Roles-group_role--654355d62b.md), or [`application`](Web-Accessibility-ARIA-Reference-Roles-application_role--5ff7d5b83b.md) whose `id` is referenced as the attribute value.

The attribute manages providing assistive technologies with information as to which element has focus, but doesn't actually create focus. Changing focus and managing the attributes value is done with JavaScript. In addition to managing that attribute value, make sure the currently active descendant is visible and in view (or scrolls into view) when focused.

In setting the value of `aria-activedescendant` on an element with DOM focus, ensure the value refers to an owned element—either a descendant of the element with DOM focus OR a logical descendant as indicated by the [`aria-owns`](Web-Accessibility-ARIA-Reference-Attributes-aria-owns--de5d1c397a.md) attribute.

When the element with DOM focus is a combobox, textbox, or searchbox, include [`aria-controls`](Web-Accessibility-ARIA-Reference-Attributes-aria-controls--636dad82c8.md) to refer to the element that supports `aria-activedescendant`.

The value of `aria-activedescendant` refers to an owned element of the controlled element. For example, in a combobox, focus may remain on the combobox while the value of `aria-activedescendant` on the combobox element refers to a descendant of a popup listbox that is controlled by the combobox.

> [!NOTE]
> The attribute is supported only on a few roles. For example, `dialog`s do not support `aria-activedescendant`. When a combobox opens a dialog, DOM focus moves into the dialog from the combobox as it is not referenceable with this attribute.

> [!NOTE]
> When a descendant of a `listbox`, `grid`, or `tree` popup is focused, DOM focus remains on the combobox and the combobox has `aria-activedescendant` set to a value that refers to the focused element within the popup.

## Values

- ID reference
  - : takes as its value the `id` of the currently focused element.

## Associated interfaces

- [Element.ariaActiveDescendantElement](../web-api/Web-API-Element-ariaActiveDescendantElement--b6debe5324.md)
  - : The `ariaActiveDescendantElement` property is part of each element's interface.
    Its value is an instance of a subclass of [Element](../web-api/Web-API-Element--269bf6482f.md) that reflects the `id` reference in the `aria-activedescendant` attribute ([with some caveats](../web-api/Web-API-Document_Object_Model-Reflected_attributes--062df0b9a3.md)).
- [ElementInternals.ariaActiveDescendantElement](../web-api/Web-API-ElementInternals-ariaActiveDescendantElement--bd3fdaad0d.md)
  - : The `ariaActiveDescendantElement` property is part of each custom element's interface.
    Its value is an instance of a subclass of [Element](../web-api/Web-API-Element--269bf6482f.md) that reflects the `id` reference in the `aria-activedescendant` attribute ([with some caveats](../web-api/Web-API-Document_Object_Model-Reflected_attributes--062df0b9a3.md)).

## Associated roles

Relevant only as an attribute on elements with the following roles:

- [`application`](Web-Accessibility-ARIA-Reference-Roles-application_role--5ff7d5b83b.md)
- [`combobox`](Web-Accessibility-ARIA-Reference-Roles-combobox_role--41d05d56c1.md)
- [`composite`](Web-Accessibility-ARIA-Reference-Roles-composite_role--344a14b002.md)
- [`group`](Web-Accessibility-ARIA-Reference-Roles-group_role--654355d62b.md)
- [`textbox`](Web-Accessibility-ARIA-Reference-Roles-textbox_role--91d5c587d7.md)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Attributes/aria-activedescendant)
