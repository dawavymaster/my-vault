---
title: 'MDN — ARIA: generic role'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Roles/generic_role
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: e88abe800282191835b4d6a6f2f0110814f330020fc82935b79f79f613f7888d
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 399
---

# MDN — ARIA: generic role

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [ARIA: aria-brailleroledescription attribute](Web-Accessibility-ARIA-Reference-Attributes-aria-brailleroledescr--ff7081015d.md) · [ARIA: aria-label attribute](Web-Accessibility-ARIA-Reference-Attributes-aria-label--1a94aaa911.md) · [ARIA: aria-labelledby attribute](Web-Accessibility-ARIA-Reference-Attributes-aria-labelledby--cc13d9396c.md) · [ARIA: aria-live attribute](Web-Accessibility-ARIA-Reference-Attributes-aria-live--1228b97892.md) · [ARIA: aria-roledescription attribute](Web-Accessibility-ARIA-Reference-Attributes-aria-roledescription--a2257bf10b.md) · [ARIA: group role](Web-Accessibility-ARIA-Reference-Roles-group_role--654355d62b.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Roles/generic_role) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/accessibility/aria/reference/roles/generic_role/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/accessibility/aria/reference/roles/generic_role/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `aria-role`
- spec-urls: `https://w3c.github.io/aria/#generic`

## Reference text

The `generic` role creates a nameless container element which has no semantic meaning on its own.

> [!NOTE]
> The `generic` role is the implicit role of generic elements used by user agents. It is included here for completeness of documentation. It should not be used by web authors.

## Description

While ARIA is primarily used to express semantics, there are some elements that shouldn't expose a semantic name to assistive technologies. The `generic` role indicates an element's role is equivalent to that of the non-semantic [div](../web-html/Web-HTML-Reference-Elements-div--54711d13fa.md) and [span](../web-html/Web-HTML-Reference-Elements-span--e51ef2d8e2.md) elements.

The `generic` role is intended for use as the implicit role of generic elements in host languages for use by user agents only; not for use by developers. Instead, to remove implicit accessibility semantics, use [`presentation`](Web-Accessibility-ARIA-Reference-Roles-presentation_role--c25032e803.md) or `none`, the [div](../web-html/Web-HTML-Reference-Elements-div--54711d13fa.md) and [span](../web-html/Web-HTML-Reference-Elements-span--e51ef2d8e2.md) elements that have no semantic meaning, or semantic container roles such as [`group`](Web-Accessibility-ARIA-Reference-Roles-group_role--654355d62b.md) to semantically group descendants in a named container.

Like an element with role `presentation`, an element with `role="generic"` can provide a limited number of accessible states and properties for its descendants, such as [`aria-live`](Web-Accessibility-ARIA-Reference-Attributes-aria-live--1228b97892.md) attributes. However, unlike elements with role `presentation`, `generic` elements are exposed in accessibility APIs so that assistive technologies can gather certain properties such as layout and bounds.

Because the generic role is nameless, the [`aria-labelledby`](Web-Accessibility-ARIA-Reference-Attributes-aria-labelledby--cc13d9396c.md) and [`aria-label`](Web-Accessibility-ARIA-Reference-Attributes-aria-label--1a94aaa911.md) attributes are prohibited. Because the role is generic, the [`aria-roledescription`](Web-Accessibility-ARIA-Reference-Attributes-aria-roledescription--a2257bf10b.md) and [`aria-brailleroledescription`](Web-Accessibility-ARIA-Reference-Attributes-aria-brailleroledescr--ff7081015d.md) attributes are also prohibited.

> [!NOTE]
> The element with `role="generic"` should not have an accessible name or role description.

### Associated WAI-ARIA roles, states, and properties

None. If a global ARIA state and property is set, `generic` or `none` will be ignored, and the implicit role of the element will be used.

## Examples

This role is for use by user agents and not by developers. As such, no appropriate example exists.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Roles/generic_role)

## See also

- HTML [div](../web-html/Web-HTML-Reference-Elements-div--54711d13fa.md) and [span](../web-html/Web-HTML-Reference-Elements-span--e51ef2d8e2.md) elements
- [`presentation`](Web-Accessibility-ARIA-Reference-Roles-presentation_role--c25032e803.md) roles such as
- [`group`](Web-Accessibility-ARIA-Reference-Roles-group_role--654355d62b.md) role
