---
title: 'MDN — ARIA: aria-haspopup attribute'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Attributes/aria-haspopup
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 148d6a64d31c1ebc5d3061538f3adeea8639d321b6592e4b0c7a5828d34b3ceb
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 818
---

# MDN — ARIA: aria-haspopup attribute

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Element](../web-api/Web-API-Element--269bf6482f.md) · [Element: ariaHasPopup property](../web-api/Web-API-Element-ariaHasPopup--60108cde70.md) · [ElementInternals](../web-api/Web-API-ElementInternals--16e3c71127.md) · [ElementInternals: ariaHasPopup property](../web-api/Web-API-ElementInternals-ariaHasPopup--ea4cd2df2d.md) · [ARIA: aria-controls attribute](Web-Accessibility-ARIA-Reference-Attributes-aria-controls--636dad82c8.md) · [WAI-ARIA Roles](Web-Accessibility-ARIA-Reference-Roles--500ba5fb99.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Attributes/aria-haspopup) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/accessibility/aria/reference/attributes/aria-haspopup/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/accessibility/aria/reference/attributes/aria-haspopup/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `aria-attribute`
- spec-urls: `https://w3c.github.io/aria/#aria-haspopup`

## Reference text

The `aria-haspopup` attribute indicates the availability and type of interactive popup element that can be triggered by the element on which the attribute is set.

## Description

In ARIA, interactive menus, listboxes, trees, grids, and dialogs that appear on top of other content when triggered to appear are considered "popups". These popups are triggered by one or more interactive elements on the page. The availability and type of popup the interactive element will trigger should be identified with the `aria-haspopup` state.

The presence of the `aria-haspopup`, with one of six enumerated values - `menu`, `listbox`, `tree`, `grid`, `dialog`, or `true` - indicates the element can trigger a popup and what kind of popup will be displayed. In turn, the element that pops up must be of the role indicated. The value `true` is the same as `menu`. Any other value, including an empty string or other [role](Web-Accessibility-ARIA-Reference-Roles--500ba5fb99.md), is treated as if `false` were set.

A [`tooltip`](Web-Accessibility-ARIA-Reference-Roles-tooltip_role--c24ba6caf9.md) is not considered to be a popup in this context, as it is not interactive.

> [!NOTE]
> Make sure the role of the element that serves as the container for the popup content is a [`menu`](Web-Accessibility-ARIA-Reference-Roles-menu_role--536fefa13d.md), [`listbox`](Web-Accessibility-ARIA-Reference-Roles-listbox_role--9f68c0cd3c.md), [`tree`](Web-Accessibility-ARIA-Reference-Roles-tree_role--3049698292.md), [`grid`](Web-Accessibility-ARIA-Reference-Roles-grid_role--d968c0cc6b.md) or [`dialog`](Web-Accessibility-ARIA-Reference-Roles-dialog_role--2be1b387e0.md) and that the value of `aria-haspopup` matches the role of the popup container.

The `aria-haspopup` state informs assistive technology users that there is a popup and the type of popup it is, but provides no interactivity. For the popup to be keyboard accessible, make sure the element with `aria-haspopup` is focusable and can trigger the popup, that there is a keyboard mechanism for opening the popup, and that the popup element manages focus of all its descendants.

> [!NOTE]
> ARIA does not enable accessible functionality. ARIA only conveys the intended behavior of your functionality.

When creating a [`menubar`](Web-Accessibility-ARIA-Reference-Roles-menubar_role--d96f0131e4.md), a parent [`menuitem`](Web-Accessibility-ARIA-Reference-Roles-menuitem_role--dd4791cedb.md) should have `aria-haspopup="menu"` (or `true`) set. Any button that open a menu should have a role of [`button`](Web-Accessibility-ARIA-Reference-Roles-button_role--79140df411.md) or, preferably, be a [button](../web-html/Web-HTML-Reference-Elements-button--7f37a65258.md), and also have `aria-haspopup="menu"` (or `true`) set. [`Tab`](Web-Accessibility-ARIA-Reference-Roles-tab_role--aa70e529d8.md) elements with popup menus should also have `aria-haspopup="menu"` set. Note that `menubar`s should not be used to create website navigation.

> [!NOTE]
> Elements with role [`combobox`](Web-Accessibility-ARIA-Reference-Roles-combobox_role--41d05d56c1.md) have an implicit `aria-haspopup` value of `listbox`.

## Values

- `false` (default)
  - : The element does not have a popup.
- `true`
  - : The popup is a menu.
- `menu`
  - : The popup is a menu.
- `listbox`
  - : The popup is a listbox.
- `tree`
  - : The popup is a tree.
- `grid`
  - : The popup is a grid.
- `dialog`
  - : The popup is a dialog.

## Associated interfaces

- [Element.ariaHasPopup](../web-api/Web-API-Element-ariaHasPopup--60108cde70.md)
  - : The [`ariaHasPopup`](../web-api/Web-API-Element-ariaHasPopup--60108cde70.md) property, part of the [Element](../web-api/Web-API-Element--269bf6482f.md) interface, reflects the value of the `aria-haspopup` attribute, which indicates the availability and type of interactive popup element, such as menu or dialog, that can be triggered by an element.
- [ElementInternals.ariaHasPopup](../web-api/Web-API-ElementInternals-ariaHasPopup--ea4cd2df2d.md)
  - : The [`ariaHasPopup`](../web-api/Web-API-ElementInternals-ariaHasPopup--ea4cd2df2d.md) property of the [ElementInternals](../web-api/Web-API-ElementInternals--16e3c71127.md) interface reflects the value of the `aria-haspopup` attribute.

## Associated roles

Used in roles:

- [`application`](Web-Accessibility-ARIA-Reference-Roles-application_role--5ff7d5b83b.md)
- [`button`](Web-Accessibility-ARIA-Reference-Roles-button_role--79140df411.md)
- [`combobox`](Web-Accessibility-ARIA-Reference-Roles-combobox_role--41d05d56c1.md)
- [`gridcell`](Web-Accessibility-ARIA-Reference-Roles-gridcell_role--9bf391e278.md)
- [`link`](Web-Accessibility-ARIA-Reference-Roles-link_role--9278a06e16.md)
- [`menuitem`](Web-Accessibility-ARIA-Reference-Roles-menuitem_role--dd4791cedb.md)
- [`slider`](Web-Accessibility-ARIA-Reference-Roles-slider_role--cf5304adf0.md)
- [`tab`](Web-Accessibility-ARIA-Reference-Roles-tab_role--aa70e529d8.md)
- [`textbox`](Web-Accessibility-ARIA-Reference-Roles-textbox_role--91d5c587d7.md)
- [`treeitem`](Web-Accessibility-ARIA-Reference-Roles-treeitem_role--078754127f.md)

Inherited into roles:

- [`columnheader`](Web-Accessibility-ARIA-Reference-Roles-columnheader_role--ac4bf819f3.md)
- [`menuitemcheckbox`](Web-Accessibility-ARIA-Reference-Roles-menuitemcheckbox_role--07e2a85613.md)
- [`menuitemradio`](Web-Accessibility-ARIA-Reference-Roles-menuitemradio_role--40aea6c813.md)
- [`rowheader`](Web-Accessibility-ARIA-Reference-Roles-rowheader_role--014615a001.md)
- [`searchbox`](Web-Accessibility-ARIA-Reference-Roles-searchbox_role--38a6295c9a.md)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Attributes/aria-haspopup)

## See also

- [`aria-controls`](Web-Accessibility-ARIA-Reference-Attributes-aria-controls--636dad82c8.md)
- [`menu`](Web-Accessibility-ARIA-Reference-Roles-menu_role--536fefa13d.md)
- [`listbox`](Web-Accessibility-ARIA-Reference-Roles-listbox_role--9f68c0cd3c.md)
- [`tree`](Web-Accessibility-ARIA-Reference-Roles-tree_role--3049698292.md)
- [`grid`](Web-Accessibility-ARIA-Reference-Roles-grid_role--d968c0cc6b.md)
- [`dialog`](Web-Accessibility-ARIA-Reference-Roles-dialog_role--2be1b387e0.md)
- [Toolbar example](https://www.w3.org/WAI/ARIA/apg/patterns/toolbar/examples/toolbar/) - W3C WAI ARIA practices
