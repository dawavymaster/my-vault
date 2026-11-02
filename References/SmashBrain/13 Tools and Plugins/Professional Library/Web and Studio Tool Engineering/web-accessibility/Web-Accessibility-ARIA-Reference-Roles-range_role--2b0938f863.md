---
title: 'MDN — ARIA: range role'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Roles/range_role
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 6c2b8103716cdbd6fa34596bea3912dc099f3b76dd4939196882600a63e7000f
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 206
---

# MDN — ARIA: range role

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [WAI-ARIA Roles](Web-Accessibility-ARIA-Reference-Roles--500ba5fb99.md) · [ARIA: meter role](Web-Accessibility-ARIA-Reference-Roles-meter_role--fca6dacd73.md) · [ARIA: progressbar role](Web-Accessibility-ARIA-Reference-Roles-progressbar_role--f20fc69dda.md) · [ARIA: scrollbar role](Web-Accessibility-ARIA-Reference-Roles-scrollbar_role--cf11673ee3.md) · [ARIA: slider role](Web-Accessibility-ARIA-Reference-Roles-slider_role--cf5304adf0.md) · [ARIA: spinbutton role](Web-Accessibility-ARIA-Reference-Roles-spinbutton_role--f1e1c4dd5c.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Roles/range_role) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/accessibility/aria/reference/roles/range_role/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/accessibility/aria/reference/roles/range_role/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `aria-role`
- spec-urls: `https://w3c.github.io/aria/#range`

## Reference text

The `range` abstract role is a generic type of structure role representing a range of values.

> [!WARNING]
> The `range` role is an [abstract role](Web-Accessibility-ARIA-Reference-Roles--500ba5fb99.md). It is included here for completeness of documentation. It is not to be used by web authors.

## Description

The `range` role is an abstract role. It must not be used by web authors. It is the superclass for structural roles for elements that accept a value within a range of values, including the [`meter`](Web-Accessibility-ARIA-Reference-Roles-meter_role--fca6dacd73.md) role, [`progressbar`](Web-Accessibility-ARIA-Reference-Roles-progressbar_role--f20fc69dda.md) and [`slider`](Web-Accessibility-ARIA-Reference-Roles-slider_role--cf5304adf0.md). For these three, consider using the [meter](../web-html/Web-HTML-Reference-Elements-meter--b17168a103.md) element, the [progress](../web-html/Web-HTML-Reference-Elements-progress--49b10a16ad.md) element, and the [input/range](../web-html/Web-HTML-Reference-Elements-input-range--60f4d792b3.md), respectively.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Roles/range_role)

## See also

- [ARIA: `structure` role](Web-Accessibility-ARIA-Reference-Roles-structure_role--5e44ff103b.md)
- [ARIA: `meter` role](Web-Accessibility-ARIA-Reference-Roles-meter_role--fca6dacd73.md)
- [ARIA: `progressbar` role](Web-Accessibility-ARIA-Reference-Roles-progressbar_role--f20fc69dda.md)
- [ARIA: `scrollbar` role](Web-Accessibility-ARIA-Reference-Roles-scrollbar_role--cf11673ee3.md)
- [ARIA: `slider` role](Web-Accessibility-ARIA-Reference-Roles-slider_role--cf5304adf0.md)
- [ARIA: `spinbutton` role](Web-Accessibility-ARIA-Reference-Roles-spinbutton_role--f1e1c4dd5c.md)
- [input/range](../web-html/Web-HTML-Reference-Elements-input-range--60f4d792b3.md)
- [meter](../web-html/Web-HTML-Reference-Elements-meter--b17168a103.md)
- [progress](../web-html/Web-HTML-Reference-Elements-progress--49b10a16ad.md)
