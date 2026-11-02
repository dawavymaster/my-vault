---
title: MDN — `<overflow-position>` CSS type
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/overflow-position
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: f16bd9da2560d8ea006bd784f7e87839132c68573994b50dc5eed89fab8d9599
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 210
---

# MDN — `<overflow-position>` CSS type

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Enumerated](../glossary/Glossary-Enumerated--ef6dcec200.md) · [CSS box alignment](Web-CSS-Guides-Box_alignment--002ccb327f.md) · [CSS flexible box layout](Web-CSS-Guides-Flexible_box_layout--e0fc27343d.md) · [CSS grid layout](Web-CSS-Guides-Grid_layout--4bc4fb2e41.md) · [`align-content` CSS property](Web-CSS-Reference-Properties-align-content--fd25c475d6.md) · [`align-items` CSS property](Web-CSS-Reference-Properties-align-items--a05351cdc5.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/overflow-position) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/values/overflow-position/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/values/overflow-position/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-type`
- spec-urls: `https://drafts.csswg.org/css-align/#typedef-overflow-position`

## Reference text

The **`<overflow-position>`** [enumerated](../glossary/Glossary-Enumerated--ef6dcec200.md) value type defines how an alignment subject that is larger than its alignment container will overflow that container. For example, if centered items are wider than their container, the overflow may be displayed beyond the viewport's start edge, which can't be scrolled to. The `<overflow-position>` value defines whether the alignment mode should be overridden to ensure the content is visible (`safe`) or if the alignment mode must be adhered to (`unsafe`).

This data type is valid for the [align-content](Web-CSS-Reference-Properties-align-content--fd25c475d6.md), [align-items](Web-CSS-Reference-Properties-align-items--a05351cdc5.md), [align-self](Web-CSS-Reference-Properties-align-self--da11feb303.md), [justify-items](Web-CSS-Reference-Properties-justify-items--8fca263948.md) and [justify-self](Web-CSS-Reference-Properties-justify-self--7e5fa3a1f8.md) properties as well as the [place-content](Web-CSS-Reference-Properties-place-content--93cf09b7e3.md), [place-items](Web-CSS-Reference-Properties-place-items--619692e255.md), and [place-self](Web-CSS-Reference-Properties-place-self--9d3a18c4c8.md) shorthand properties.
If omitted, the default overflow alignment is a blend of `safe` and `unsafe`.

## Syntax

```plain
<overflow-position> = unsafe | safe
```

## Values

The following keyword values are represented by the `<overflow-position>` grammar term:

- `safe`
  - : If the size of the [alignment subject](https://developer.mozilla.org/en-US/docs/Glossary/alignment%20subject) overflows the [alignment container](https://developer.mozilla.org/en-US/docs/Glossary/alignment%20container), the alignment subject is instead aligned as if the alignment mode were `start`.

- `unsafe`
  - : Regardless of the relative sizes of the alignment subject and alignment container, the given alignment value is honored.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/overflow-position)

## See also

- Properties that use this data type: [align-content](Web-CSS-Reference-Properties-align-content--fd25c475d6.md), [align-items](Web-CSS-Reference-Properties-align-items--a05351cdc5.md), [align-self](Web-CSS-Reference-Properties-align-self--da11feb303.md), [justify-content](Web-CSS-Reference-Properties-justify-content--63a1418125.md) [justify-items](Web-CSS-Reference-Properties-justify-items--8fca263948.md), [justify-self](Web-CSS-Reference-Properties-justify-self--7e5fa3a1f8.md), [place-content](Web-CSS-Reference-Properties-place-content--93cf09b7e3.md), [place-items](Web-CSS-Reference-Properties-place-items--619692e255.md), and [place-self](Web-CSS-Reference-Properties-place-self--9d3a18c4c8.md)
- Other box alignment data types: [content-distribution](Web-CSS-Reference-Values-content-distribution--4b45d53a60.md), [content-position](Web-CSS-Reference-Values-content-position--856d07f934.md), [baseline-position](Web-CSS-Reference-Values-baseline-position--4e5055ca2f.md), and [self-position](Web-CSS-Reference-Values-self-position--ead081a742.md)
- [CSS box alignment](Web-CSS-Guides-Box_alignment--002ccb327f.md) module
- [CSS flexible box layout](Web-CSS-Guides-Flexible_box_layout--e0fc27343d.md) module
- [CSS grid layout](Web-CSS-Guides-Grid_layout--4bc4fb2e41.md) module
