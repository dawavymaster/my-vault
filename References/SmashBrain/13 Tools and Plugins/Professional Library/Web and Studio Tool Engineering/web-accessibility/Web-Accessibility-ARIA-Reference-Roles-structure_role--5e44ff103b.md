---
title: 'MDN — ARIA: structure role'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Roles/structure_role
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 6bf3dbb669ae92db4d9d2389db989b1740a4dc5173b16a983ee06474ef13acc6
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 367
---

# MDN — ARIA: structure role

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [WAI-ARIA Roles](Web-Accessibility-ARIA-Reference-Roles--500ba5fb99.md) · [ARIA: application role](Web-Accessibility-ARIA-Reference-Roles-application_role--5ff7d5b83b.md) · [ARIA: document role](Web-Accessibility-ARIA-Reference-Roles-document_role--afcefd73d0.md) · [ARIA: generic role](Web-Accessibility-ARIA-Reference-Roles-generic_role--8294a24774.md) · [ARIA: presentation role](Web-Accessibility-ARIA-Reference-Roles-presentation_role--c25032e803.md) · [ARIA: range role](Web-Accessibility-ARIA-Reference-Roles-range_role--2b0938f863.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Roles/structure_role) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/accessibility/aria/reference/roles/structure_role/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/accessibility/aria/reference/roles/structure_role/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `aria-role`
- spec-urls: `https://w3c.github.io/aria/#structure`

## Reference text

The `structure` role is for document structural elements.

> [!WARNING]
> The `structure` role is an [abstract role](Web-Accessibility-ARIA-Reference-Roles--500ba5fb99.md). It is included here for completeness of documentation. It should not be used by web authors. Use HTML and subclass structure roles.

## Description

`Structure` is a superclass [abstract role](Web-Accessibility-ARIA-Reference-Roles--500ba5fb99.md) for document structures, like as [`document`](Web-Accessibility-ARIA-Reference-Roles-document_role--afcefd73d0.md),
[`rowgroup`](Web-Accessibility-ARIA-Reference-Roles-rowgroup_role--5d4de7abf7.md), and [`sectionhead`](Web-Accessibility-ARIA-Reference-Roles-sectionhead_role--991bdd88fc.md), that support the accessibility of dynamic web content by helping assistive technologies determine active content versus static document content. Some subclass roles, like
[`section` role](Web-Accessibility-ARIA-Reference-Roles-section_role--65cee9712d.md), are in turn superclasses of other roles.

The `structure` role is the superclass for all document structure roles, which are used to provide a structural description for a section of content. Most structure roles should no longer be used as browsers now support semantic HTML element with the same meaning. The structure roles without HTML equivalents, such as the [`presentation` role](Web-Accessibility-ARIA-Reference-Roles-presentation_role--c25032e803.md) which means content is presentational only, provide information on the document structure to assistive technologies such as screen readers as equivalent native HTML tags are not available.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Roles/structure_role)

## See also

- [ARIA: `roletype` role](https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Roles/roletype_role)
- [ARIA: `generic` role](Web-Accessibility-ARIA-Reference-Roles-generic_role--8294a24774.md)
- [ARIA: `presentation` role](Web-Accessibility-ARIA-Reference-Roles-presentation_role--c25032e803.md)
- [ARIA: `range` role](Web-Accessibility-ARIA-Reference-Roles-range_role--2b0938f863.md)
- [ARIA: `section` role](Web-Accessibility-ARIA-Reference-Roles-section_role--65cee9712d.md)
- [ARIA: `sectionhead` role](Web-Accessibility-ARIA-Reference-Roles-sectionhead_role--991bdd88fc.md)

<!-- these shouldn't be used so we shouldn't link to them
- [ARIA: `application` role](Web-Accessibility-ARIA-Reference-Roles-application_role--5ff7d5b83b.md)
- [ARIA: `document` role](Web-Accessibility-ARIA-Reference-Roles-document_role--afcefd73d0.md)
- [ARIA: `rowgroup` role](Web-Accessibility-ARIA-Reference-Roles-rowgroup_role--5d4de7abf7.md)
- [ARIA: `separator` role](Web-Accessibility-ARIA-Reference-Roles-separator_role--a80d5b2f28.md)
-->
