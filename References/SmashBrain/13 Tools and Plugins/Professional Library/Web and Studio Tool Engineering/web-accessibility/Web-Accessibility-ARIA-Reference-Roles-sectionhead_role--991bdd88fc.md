---
title: 'MDN — ARIA: sectionhead role'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Roles/sectionhead_role
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: cf9dcaeff0e872434edcabcaa6ec4b82cbb8bca925e144d2bd8cfd72e23fe17a
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 220
---

# MDN — ARIA: sectionhead role

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [WAI-ARIA Roles](Web-Accessibility-ARIA-Reference-Roles--500ba5fb99.md) · [ARIA: columnheader role](Web-Accessibility-ARIA-Reference-Roles-columnheader_role--ac4bf819f3.md) · [ARIA: heading role](Web-Accessibility-ARIA-Reference-Roles-heading_role--4d9b789773.md) · [ARIA: rowheader role](Web-Accessibility-ARIA-Reference-Roles-rowheader_role--014615a001.md) · [ARIA: structure role](Web-Accessibility-ARIA-Reference-Roles-structure_role--5e44ff103b.md) · [ARIA: tab role](Web-Accessibility-ARIA-Reference-Roles-tab_role--aa70e529d8.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Roles/sectionhead_role) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/accessibility/aria/reference/roles/sectionhead_role/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/accessibility/aria/reference/roles/sectionhead_role/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `aria-role`
- spec-urls: `https://w3c.github.io/aria/#sectionhead`

## Reference text

The **`sectionhead` role**, an abstract role, is superclass role for labels or summaries of the topic of its related section.

> [!WARNING]
> The `sectionhead` role is an [abstract role](Web-Accessibility-ARIA-Reference-Roles--500ba5fb99.md). It is included here for completeness of documentation. It should not be used by web authors.

## Description

The structural `sectionhead` role is an abstract role for the subclass roles that identify the labels or summaries of the sections they label. The role must not be used. The four subclasses — [`columnheader`](Web-Accessibility-ARIA-Reference-Roles-columnheader_role--ac4bf819f3.md), [`heading`](Web-Accessibility-ARIA-Reference-Roles-heading_role--4d9b789773.md), [`rowheader`](Web-Accessibility-ARIA-Reference-Roles-rowheader_role--014615a001.md), and [`tab`](Web-Accessibility-ARIA-Reference-Roles-tab_role--aa70e529d8.md). There are HTML element equivalents, like, [&lt;code&gt;&lt;th scope="col"&gt;&lt;/code&gt;](../web-html/Web-HTML-Reference-Elements-th--70adc90eee.md) for `columnheader`, [&lt;code&gt;&lt;th scope="row"&gt;&lt;/code&gt;](../web-html/Web-HTML-Reference-Elements-th--70adc90eee.md) for rowheader, and any of the HTML headings, [h1](../web-html/Web-HTML-Reference-Elements-Heading_Elements--6534e8f235.md) through [h6](../web-html/Web-HTML-Reference-Elements-Heading_Elements--6534e8f235.md) for `heading`. The `tab` role does not currently have an HTML equivalent.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Roles/sectionhead_role)

## See also

- [ARIA: `structure` role](Web-Accessibility-ARIA-Reference-Roles-structure_role--5e44ff103b.md)
- [ARIA: `columnheader` role](Web-Accessibility-ARIA-Reference-Roles-columnheader_role--ac4bf819f3.md)
- [ARIA: `heading` role](Web-Accessibility-ARIA-Reference-Roles-heading_role--4d9b789773.md)
- [ARIA: `rowheader` role](Web-Accessibility-ARIA-Reference-Roles-rowheader_role--014615a001.md)
- [ARIA: `tab` role](Web-Accessibility-ARIA-Reference-Roles-tab_role--aa70e529d8.md)
