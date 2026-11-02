---
title: 'MDN — ARIA: landmark role'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Roles/landmark_role
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 0170d83b96bdfc373375a54fcb43df06d7953c2c43b16b2c51b6e9b0b18913c5
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 581
---

# MDN — ARIA: landmark role

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [ARIA: aria-label attribute](Web-Accessibility-ARIA-Reference-Attributes-aria-label--1a94aaa911.md) · [ARIA: aria-labelledby attribute](Web-Accessibility-ARIA-Reference-Attributes-aria-labelledby--cc13d9396c.md) · [WAI-ARIA Roles](Web-Accessibility-ARIA-Reference-Roles--500ba5fb99.md) · [ARIA: banner role](Web-Accessibility-ARIA-Reference-Roles-banner_role--f40d1c351f.md) · [ARIA: complementary role](Web-Accessibility-ARIA-Reference-Roles-complementary_role--c1004b4e77.md) · [ARIA: contentinfo role](Web-Accessibility-ARIA-Reference-Roles-contentinfo_role--296d68e94b.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Roles/landmark_role) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/accessibility/aria/reference/roles/landmark_role/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/accessibility/aria/reference/roles/landmark_role/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `aria-role`
- spec-urls: `https://w3c.github.io/aria/#landmark`

## Reference text

A landmark is an important subsection of a page. The `landmark` role is an abstract superclass for the aria role values for sections of content that are important enough that users will likely want to be able to navigate directly to them.

> [!NOTE]
> The `landmark` role is an [abstract role](Web-Accessibility-ARIA-Reference-Roles--500ba5fb99.md). It is included here for completeness of documentation. It should not be used by web authors.

## Description

A `landmark` is an abstract role for a section of content that is important enough that users will likely want to be able to navigate to the section easily and have it included in a dynamically generated summary of the page. Landmarks allow assistive technologies to navigate and to find content quickly.

To create a landmark role, define the purpose of the content by using a semantic element such as `<section>`, `<nav>`, or `<main>`, or adding an ARIA role that is a subclass of the `landmark` role such as [`role="banner"`](Web-Accessibility-ARIA-Reference-Roles-banner_role--f40d1c351f.md), [`role="complementary"`](Web-Accessibility-ARIA-Reference-Roles-complementary_role--c1004b4e77.md), or [`role="region"`](Web-Accessibility-ARIA-Reference-Roles-region_role--d1ba4511b7.md). Do not use `role="landmark"`.

Every concrete landmark role has its corresponding HTML semantic element:

| ARIA Role                                                                                | HTML Element               |
| ---------------------------------------------------------------------------------------- | -------------------------- |
| [`banner`](Web-Accessibility-ARIA-Reference-Roles-banner_role--f40d1c351f.md)               | [header](../web-html/Web-HTML-Reference-Elements-header--c3fa1c92ff.md)  |
| [`complementary`](Web-Accessibility-ARIA-Reference-Roles-complementary_role--c1004b4e77.md) | [aside](../web-html/Web-HTML-Reference-Elements-aside--187f1b8086.md)   |
| [`contentinfo`](Web-Accessibility-ARIA-Reference-Roles-contentinfo_role--296d68e94b.md)     | [footer](../web-html/Web-HTML-Reference-Elements-footer--d78e1b741e.md)  |
| [`form`](Web-Accessibility-ARIA-Reference-Roles-form_role--f2aa68441a.md)                   | [form](../web-html/Web-HTML-Reference-Elements-form--e617bd7006.md)    |
| [`main`](Web-Accessibility-ARIA-Reference-Roles-main_role--db447549e8.md)                   | [main](../web-html/Web-HTML-Reference-Elements-main--406ead69db.md)    |
| [`navigation`](Web-Accessibility-ARIA-Reference-Roles-navigation_role--ed99706f45.md)       | [nav](../web-html/Web-HTML-Reference-Elements-nav--d0fb363bf0.md)     |
| [`region`](Web-Accessibility-ARIA-Reference-Roles-region_role--d1ba4511b7.md)               | [section](../web-html/Web-HTML-Reference-Elements-section--172d75b2e5.md) |
| [`search`](Web-Accessibility-ARIA-Reference-Roles-search_role--8e8d5cb456.md)               | [search](../web-html/Web-HTML-Reference-Elements-search--efb38fa8a6.md)  |

A visible label should be provided, referenced with [`aria-labelledby`](Web-Accessibility-ARIA-Reference-Attributes-aria-labelledby--cc13d9396c.md). If necessary, brief, descriptive, label can be provided with [`aria-label`](Web-Accessibility-ARIA-Reference-Attributes-aria-label--1a94aaa911.md).

For screen reader users, adding landmark roles effectively creates 'skip links' for screen reader users, but don't replace in page navigation as the landmark roles are not otherwise surfaced.

## Best practices

Do not use `role="landmark"`; rather, use subclass landmark roles as appropriate, or semantic HTML if possible. Although no longer necessary, it is considered good practice to redundantly include the subclass landmark roles with the associated semantic element for legacy browsers. This is preferable to using landmark roles on non-semantic elements, such as [div](../web-html/Web-HTML-Reference-Elements-div--54711d13fa.md), but do use at least one of `role` or semantic elements for creating landmarks. Otherwise, your content will be less navigable for screen reader users.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Roles/landmark_role)

## See also

- [ARIA: `section` role](Web-Accessibility-ARIA-Reference-Roles-section_role--65cee9712d.md)
- [ARIA: `banner` role](Web-Accessibility-ARIA-Reference-Roles-banner_role--f40d1c351f.md)
- [ARIA: `complementary` role](Web-Accessibility-ARIA-Reference-Roles-complementary_role--c1004b4e77.md)
- [ARIA: `contentinfo` role](Web-Accessibility-ARIA-Reference-Roles-contentinfo_role--296d68e94b.md)
- [ARIA: `form` role](Web-Accessibility-ARIA-Reference-Roles-form_role--f2aa68441a.md)
- [ARIA: `main` role](Web-Accessibility-ARIA-Reference-Roles-main_role--db447549e8.md)
- [ARIA: `navigation` role](Web-Accessibility-ARIA-Reference-Roles-navigation_role--ed99706f45.md)
- [ARIA: `region` role](Web-Accessibility-ARIA-Reference-Roles-region_role--d1ba4511b7.md)
- [ARIA: `search` role](Web-Accessibility-ARIA-Reference-Roles-search_role--8e8d5cb456.md)
- [Using HTML landmark roles to improve accessibility](https://developer.mozilla.org/en-US/blog/aria-accessibility-html-landmark-roles/) on MDN blog (2023)
