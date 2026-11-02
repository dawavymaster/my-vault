---
title: MDN — Grid Axis
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Glossary/Grid_Axis
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: a3100fd4278c60ee97a4a8389fcb93ad122cdb79b896bf02ccb434fee94637cc
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 245
---

# MDN — Grid Axis

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSS box alignment](../web-css/Web-CSS-Guides-Box_alignment--002ccb327f.md) · [Box alignment in grid layout](../web-css/Web-CSS-Guides-Box_alignment-In_grid_layout--764d808a9f.md) · [Basic concepts of grid layout](../web-css/Web-CSS-Guides-Grid_layout-Basic_concepts--8380416561.md) · [Grids, logical values, and writing modes](../web-css/Web-CSS-Guides-Grid_layout-Logical_values_and_writing_modes--d956d1d2cc.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Glossary/Grid_Axis) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/glossary/grid_axis/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/glossary/grid_axis/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `glossary-definition`

## Reference text

CSS grid layout is a two-dimensional layout method enabling the laying out of content in _rows_ and _columns_. Therefore in any grid we have two axes. The _block or column axis_, and the _inline or row axis_.

It is along these axes that items can be aligned and justified using the properties defined in the [Box Alignment specification](../web-css/Web-CSS-Guides-Box_alignment--002ccb327f.md).

The _inline axis_ (also called row axis, or main axis) is the direction along which regular text flows. The _block axis_ (also called column axis, or cross axis) is the axis used when laying out blocks of text. The physical direction of these axes can change according to the [writing mode](../web-css/Web-CSS-Guides-Grid_layout-Logical_values_and_writing_modes--d956d1d2cc.md) of the document.

For example, if you are writing left to right, top to bottom (like typical English prose), then the individual characters are placed along the inline axis, which runs from left to right.

[Source image: Diagram showing the inline axis in CSS grid layout.](https://developer.mozilla.org/en-US/docs/Glossary/Grid_Axis/7_inline_axis.png)

And, if the text contains multiple lines, these lines are placed along the block axis, which runs from top to bottom.

[Source image: Diagram showing the block axis in CSS grid layout.](https://developer.mozilla.org/en-US/docs/Glossary/Grid_Axis/7_block_axis.png)

## See also

- [Basic concepts of grid layout](../web-css/Web-CSS-Guides-Grid_layout-Basic_concepts--8380416561.md)
- [Box alignment in grid layout](../web-css/Web-CSS-Guides-Box_alignment-In_grid_layout--764d808a9f.md)
- [Grids, logical values and writing modes](../web-css/Web-CSS-Guides-Grid_layout-Logical_values_and_writing_modes--d956d1d2cc.md)
