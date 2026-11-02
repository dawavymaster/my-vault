---
title: MDN — `<self-position>` CSS type
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/self-position
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: d38f55ff88fa2105e21d85af6412f693f9945fdff30491ccd088a5bd2d21e336
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 308
---

# MDN — `<self-position>` CSS type

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Enumerated](../glossary/Glossary-Enumerated--ef6dcec200.md) · [CSS box alignment](Web-CSS-Guides-Box_alignment--002ccb327f.md) · [CSS flexible box layout](Web-CSS-Guides-Flexible_box_layout--e0fc27343d.md) · [CSS grid layout](Web-CSS-Guides-Grid_layout--4bc4fb2e41.md) · [`align-content` CSS property](Web-CSS-Reference-Properties-align-content--fd25c475d6.md) · [`align-items` CSS property](Web-CSS-Reference-Properties-align-items--a05351cdc5.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/self-position) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/values/self-position/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/values/self-position/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-type`
- spec-urls: `https://drafts.csswg.org/css-align/#typedef-self-position`

## Reference text

The **`<self-position>`** [enumerated](../glossary/Glossary-Enumerated--ef6dcec200.md) value data type is used by the [justify-self](Web-CSS-Reference-Properties-justify-self--7e5fa3a1f8.md) and [align-self](Web-CSS-Reference-Properties-align-self--da11feb303.md) properties, and the [place-self](Web-CSS-Reference-Properties-place-self--9d3a18c4c8.md) shorthand, to align the box within its alignment container. It is also used by the [justify-items](Web-CSS-Reference-Properties-justify-items--8fca263948.md) and [align-items](Web-CSS-Reference-Properties-align-items--a05351cdc5.md) properties, and the [place-items](Web-CSS-Reference-Properties-place-items--619692e255.md) shorthand, to specify default values for `justify-self` and `align-self`.

## Syntax

```plain
<self-position> = center | start | end | self-start | self-end | flex-start | flex-end
```

## Values

The following keyword values are represented by the `<self-position>` grammar term:

- `center`
  - : Centers the [alignment subject](https://developer.mozilla.org/en-US/docs/Glossary/alignment%20subject) within its [alignment container](https://developer.mozilla.org/en-US/docs/Glossary/alignment%20container).
- `start`
  - : Aligns the alignment subject flush with the alignment container's start edge.
- `end`
  - : Aligns the alignment subject flush with the alignment container's end edge.
- `self-start`
  - : Aligns the alignment subject flush with the edge of the alignment container corresponding to the alignment subject's start side.
- `self-end`
  - : Aligns the alignment subject flush with the edge of the alignment container corresponding to the alignment subject's end side.
- `flex-start`
  - : In flex layout, aligns the alignment subject flush with the edge of the alignment container corresponding to the flex container's main-start or cross-start side, as appropriate. It is identical to `start` for layout modes other than flex layout.
- `flex-end`
  - : In flex layout, aligns the alignment subject flush with the edge of the alignment container corresponding to the flex container's main-end or cross-end side, as appropriate. Identical to `end` for layout modes other than flex layout.

> [!NOTE]
> The `left` and `right` keywords are excluded from `<self-position>`, despite being valid positional alignment values for the `justify-*` properties ([justify-content](Web-CSS-Reference-Properties-justify-content--63a1418125.md), [justify-self](Web-CSS-Reference-Properties-justify-self--7e5fa3a1f8.md), and [justify-items](Web-CSS-Reference-Properties-justify-items--8fca263948.md)), because they are not allowed in the `align-*` properties ([align-content](Web-CSS-Reference-Properties-align-content--fd25c475d6.md), [align-self](Web-CSS-Reference-Properties-align-self--da11feb303.md), and [align-items](Web-CSS-Reference-Properties-align-items--a05351cdc5.md)). They are instead explicitly included in the `justify-*` properties' grammars.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/self-position)

## See also

- Properties that use this data type: [align-self](Web-CSS-Reference-Properties-align-self--da11feb303.md), [justify-self](Web-CSS-Reference-Properties-justify-self--7e5fa3a1f8.md), [place-self](Web-CSS-Reference-Properties-place-self--9d3a18c4c8.md), [align-items](Web-CSS-Reference-Properties-align-items--a05351cdc5.md), [justify-items](Web-CSS-Reference-Properties-justify-items--8fca263948.md), [place-items](Web-CSS-Reference-Properties-place-items--619692e255.md)
- Other box alignment data types: [baseline-position](Web-CSS-Reference-Values-baseline-position--4e5055ca2f.md), [content-distribution](Web-CSS-Reference-Values-content-distribution--4b45d53a60.md), [overflow-position](Web-CSS-Reference-Values-overflow-position--a90b252077.md), and [content-position](Web-CSS-Reference-Values-content-position--856d07f934.md)
- [CSS box alignment](Web-CSS-Guides-Box_alignment--002ccb327f.md) module
- [CSS flexible box layout](Web-CSS-Guides-Flexible_box_layout--e0fc27343d.md) module
- [CSS grid layout](Web-CSS-Guides-Grid_layout--4bc4fb2e41.md) module
