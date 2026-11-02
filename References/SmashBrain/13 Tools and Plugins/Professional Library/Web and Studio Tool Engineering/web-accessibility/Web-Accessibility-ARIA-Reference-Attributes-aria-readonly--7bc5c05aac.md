---
title: 'MDN — ARIA: aria-readonly attribute'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Attributes/aria-readonly
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 34d02ce403872dbc64be69e2f0635e5c8cd99477a04b7d8f98536d09e60606fe
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 436
---

# MDN — ARIA: aria-readonly attribute

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Element](../web-api/Web-API-Element--269bf6482f.md) · [ElementInternals](../web-api/Web-API-ElementInternals--16e3c71127.md) · [ARIA: aria-disabled attribute](Web-Accessibility-ARIA-Reference-Attributes-aria-disabled--75177f0312.md) · [ARIA: checkbox role](Web-Accessibility-ARIA-Reference-Roles-checkbox_role--e91c323527.md) · [ARIA: columnheader role](Web-Accessibility-ARIA-Reference-Roles-columnheader_role--ac4bf819f3.md) · [ARIA: combobox role](Web-Accessibility-ARIA-Reference-Roles-combobox_role--41d05d56c1.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Attributes/aria-readonly) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/accessibility/aria/reference/attributes/aria-readonly/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/accessibility/aria/reference/attributes/aria-readonly/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `aria-attribute`
- spec-urls: `https://w3c.github.io/aria/#aria-readonly`

## Reference text

The `aria-readonly` attribute indicates that the element is not editable, but is otherwise operable.

## Description

When you want to indicate that an interactive element works but is not editable, set `aria-readonly="true"`. This indicates to the user that an interactive element that would normally be focusable and copyable has been placed in a read-only (not disabled) state.

When `aria-readonly` is set to `true`, it means the user can read but not set the value of the widget. Read-only elements are still relevant to the user, so you should not prevent the user from navigating to the element or its focusable descendants or copying the value.

Examples include:

- Form elements which should not be changed.
- Row and column headers in a spreadsheet.
- The total value in a shopping cart.

If the element is unavailable for interaction, use [`aria-disabled`](Web-Accessibility-ARIA-Reference-Attributes-aria-disabled--75177f0312.md) instead.

> [!NOTE]
> When using semantic HTML form controls, if you set the `readonly` attribute, you don't need to include `aria-readonly="true"`.

> [!NOTE]
> The value of `<input type="checkbox">` cannot be edited making `readonly` not relevant. However, when creating checkboxes with `role="checkbox"` the `aria-readonly` attribute _is_ supported.

## Values

- `true`
  - : The element is readonly.
- `false` (default)
  - : The element is not readonly.

## Associated interfaces

- [Element.ariaReadOnly](https://developer.mozilla.org/en-US/docs/Web/API/Element/ariaReadOnly)
  - : The [`ariaReadOnly`](https://developer.mozilla.org/en-US/docs/Web/API/Element/ariaReadOnly) property, part of the [Element](../web-api/Web-API-Element--269bf6482f.md) interface, reflects the value of the `aria-readonly` attribute.
- [ElementInternals.ariaReadOnly](https://developer.mozilla.org/en-US/docs/Web/API/ElementInternals/ariaReadOnly)
  - : The [`ariaReadOnly`](https://developer.mozilla.org/en-US/docs/Web/API/ElementInternals/ariaReadOnly) property, part of the [ElementInternals](../web-api/Web-API-ElementInternals--16e3c71127.md) interface, reflects the value of the `aria-readonly` attribute.

## Associated roles

Used in roles:

- [`checkbox`](Web-Accessibility-ARIA-Reference-Roles-checkbox_role--e91c323527.md)
- [`combobox`](Web-Accessibility-ARIA-Reference-Roles-combobox_role--41d05d56c1.md)
- [`grid`](Web-Accessibility-ARIA-Reference-Roles-grid_role--d968c0cc6b.md)
- [`gridcell`](Web-Accessibility-ARIA-Reference-Roles-gridcell_role--9bf391e278.md)
- [`listbox`](Web-Accessibility-ARIA-Reference-Roles-listbox_role--9f68c0cd3c.md)
- [`radiogroup`](Web-Accessibility-ARIA-Reference-Roles-radiogroup_role--bfd82541fa.md)
- [`slider`](Web-Accessibility-ARIA-Reference-Roles-slider_role--cf5304adf0.md)
- [`spinbutton`](Web-Accessibility-ARIA-Reference-Roles-spinbutton_role--f1e1c4dd5c.md)
- [`textbox`](Web-Accessibility-ARIA-Reference-Roles-textbox_role--91d5c587d7.md)

Inherited into roles:

- [`columnheader`](Web-Accessibility-ARIA-Reference-Roles-columnheader_role--ac4bf819f3.md)
- [`rowheader`](Web-Accessibility-ARIA-Reference-Roles-rowheader_role--014615a001.md)
- [`searchbox`](Web-Accessibility-ARIA-Reference-Roles-searchbox_role--38a6295c9a.md)
- [`switch`](Web-Accessibility-ARIA-Reference-Roles-switch_role--8c06bf9bc3.md)
- [`treegrid`](Web-Accessibility-ARIA-Reference-Roles-treegrid_role--ef6a9d10e6.md)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Attributes/aria-readonly)

## See also

- [HTML `readonly` attribute](../web-html/Web-HTML-Reference-Attributes-readonly--0590d48c6e.md)
- [`aria-disabled`](Web-Accessibility-ARIA-Reference-Attributes-aria-disabled--75177f0312.md)
