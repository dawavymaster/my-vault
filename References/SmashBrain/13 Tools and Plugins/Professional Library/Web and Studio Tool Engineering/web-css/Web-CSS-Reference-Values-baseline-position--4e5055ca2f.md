---
title: MDN — `<baseline-position>` CSS type
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/baseline-position
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 142cf95f9e7c3c55d20ff0ce6607bfd901949c2fb599077efe39cc2cbeca2e43
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 233
---

# MDN — `<baseline-position>` CSS type

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Enumerated](../glossary/Glossary-Enumerated--ef6dcec200.md) · [CSS box alignment](Web-CSS-Guides-Box_alignment--002ccb327f.md) · [CSS flexible box layout](Web-CSS-Guides-Flexible_box_layout--e0fc27343d.md) · [CSS grid layout](Web-CSS-Guides-Grid_layout--4bc4fb2e41.md) · [`align-content` CSS property](Web-CSS-Reference-Properties-align-content--fd25c475d6.md) · [`align-items` CSS property](Web-CSS-Reference-Properties-align-items--a05351cdc5.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/baseline-position) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/values/baseline-position/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/values/baseline-position/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-type`
- spec-urls: `https://drafts.csswg.org/css-align/#typedef-baseline-position`

## Reference text

The **`<baseline-position>`** [enumerated](../glossary/Glossary-Enumerated--ef6dcec200.md) value type represents the `baseline` keyword values and `first` and `last` modifiers, used for the [align-content](Web-CSS-Reference-Properties-align-content--fd25c475d6.md), [align-items](Web-CSS-Reference-Properties-align-items--a05351cdc5.md), [align-self](Web-CSS-Reference-Properties-align-self--da11feb303.md), [justify-items](Web-CSS-Reference-Properties-justify-items--8fca263948.md) and [justify-self](Web-CSS-Reference-Properties-justify-self--7e5fa3a1f8.md) properties as well as the [place-content](Web-CSS-Reference-Properties-place-content--93cf09b7e3.md), [place-items](Web-CSS-Reference-Properties-place-items--619692e255.md), and [place-self](Web-CSS-Reference-Properties-place-self--9d3a18c4c8.md) shorthand properties.

The `first` and `last` values give a box a baseline alignment preference, defaulting to `first` if the modifier is omitted.

## Syntax

```plain
<baseline-position> = [ first | last ]? && baseline
```

## Values

The `<baseline-position>` enumerated value type is specified using an optional `first` or `last` modifier with the `baseline` value. If a box does not belong to a shared alignment context, then the fallback alignment is used. The fallback alignment is also used to align the baseline-sharing group within its [alignment container](https://developer.mozilla.org/en-US/docs/Glossary/alignment%20container).

- `baseline`
  - : Computes to `first baseline`, as defined below.

- `first baseline`
  - : Aligns the alignment baseline of the box's first baseline set with the corresponding baseline of its baseline-sharing group. The fallback alignment is `safe self-start` for self-alignment or `safe start` for content distribution.

- `last baseline`
  - : Aligns the alignment baseline of the box's last baseline set with the corresponding baseline of its baseline-sharing group. The fallback alignment is `safe self-end` for self-alignment or `safe end` for content distribution.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/baseline-position)

## See also

- Properties that use this data type: [align-content](Web-CSS-Reference-Properties-align-content--fd25c475d6.md), [align-items](Web-CSS-Reference-Properties-align-items--a05351cdc5.md), [align-self](Web-CSS-Reference-Properties-align-self--da11feb303.md), [justify-items](Web-CSS-Reference-Properties-justify-items--8fca263948.md), [justify-self](Web-CSS-Reference-Properties-justify-self--7e5fa3a1f8.md), [place-content](Web-CSS-Reference-Properties-place-content--93cf09b7e3.md), [place-items](Web-CSS-Reference-Properties-place-items--619692e255.md), and [place-self](Web-CSS-Reference-Properties-place-self--9d3a18c4c8.md)
- Other box alignment data types: [content-distribution](Web-CSS-Reference-Values-content-distribution--4b45d53a60.md), [content-position](Web-CSS-Reference-Values-content-position--856d07f934.md), [overflow-position](Web-CSS-Reference-Values-overflow-position--a90b252077.md), and [self-position](Web-CSS-Reference-Values-self-position--ead081a742.md)
- [CSS box alignment](Web-CSS-Guides-Box_alignment--002ccb327f.md) module
- [CSS flexible box layout](Web-CSS-Guides-Flexible_box_layout--e0fc27343d.md) module
- [CSS grid layout](Web-CSS-Guides-Grid_layout--4bc4fb2e41.md) module
