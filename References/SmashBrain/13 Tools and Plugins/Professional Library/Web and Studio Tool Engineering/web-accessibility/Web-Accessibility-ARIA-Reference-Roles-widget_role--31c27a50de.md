---
title: 'MDN — ARIA: widget role'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Roles/widget_role
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 2c663e93ea9dd8420f8c27083a75ff11a763f833b257a3345cf7a7474c1dc9b6
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 374
---

# MDN — ARIA: widget role

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [WAI-ARIA Roles](Web-Accessibility-ARIA-Reference-Roles--500ba5fb99.md) · [ARIA: command role](Web-Accessibility-ARIA-Reference-Roles-command_role--1157eff6d7.md) · [ARIA: composite role](Web-Accessibility-ARIA-Reference-Roles-composite_role--344a14b002.md) · [ARIA: gridcell role](Web-Accessibility-ARIA-Reference-Roles-gridcell_role--9bf391e278.md) · [ARIA: input role](Web-Accessibility-ARIA-Reference-Roles-input_role--c0ad95fedc.md) · [ARIA: range role](Web-Accessibility-ARIA-Reference-Roles-range_role--2b0938f863.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Roles/widget_role) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/accessibility/aria/reference/roles/widget_role/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/accessibility/aria/reference/roles/widget_role/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `aria-role`
- spec-urls: `https://w3c.github.io/aria/#widget`

## Reference text

The **`widget`** role, an [abstract role](Web-Accessibility-ARIA-Reference-Roles--500ba5fb99.md), is an interactive component of a graphical user interface (GUI).

> [!WARNING]
> The `widget` role is an abstract role used for the ontology. It is included here for completeness of documentation. It should not be used by web authors.

## Description

The abstract `widget` role is a superclass role for some interactive GUI elements and grouping roles. `role="widget"` should not be confused with widgets roles, such as `option`, `menuitem`, and `searchbox`.

The `widget` role is a superclass role several abstract interactive GUI roles, including [`command`](Web-Accessibility-ARIA-Reference-Roles-command_role--1157eff6d7.md), [`composite`](Web-Accessibility-ARIA-Reference-Roles-composite_role--344a14b002.md), [`input`](Web-Accessibility-ARIA-Reference-Roles-input_role--c0ad95fedc.md), [`range`](Web-Accessibility-ARIA-Reference-Roles-range_role--2b0938f863.md), and [`separator`](Web-Accessibility-ARIA-Reference-Roles-separator_role--a80d5b2f28.md) (if focusable), which should not be used by web authors.

The abstract `widget` role is also a superclass role for some grouping roles which can be used by web authors, including [`gridcell`](Web-Accessibility-ARIA-Reference-Roles-gridcell_role--9bf391e278.md), [`row`](Web-Accessibility-ARIA-Reference-Roles-row_role--28119c0489.md), [`separator`](Web-Accessibility-ARIA-Reference-Roles-separator_role--a80d5b2f28.md) (when not focusable), and [`tab`](Web-Accessibility-ARIA-Reference-Roles-tab_role--aa70e529d8.md), which can and should be used when appropriate. When the user navigates to one of these non-abstract roles of widget, keyboard events can switch to an application browsing mode, and pass keyboard events through to the browser.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Roles/widget_role)

## See also

- [ARIA: `roletype` role](https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Roles/roletype_role)

- [ARIA: `command` role](Web-Accessibility-ARIA-Reference-Roles-command_role--1157eff6d7.md)
- [ARIA: `composite` role](Web-Accessibility-ARIA-Reference-Roles-composite_role--344a14b002.md)
- [ARIA: `gridcell` role](Web-Accessibility-ARIA-Reference-Roles-gridcell_role--9bf391e278.md)
- [ARIA: `input` role](Web-Accessibility-ARIA-Reference-Roles-input_role--c0ad95fedc.md)
- [ARIA: `range` role](Web-Accessibility-ARIA-Reference-Roles-range_role--2b0938f863.md)
- [ARIA: `row` role](Web-Accessibility-ARIA-Reference-Roles-row_role--28119c0489.md)
- [ARIA: `separator` role](Web-Accessibility-ARIA-Reference-Roles-separator_role--a80d5b2f28.md)
- [ARIA: `tab` role](Web-Accessibility-ARIA-Reference-Roles-tab_role--aa70e529d8.md)
