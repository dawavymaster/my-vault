---
title: MDN — Alignment subject
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Glossary/Alignment_Subject
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 2a2343a9c8f9faec140cb69b400ba25293cf3d65e1029cac099d93fb1e8661fb
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 179
---

# MDN — Alignment subject

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSS box alignment](../web-css/Web-CSS-Guides-Box_alignment--002ccb327f.md) · [`align-content` CSS property](../web-css/Web-CSS-Reference-Properties-align-content--fd25c475d6.md) · [`align-self` CSS property](../web-css/Web-CSS-Reference-Properties-align-self--da11feb303.md) · [`justify-content` CSS property](../web-css/Web-CSS-Reference-Properties-justify-content--63a1418125.md) · [`justify-self` CSS property](../web-css/Web-CSS-Reference-Properties-justify-self--7e5fa3a1f8.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Glossary/Alignment_Subject) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/glossary/alignment_subject/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/glossary/alignment_subject/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `glossary-definition`

## Reference text

In [CSS box alignment](../web-css/Web-CSS-Guides-Box_alignment--002ccb327f.md) the **alignment subject** is the thing (or things) being aligned within the [alignment container](https://developer.mozilla.org/en-US/docs/Glossary/alignment%20container) by the property.

For [justify-self](../web-css/Web-CSS-Reference-Properties-justify-self--7e5fa3a1f8.md) and [align-self](../web-css/Web-CSS-Reference-Properties-align-self--da11feb303.md), the alignment subject is the margin box of the box the property is set on, using the writing mode of that box. For [justify-content](../web-css/Web-CSS-Reference-Properties-justify-content--63a1418125.md) and [align-content](../web-css/Web-CSS-Reference-Properties-align-content--fd25c475d6.md), the writing mode of the box is also used.

The definition of the alignment subject depends on the layout mode being used.

- Block containers (including table cells)
  - : The entire content of the block as a single unit.
- Multicol containers
  - : The column boxes, with any spacing inserted between column boxes added to the relevant column gaps.
- Flex containers
  - : For [justify-content](../web-css/Web-CSS-Reference-Properties-justify-content--63a1418125.md), the flex items in each flex line. For [align-content](../web-css/Web-CSS-Reference-Properties-align-content--fd25c475d6.md), the flex lines. Note, this only has an effect on multi-line flex containers.
- Grid containers
  - : The grid tracks in the appropriate axis, with any spacing inserted between tracks added to the relevant gutters. Collapsed gutters are treated as a single opportunity for space insertion.

## See also

- [CSS box alignment](../web-css/Web-CSS-Guides-Box_alignment--002ccb327f.md) module
- Related glossary terms:
  - [alignment container](https://developer.mozilla.org/en-US/docs/Glossary/alignment%20container)
