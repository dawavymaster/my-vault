---
title: MDN — `<content-distribution>` CSS type
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/content-distribution
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: f68f570f930b8e767228f051ae770b82670c46053f29349037c1faed29b04dc9
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 387
---

# MDN — `<content-distribution>` CSS type

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Enumerated](../glossary/Glossary-Enumerated--ef6dcec200.md) · [CSS box alignment](Web-CSS-Guides-Box_alignment--002ccb327f.md) · [CSS flexible box layout](Web-CSS-Guides-Flexible_box_layout--e0fc27343d.md) · [CSS grid layout](Web-CSS-Guides-Grid_layout--4bc4fb2e41.md) · [`align-content` CSS property](Web-CSS-Reference-Properties-align-content--fd25c475d6.md) · [`justify-content` CSS property](Web-CSS-Reference-Properties-justify-content--63a1418125.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/content-distribution) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/values/content-distribution/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/values/content-distribution/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-type`
- spec-urls: `https://drafts.csswg.org/css-align/#typedef-content-distribution`

## Reference text

The **`<content-distribution>`** [enumerated](../glossary/Glossary-Enumerated--ef6dcec200.md) value type is used by [justify-content](Web-CSS-Reference-Properties-justify-content--63a1418125.md) and [align-content](Web-CSS-Reference-Properties-align-content--fd25c475d6.md) properties, and the [place-content](Web-CSS-Reference-Properties-place-content--93cf09b7e3.md) shorthand, to distribute a container's extra space among its [alignment subjects](https://developer.mozilla.org/en-US/docs/Glossary/alignment%20subject).

## Syntax

```plain
<content-distribution> = space-between | space-around | space-evenly | stretch
```

## Values

The following keyword values are represented by the `<content-distribution>` grammar term:

- `space-between`
  - : Evenly distributes the [alignment subject](https://developer.mozilla.org/en-US/docs/Glossary/alignment%20subject) within the [alignment container](https://developer.mozilla.org/en-US/docs/Glossary/alignment%20container). The first item is placed flush with the start edge of the alignment container, the last item subject is placed flush with the end edge of the alignment container, and the remaining items are evenly distributed so that the spacing between any two adjacent items is the same. The default fallback alignment for `space-between` is `safe flex-start` for flex layout, and `start` otherwise. If there is only one item, the item will be flush with the start edge.

- `space-around`
  - : The items are evenly distributed in the container, with a half-size space on either end. The spacing between any two adjacent items is the same, and the spacing before the first and after the last items is half the size of the other spacing. The default fallback alignment for `space-around` is `safe center`. If the container has only one child, the item will be centered.

- `space-evenly`
  - : The items are evenly distributed in the container, with a full-size space on either end. The spacing between any two adjacent items, before the first item, and after the last item, are all the same. The default fallback alignment for `space-evenly` is `safe center`. If the container has only one child, the item will be centered.

- `stretch`
  - : If the combined size of the items is less than the size of the container, any items that can grow will have their size increased equally (not proportionally), while still respecting the constraints imposed by [max-height](Web-CSS-Reference-Properties-max-height--465bc59496.md), [max-width](Web-CSS-Reference-Properties-max-width--b49537626f.md), or equivalent functionality, so that the combined size of the items exactly fills the container. The default fallback alignment for `stretch` is `flex-start` in flexbox, and `start` in other layout modes. If there is only one item, and that item can grow, it will grow to fill the container.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/content-distribution)

## See also

- Properties that use this data type: [align-content](Web-CSS-Reference-Properties-align-content--fd25c475d6.md), [justify-content](Web-CSS-Reference-Properties-justify-content--63a1418125.md), [place-content](Web-CSS-Reference-Properties-place-content--93cf09b7e3.md)
- Other box alignment data types: [baseline-position](Web-CSS-Reference-Values-baseline-position--4e5055ca2f.md), [content-position](Web-CSS-Reference-Values-content-position--856d07f934.md), [overflow-position](Web-CSS-Reference-Values-overflow-position--a90b252077.md), and [self-position](Web-CSS-Reference-Values-self-position--ead081a742.md)
- [CSS box alignment](Web-CSS-Guides-Box_alignment--002ccb327f.md) module
- [CSS flexible box layout](Web-CSS-Guides-Flexible_box_layout--e0fc27343d.md) module
- [CSS grid layout](Web-CSS-Guides-Grid_layout--4bc4fb2e41.md) module
