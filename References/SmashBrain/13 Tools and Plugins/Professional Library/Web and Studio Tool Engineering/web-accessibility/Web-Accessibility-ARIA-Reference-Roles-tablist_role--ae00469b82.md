---
title: 'MDN — ARIA: tablist role'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Roles/tablist_role
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 063fb222ee323d4fda70090d6a80dcfab13fc534442836b59b20f6bc0de14e83
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 1067
---

# MDN — ARIA: tablist role

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [ARIA: aria-label attribute](Web-Accessibility-ARIA-Reference-Attributes-aria-label--1a94aaa911.md) · [ARIA: aria-labelledby attribute](Web-Accessibility-ARIA-Reference-Attributes-aria-labelledby--cc13d9396c.md) · [ARIA: aria-multiselectable attribute](Web-Accessibility-ARIA-Reference-Attributes-aria-multiselectable--745dea71ae.md) · [ARIA: aria-orientation attribute](Web-Accessibility-ARIA-Reference-Attributes-aria-orientation--e1a691726c.md) · [ARIA: aria-selected attribute](Web-Accessibility-ARIA-Reference-Attributes-aria-selected--8cf81b0548.md) · [ARIA: tab role](Web-Accessibility-ARIA-Reference-Roles-tab_role--aa70e529d8.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Roles/tablist_role) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/accessibility/aria/reference/roles/tablist_role/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/accessibility/aria/reference/roles/tablist_role/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `aria-role`
- spec-urls: `https://w3c.github.io/aria/#tablist`

## Reference text

The `tablist` role identifies the element that serves as the container for a set of `tabs`. The tab content are referred to as `tabpanel` elements.

## Description

You may be interacting with a tabbed interface as you read this! Browser tabs allow a user have multiple web pages open in a single window. Clicking on a tab in the tablist at the top of the browser window enables the user to display the associated content in the main content area, the tabpanel, one site at a time. This is called a "tab design pattern".

When implementing a tab design pattern, the [`tab`](Web-Accessibility-ARIA-Reference-Roles-tab_role--aa70e529d8.md), `tablist` and [`tabpanel`](Web-Accessibility-ARIA-Reference-Roles-tabpanel_role--771f444a02.md) roles are used.

Tabs are a set of layered sections of content, known as tab panels, that display one panel of content at a time. Each tab panel has an associated `tab` element, that, when activated, displays the panel. The list of tab elements is arranged along one edge of the currently displayed panel, most commonly the top edge, nested in a `tablist` element.

Each `tab` in a `tablist` serves as a label for one `tabpanel` and can be activated to display that panel. The `tablist` is the containing element for the set of tab elements contained.

When a tabbed interface is initialized, one tab panel is displayed and its associated tab is styled to indicate that it is active. When the user activates one of the other tab elements, the previously displayed tab panel is hidden, the tab panel associated with the activated tab becomes visible, and the tab is considered "active".

For a single-selectable tablist, the non-active tabpanel elements should be hidden from the user until the user selects the tab associated with that tabpanel.

When creating a multi-selectable tablist, include [`aria-multiselectable="true"`](Web-Accessibility-ARIA-Reference-Attributes-aria-multiselectable--745dea71ae.md) on the `tablist element`.

The `tab` elements not the `tablist`, have the [`aria-selected`](Web-Accessibility-ARIA-Reference-Attributes-aria-selected--8cf81b0548.md) attribute. Set to `aria-selected="true"` for the tabs associated with each visible tabpanel. The tabs associated with hidden tabpanel elements have their `aria-selected` attributes set to `false`.

If the tab list has a visible label, set [`aria-labelledby`](Web-Accessibility-ARIA-Reference-Attributes-aria-labelledby--cc13d9396c.md) to the `id` of the labeling element. If not, use [`aria-label`](Web-Accessibility-ARIA-Reference-Attributes-aria-label--1a94aaa911.md) to provide a label.

To be keyboard accessible, focus must be managed for the descendants of this role.

Elements with the `tablist` role have an implicit [`aria-orientation`](Web-Accessibility-ARIA-Reference-Attributes-aria-orientation--e1a691726c.md) value of `horizontal`.

### Associated WAI-ARIA roles, states, and properties

- [`tab`](Web-Accessibility-ARIA-Reference-Roles-tab_role--aa70e529d8.md) role
  - : Required Owned Elements. Every tablist must have one or more `tab` children.
- [`aria-multiselectable`](Web-Accessibility-ARIA-Reference-Attributes-aria-multiselectable--745dea71ae.md)
  - : When set to `true`, indicates the user may select more than one `tab` from the `tablist` descendants.
- [`aria-orientation`](Web-Accessibility-ARIA-Reference-Attributes-aria-orientation--e1a691726c.md)
  - : If the tablist element is vertically oriented, set `aria-orientation="vertical"`. The default is `horizontal`.

### Keyboard interactions

For the tab list:

- <kbd>Tab</kbd>
  - : When focus moves into the tab list, places focus on the active `tab` element. <br/><br/>When the tab list contains the focus, moves focus to the next element in the page tab sequence outside the tablist, which is the tabpanel unless the first element containing meaningful content inside the tabpanel is focusable.

When focus is on a tab element in a horizontal tab list:

- <kbd>Left Arrow</kbd>
  - : moves focus to the previous tab. If focus is on the first tab, moves focus to the last tab. Optionally, activates the newly focused tab
- <kbd>Right Arrow</kbd>
  - : Moves focus to the next tab. If focus is on the last tab element, moves focus to the first tab. Optionally, activates the newly focused tab

When focus is on a tab element in a vertical tab list:

- <kbd>Up Arrow</kbd>
  - : moves focus to the previous tab. If focus is on the first tab, moves focus to the last tab. Optionally, activates the newly focused tab
- <kbd>Down Arrow</kbd>
  - : Moves focus to the next tab. If focus is on the last tab element, moves focus to the first tab. Optionally, activates the newly focused tab

If the tab list is horizontal, it does not listen for <kbd>Down Arrow</kbd> or <kbd>Up Arrow</kbd> so those keys can provide their normal browser scrolling functions even when focus is inside the tab list.

When focus is on a tab in a tablist with either horizontal or vertical orientation:

- <kbd>Space</kbd> or <kbd>Enter</kbd>
  - : Activates the tab if it was not activated automatically on focus.
- <kbd>Home</kbd> (Optional)
  - : Moves focus to the first tab. Optionally, activates the newly focused tab
- <kbd>End</kbd> (Optional)
  - : Moves focus to the last tab. Optionally, activates the newly focused tab
- <kbd>Shift + F10</kbd>
  - : If the tab has an associated popup menu, opens the menu.
- <kbd>Delete</kbd> (Optional)
  - : If deletion is allowed, deletes (closes) the current tab element and its associated tab panel, sets focus on the tab following the tab that was closed, and optionally activates the newly focused tab. If there is not a tab that followed the tab that was deleted, e.g., the deleted tab was the right-most tab in a left-to-right horizontal tab list, sets focus on and optionally activates the tab that preceded the deleted tab. If the application allows all tabs to be deleted, and the user deletes the last remaining tab in the tab list, the application moves focus to another element that provides a logical work flow. As an alternative to Delete, or in addition to supporting Delete, the delete function is available in a context menu.

<!--
### Required JavaScript features

## Accessibility concerns

## Best Practices

### Prefer HTML
-->

## Examples

See the [`tabpanel`, `tab`, and `tablist` example](Web-Accessibility-ARIA-Reference-Roles-tab_role--aa70e529d8.md) in the [`tab`](Web-Accessibility-ARIA-Reference-Roles-tab_role--aa70e529d8.md) role definition.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Roles/tablist_role)

## See also

- [`tab` role](Web-Accessibility-ARIA-Reference-Roles-tab_role--aa70e529d8.md)
- [`tabpanel` role](Web-Accessibility-ARIA-Reference-Roles-tabpanel_role--771f444a02.md)
