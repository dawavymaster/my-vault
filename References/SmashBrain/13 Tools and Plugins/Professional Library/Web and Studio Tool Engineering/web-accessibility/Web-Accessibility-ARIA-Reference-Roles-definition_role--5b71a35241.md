---
title: 'MDN — ARIA: definition role'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Roles/definition_role
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 2d48d8ce37f6b320c559b42fb4202fb7ede985d22431163a9328449334ac0b8b
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 179
---

# MDN — ARIA: definition role

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [ARIA: aria-braillelabel attribute](Web-Accessibility-ARIA-Reference-Attributes-aria-braillelabel--baa8a3d17b.md) · [ARIA: aria-details attribute](Web-Accessibility-ARIA-Reference-Attributes-aria-details--57f78f3e94.md) · [ARIA: aria-label attribute](Web-Accessibility-ARIA-Reference-Attributes-aria-label--1a94aaa911.md) · [ARIA: aria-labelledby attribute](Web-Accessibility-ARIA-Reference-Attributes-aria-labelledby--cc13d9396c.md) · [ARIA: term role](Web-Accessibility-ARIA-Reference-Roles-term_role--5953c0de4d.md) · [`<dd>` HTML description details element](../web-html/Web-HTML-Reference-Elements-dd--411cf2fab6.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Roles/definition_role) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/accessibility/aria/reference/roles/definition_role/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/accessibility/aria/reference/roles/definition_role/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `aria-role`
- spec-urls: `https://w3c.github.io/aria/#definition`

## Reference text

The `definition` ARIA role indicates the element is a definition of a term or concept.

## Description

The `definition` ARIA role can be included on an element that is a definition of a term or concept. Mark the term being defined with `role="term"` or the native [dfn](../web-html/Web-HTML-Reference-Elements-dfn--3affc09770.md) element. To associate the term with its definition, set [`aria-details`](Web-Accessibility-ARIA-Reference-Attributes-aria-details--57f78f3e94.md) on the `term` element to the `id` of the `definition` element.

Elements with the `definition` role cannot have an [accessible name](https://developer.mozilla.org/en-US/docs/Glossary/accessible%20name); the [`aria-braillelabel`](Web-Accessibility-ARIA-Reference-Attributes-aria-braillelabel--baa8a3d17b.md), [`aria-label`](Web-Accessibility-ARIA-Reference-Attributes-aria-label--1a94aaa911.md), and [`aria-labelledby`](Web-Accessibility-ARIA-Reference-Attributes-aria-labelledby--cc13d9396c.md) properties are prohibited.

```html-nolint
<p>
  <span role="term">Mansplaining</span>,
  <span role="definition">
    a portmanteau of "man" and "explain", is the patronizing act of explaining
    without being asked to do so, to someone already learned on the topic, often
    after someone has already explained it
  </span>.
</p>
```

> [!NOTE]
> Instead of a `<span>` with the [`term`](Web-Accessibility-ARIA-Reference-Roles-term_role--5953c0de4d.md) and `definition` roles, use the [dfn](../web-html/Web-HTML-Reference-Elements-dfn--3affc09770.md) element. **Always use native element if available.**

```html
<p>
  <dfn>Mansplaining</dfn>, a portmanteau of "man" and "explain", is the
  patronizing act of explaining without being asked to do so, to someone already
  learned on the topic, often after someone has already explained it.
</p>
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Roles/definition_role)

## See also

- [The `term` role](Web-Accessibility-ARIA-Reference-Roles-term_role--5953c0de4d.md)
- The [dfn](../web-html/Web-HTML-Reference-Elements-dfn--3affc09770.md) element
- The [dd](../web-html/Web-HTML-Reference-Elements-dd--411cf2fab6.md) element
- The [dl](../web-html/Web-HTML-Reference-Elements-dl--762f20a7df.md) element
- The [dt](../web-html/Web-HTML-Reference-Elements-dt--1eb71083f2.md) element
