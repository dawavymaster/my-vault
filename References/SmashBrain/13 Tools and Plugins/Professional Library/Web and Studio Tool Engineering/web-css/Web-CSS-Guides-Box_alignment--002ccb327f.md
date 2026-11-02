---
title: MDN — CSS box alignment
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Box_alignment
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 7071423e664dd98f354225e6e0fa7a4babd6c5b91c2949bcb6b3181ed4d8692e
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 429
---

# MDN — CSS box alignment

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Box alignment for block, absolutely positioned, and table layouts](Web-CSS-Guides-Box_alignment-In_block_abspos_tables--f212c148a9.md) · [Box alignment in flexbox](Web-CSS-Guides-Box_alignment-In_flexbox--4c2696d4de.md) · [Box alignment in grid layout](Web-CSS-Guides-Box_alignment-In_grid_layout--764d808a9f.md) · [Box alignment in multi-column layout](Web-CSS-Guides-Box_alignment-In_multi-column_layout--d3793fa85c.md) · [CSS box alignment overview](Web-CSS-Guides-Box_alignment-Overview--ea8d6e6f02.md) · [CSS display](Web-CSS-Guides-Display--e14f15843d.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Box_alignment) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/guides/box_alignment/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/guides/box_alignment/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-module`
- spec-urls: `https://drafts.csswg.org/css-align/`

## Reference text

The **CSS box alignment** module specifies CSS features relating to the alignment of boxes within their containers. It defines the alignment of the various CSS box layout models including block layout, table layout, flexible box layout (flexbox), and grid layout, creating a consistent alignment method across all of CSS.

The module details alignment terminology, enabling alignment properties to be used in multiple layout modules, rather than limited to a particular layout method.

Alignment is linked to writing modes in that when we align an item we do not consider whether we are aligning it to the physical dimensions of top, right, bottom, and left. Instead, we describe alignment in terms of the start and end of the particular dimension we are working with. This ensures that alignment works in the same way whichever writing mode the document has.

The alignment of text and inline-level content is defined in [CSS text module](Web-CSS-Guides-Text--f85f254c2a.md) and [CSS inline module](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Inline_layout), respectively.

## Reference

### CSS Properties

- [align-content](Web-CSS-Reference-Properties-align-content--fd25c475d6.md)
- [align-items](Web-CSS-Reference-Properties-align-items--a05351cdc5.md)
- [align-self](Web-CSS-Reference-Properties-align-self--da11feb303.md)
- [justify-content](Web-CSS-Reference-Properties-justify-content--63a1418125.md)
- [justify-items](Web-CSS-Reference-Properties-justify-items--8fca263948.md)
- [justify-self](Web-CSS-Reference-Properties-justify-self--7e5fa3a1f8.md)
- [place-content](Web-CSS-Reference-Properties-place-content--93cf09b7e3.md)
- [place-items](Web-CSS-Reference-Properties-place-items--619692e255.md)
- [place-self](Web-CSS-Reference-Properties-place-self--9d3a18c4c8.md)

### Data types

- [baseline-position](Web-CSS-Reference-Values-baseline-position--4e5055ca2f.md)
- [content-distribution](Web-CSS-Reference-Values-content-distribution--4b45d53a60.md)
- [content-position](Web-CSS-Reference-Values-content-position--856d07f934.md)
- [overflow-position](Web-CSS-Reference-Values-overflow-position--a90b252077.md)
- [self-position](Web-CSS-Reference-Values-self-position--ead081a742.md)

### Terms and definitions

- [Alignment container](https://developer.mozilla.org/en-US/docs/Glossary/Alignment%20container)
- [Alignment subject](https://developer.mozilla.org/en-US/docs/Glossary/Alignment%20subject)
- [Baseline alignment](Web-CSS-Guides-Box_alignment-Overview--ea8d6e6f02.md)
- [Distributed alignment](Web-CSS-Guides-Box_alignment-Overview--ea8d6e6f02.md)
- [Fallback alignment](https://developer.mozilla.org/en-US/docs/Glossary/Fallback%20alignment)
- [Positional alignment](Web-CSS-Guides-Box_alignment-Overview--ea8d6e6f02.md)

## Guides

- [Box alignment overview](Web-CSS-Guides-Box_alignment-Overview--ea8d6e6f02.md)
  - : Overview of the general concepts found in the CSS box alignment module.

- [Box alignment in flexbox](Web-CSS-Guides-Box_alignment-In_flexbox--4c2696d4de.md)
  - : How box alignment works in the context of flexbox.

- [Box alignment in CSS grid layout](Web-CSS-Guides-Box_alignment-In_grid_layout--764d808a9f.md)
  - : How box alignment works in the context of grid layout.

- [Box alignment in multiple-column layout](Web-CSS-Guides-Box_alignment-In_multi-column_layout--d3793fa85c.md)
  - : How box alignment works in the context of multi-column layout.

- [Box alignment for block, absolutely positioned and table layout](Web-CSS-Guides-Box_alignment-In_block_abspos_tables--f212c148a9.md)
  - : How box alignment works in the context of block layout, including floated, positioned, and table elements.

## Related concepts

- [alignment-baseline](Web-CSS-Reference-Properties-alignment-baseline--bc75ffa99d.md)
- [dominant-baseline](Web-CSS-Reference-Properties-dominant-baseline--8f67246ee3.md)
- [scroll-snap-align](Web-CSS-Reference-Properties-scroll-snap-align--391483bab6.md)
- SVG [dominant-baseline](../web-svg/Web-SVG-Reference-Attribute-dominant-baseline--6886518c9c.md) attribute
- [Cross axis](https://developer.mozilla.org/en-US/docs/Glossary/Cross%20axis)
- [Main axis](https://developer.mozilla.org/en-US/docs/Glossary/Main%20axis)

[CSS gaps](Web-CSS-Guides-Gaps--a6854bc75f.md) module

- [column-gap](Web-CSS-Reference-Properties-column-gap--aabc9e1304.md)
- [gap](Web-CSS-Reference-Properties-gap--19bf0cc7a8.md)
- [row-gap](Web-CSS-Reference-Properties-row-gap--00c22a8680.md)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Box_alignment)

## See also

- [Basic concepts of flexbox](Web-CSS-Guides-Flexible_box_layout-Basic_concepts--045069fbb6.md)
- [Aligning items in a flex container](Web-CSS-Guides-Flexible_box_layout-Aligning_items--cd42585023.md)
- [Box alignment in grid layout](Web-CSS-Guides-Box_alignment-In_grid_layout--764d808a9f.md)
- [CSS display](Web-CSS-Guides-Display--e14f15843d.md) module
- [CSS flexible box layout](Web-CSS-Guides-Flexible_box_layout--e0fc27343d.md) module
- [CSS grid layout](Web-CSS-Guides-Grid_layout--4bc4fb2e41.md) module
