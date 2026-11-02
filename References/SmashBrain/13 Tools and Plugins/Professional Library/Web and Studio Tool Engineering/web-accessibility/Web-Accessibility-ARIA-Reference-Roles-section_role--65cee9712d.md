---
title: 'MDN — ARIA: section role'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Roles/section_role
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 4ed7611ed389594d26711dad3c4750209d65d6d8b866ca99c5a527b9b5562fab
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 596
---

# MDN — ARIA: section role

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [WAI-ARIA Roles](Web-Accessibility-ARIA-Reference-Roles--500ba5fb99.md) · [ARIA: alert role](Web-Accessibility-ARIA-Reference-Roles-alert_role--d9c80d468d.md) · [ARIA: cell role](Web-Accessibility-ARIA-Reference-Roles-cell_role--950e3274a5.md) · [ARIA: definition role](Web-Accessibility-ARIA-Reference-Roles-definition_role--5b71a35241.md) · [ARIA: figure role](Web-Accessibility-ARIA-Reference-Roles-figure_role--0dfe2c19e1.md) · [ARIA: group role](Web-Accessibility-ARIA-Reference-Roles-group_role--654355d62b.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Roles/section_role) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/accessibility/aria/reference/roles/section_role/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/accessibility/aria/reference/roles/section_role/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `aria-role`
- spec-urls: `https://w3c.github.io/aria/#section`

## Reference text

The **`section` role**, an abstract role, is a superclass role for renderable structural containment components.

> [!WARNING]
> The `section` role is an [abstract role](Web-Accessibility-ARIA-Reference-Roles--500ba5fb99.md). It is included here for completeness of documentation. It should not be used by web authors.

## Description

The structural `section` role is an abstract role for categorizing all the section subclass roles. The role must not be used. Some subclasses, like [`alert`](Web-Accessibility-ARIA-Reference-Roles-alert_role--d9c80d468d.md),
[`note`](Web-Accessibility-ARIA-Reference-Roles-note_role--cef3ea0f31.md), and [`tooltip`](Web-Accessibility-ARIA-Reference-Roles-tooltip_role--c24ba6caf9.md) are useful, and can be used to add semantics when no semantic HTML elements quite fit the purpose of a component. Others, like [`code`](Web-Accessibility-ARIA-Reference-Roles-structural_roles--00f00fa109.md), [`figure`](Web-Accessibility-ARIA-Reference-Roles-figure_role--0dfe2c19e1.md), and [`subscript`](Web-Accessibility-ARIA-Reference-Roles-structural_roles--00f00fa109.md), aren't necessary, as there are HTML element equivalents. In this case, [code](../web-html/Web-HTML-Reference-Elements-code--e62b37f4b3.md) [figure](../web-html/Web-HTML-Reference-Elements-figure--c1406edaad.md) and [sub](../web-html/Web-HTML-Reference-Elements-sub--107e6b3ef8.md), respectively.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Roles/section_role)

## See also

- [ARIA: `structure` role](Web-Accessibility-ARIA-Reference-Roles-structure_role--5e44ff103b.md)
- [ARIA: `alert` role](Web-Accessibility-ARIA-Reference-Roles-alert_role--d9c80d468d.md)
- [ARIA: `associationlist` role](Web-Accessibility-ARIA-Reference-Roles-structural_roles--00f00fa109.md)
- [ARIA: `associationlistitemkey` role](Web-Accessibility-ARIA-Reference-Roles-structural_roles--00f00fa109.md)
- [ARIA: `associationlistitemvalue` role](Web-Accessibility-ARIA-Reference-Roles-structural_roles--00f00fa109.md)
- [ARIA: `blockquote` role](Web-Accessibility-ARIA-Reference-Roles-structural_roles--00f00fa109.md)
- [ARIA: `caption` role](Web-Accessibility-ARIA-Reference-Roles-structural_roles--00f00fa109.md)
- [ARIA: `cell` role](Web-Accessibility-ARIA-Reference-Roles-cell_role--950e3274a5.md)
- [ARIA: `code` role](Web-Accessibility-ARIA-Reference-Roles-structural_roles--00f00fa109.md)
- [ARIA: `definition` role](Web-Accessibility-ARIA-Reference-Roles-definition_role--5b71a35241.md)
- [ARIA: `deletion` role](Web-Accessibility-ARIA-Reference-Roles-structural_roles--00f00fa109.md)
- [ARIA: `emphasis` role](Web-Accessibility-ARIA-Reference-Roles-structural_roles--00f00fa109.md)
- [ARIA: `figure` role](Web-Accessibility-ARIA-Reference-Roles-figure_role--0dfe2c19e1.md)
- [ARIA: `group` role](Web-Accessibility-ARIA-Reference-Roles-group_role--654355d62b.md)
- [ARIA: `img` role](Web-Accessibility-ARIA-Reference-Roles-img_role--01698c8f02.md)
- [ARIA: `insertion` role](Web-Accessibility-ARIA-Reference-Roles-structural_roles--00f00fa109.md)
- [ARIA: `landmark` role](Web-Accessibility-ARIA-Reference-Roles-landmark_role--2b8003e1bc.md)
- [ARIA: `list` role](Web-Accessibility-ARIA-Reference-Roles-list_role--3743061cbc.md)
- [ARIA: `listitem` role](Web-Accessibility-ARIA-Reference-Roles-listitem_role--22b27d1b6b.md)
- [ARIA: `log` role](Web-Accessibility-ARIA-Reference-Roles-log_role--fa8dda98ce.md)
- [ARIA: `mark` role](Web-Accessibility-ARIA-Reference-Roles-mark_role--2d9c5b1571.md)
- [ARIA: `marquee` role](Web-Accessibility-ARIA-Reference-Roles-marquee_role--63e7157469.md)
- [ARIA: `math` role](Web-Accessibility-ARIA-Reference-Roles-math_role--df7a78150f.md)
- [ARIA: `note` role](Web-Accessibility-ARIA-Reference-Roles-note_role--cef3ea0f31.md)
- [ARIA: `paragraph` role](Web-Accessibility-ARIA-Reference-Roles-structural_roles--00f00fa109.md)
- [ARIA: `status` role](Web-Accessibility-ARIA-Reference-Roles-status_role--76e946c327.md)
- [ARIA: `strong` role](Web-Accessibility-ARIA-Reference-Roles-structural_roles--00f00fa109.md)
- [ARIA: `subscript` role](Web-Accessibility-ARIA-Reference-Roles-structural_roles--00f00fa109.md)
- [ARIA: `suggestion` role](Web-Accessibility-ARIA-Reference-Roles-suggestion_role--da9b974454.md)
- [ARIA: `superscript` role](Web-Accessibility-ARIA-Reference-Roles-structural_roles--00f00fa109.md)
- [ARIA: `table` role](Web-Accessibility-ARIA-Reference-Roles-table_role--996ec572ff.md)
- [ARIA: `tabpanel` role](Web-Accessibility-ARIA-Reference-Roles-tabpanel_role--771f444a02.md)
- [ARIA: `term` role](Web-Accessibility-ARIA-Reference-Roles-term_role--5953c0de4d.md)
- [ARIA: `time` role](Web-Accessibility-ARIA-Reference-Roles-structural_roles--00f00fa109.md)
- [ARIA: `tooltip` role](Web-Accessibility-ARIA-Reference-Roles-tooltip_role--c24ba6caf9.md)
