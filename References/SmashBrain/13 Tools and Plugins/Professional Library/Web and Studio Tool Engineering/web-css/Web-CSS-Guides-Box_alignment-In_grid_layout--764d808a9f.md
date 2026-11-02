---
title: MDN — Box alignment in grid layout
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Box_alignment/In_grid_layout
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: f7b2ad4f7bc53583e60d90a49a277cc15a025ffba9ac3c452963b0a69306a5b3
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 674
---

# MDN — Box alignment in grid layout

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSS box alignment](Web-CSS-Guides-Box_alignment--002ccb327f.md) · [Box alignment for block, absolutely positioned, and table layouts](Web-CSS-Guides-Box_alignment-In_block_abspos_tables--f212c148a9.md) · [Box alignment in flexbox](Web-CSS-Guides-Box_alignment-In_flexbox--4c2696d4de.md) · [Box alignment in multi-column layout](Web-CSS-Guides-Box_alignment-In_multi-column_layout--d3793fa85c.md) · [CSS box alignment overview](Web-CSS-Guides-Box_alignment-Overview--ea8d6e6f02.md) · [CSS grid layout](Web-CSS-Guides-Grid_layout--4bc4fb2e41.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Box_alignment/In_grid_layout) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/guides/box_alignment/in_grid_layout/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/guides/box_alignment/in_grid_layout/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `guide`

## Reference text

The [CSS box alignment](Web-CSS-Guides-Box_alignment--002ccb327f.md) module details how alignment works in various layout methods. On this page, we explore how box alignment works in the context of [CSS grid layout](Web-CSS-Guides-Grid_layout--4bc4fb2e41.md).

As this guide aims to detail things which are specific to CSS grid layout and Box Alignment, it should be read in conjunction with the [box alignment overview](Web-CSS-Guides-Box_alignment-Overview--ea8d6e6f02.md) guide, which details the common features of box alignment across layout methods.

## Basic example

In this example using [grid layout](Web-CSS-Guides-Grid_layout-Basic_concepts--8380416561.md), there is extra space in the [grid container](https://developer.mozilla.org/en-US/docs/Glossary/grid%20container) after laying out the fixed-width tracks on the inline [main axis](https://developer.mozilla.org/en-US/docs/Glossary/main%20axis). This space is distributed using [justify-content](Web-CSS-Reference-Properties-justify-content--63a1418125.md). On the block [cross axis](https://developer.mozilla.org/en-US/docs/Glossary/cross%20axis) the alignment of the items inside their grid areas is controlled with [align-items](Web-CSS-Reference-Properties-align-items--a05351cdc5.md). The first item overrides the `align-items` value set on the group by setting [align-self](Web-CSS-Reference-Properties-align-self--da11feb303.md) to `center`.

```html live-sample___grid-align-items
<div class="box">
  <div>One</div>
  <div>Two</div>
  <div>Three <br />has <br />extra <br />text</div>
  <div>Four</div>
  <div>Five</div>
  <div>Six</div>
</div>
```

```css hidden live-sample___grid-align-items
body {
  font-family: sans-serif;
}
.box > * {
  padding: 20px;
  border: 2px solid rgb(96 139 168);
  border-radius: 5px;
  background-color: rgb(96 139 168 / 0.2);
}
```

```css live-sample___grid-align-items
.box {
  display: grid;
  grid-template-columns: 120px 120px 120px;
  align-items: start;
  justify-content: space-between;
  border: 2px dotted rgb(96 139 168);
}

.box :first-child {
  align-self: center;
}
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Box_alignment/In_grid_layout)

## Grid axes

As a two-dimensional layout method, when working with grid layout we always have two axes on which to align our items. We have access to all of the box alignment properties to help us achieve this.

The inline axis is the axis that corresponds to the direction that words in a sentence would run in the writing mode used. Therefore, in a horizontal language such as English or Arabic, the inline direction runs horizontally. Should you be in a vertical writing mode, the inline axis will run vertically.

[Source image: Inline axes are horizontal.](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Box_alignment/In_grid_layout/inline_axis.png)

To align things on the inline axis you use the properties that start with `justify-`: [justify-content](Web-CSS-Reference-Properties-justify-content--63a1418125.md), [justify-items](Web-CSS-Reference-Properties-justify-items--8fca263948.md) and [justify-self](Web-CSS-Reference-Properties-justify-self--7e5fa3a1f8.md).

The block axis crosses the inline axis in the direction that blocks are displayed down the page — for example, paragraphs in English are displayed one below the other vertically. This is the block dimension.

To align things on the block axis you use the properties that start with `align-`, [align-content](Web-CSS-Reference-Properties-align-content--fd25c475d6.md), [align-items](Web-CSS-Reference-Properties-align-items--a05351cdc5.md) and [align-self](Web-CSS-Reference-Properties-align-self--da11feb303.md).

[Source image: The block axes are vertical.](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Box_alignment/In_grid_layout/block_axis.png)

## Self alignment

These properties deal with aligning the item inside the grid area it is placed into:

- [justify-self](Web-CSS-Reference-Properties-justify-self--7e5fa3a1f8.md)
- [align-self](Web-CSS-Reference-Properties-align-self--da11feb303.md)
- [place-self](Web-CSS-Reference-Properties-place-self--9d3a18c4c8.md)
- [justify-items](Web-CSS-Reference-Properties-justify-items--8fca263948.md)
- [align-items](Web-CSS-Reference-Properties-align-items--a05351cdc5.md)
- [place-items](Web-CSS-Reference-Properties-place-items--619692e255.md)

The `*-items` properties, `align-items` and `justify-items`, are applied to the grid container and set alignment for all grid items as a group. The `*-self` properties, `align-self` and `justify-self`, are instead set on grid items. This means that you can set alignment on all grid items, and then override any items that need a different alignment by applying the `align-self` or `justify-self` property to the rules for the individual grid items.

The initial value for `align-items` and `justify-items` is `stretch`, and the initial value for `align-self` and `justify-self` is `auto`, so the item will stretch over the entire grid area. The exception to this rule is where the item has an intrinsic [aspect ratio](https://developer.mozilla.org/en-US/docs/Glossary/aspect%20ratio), for example an image. In this case the item will be aligned to `start` in both dimensions in order that the image is not distorted.

## Content alignment

These properties deal with aligning the tracks of the grid when there is extra space to distribute:

- [justify-content](Web-CSS-Reference-Properties-justify-content--63a1418125.md)
- [align-content](Web-CSS-Reference-Properties-align-content--fd25c475d6.md)
- [place-content](Web-CSS-Reference-Properties-place-content--93cf09b7e3.md)

This scenario will occur if the tracks that you have defined total less than the total width of the grid container.

## Gap and legacy grid-gap properties

These properties define the spacing between grid items within a grid container:

- [row-gap](Web-CSS-Reference-Properties-row-gap--00c22a8680.md)
- [column-gap](Web-CSS-Reference-Properties-column-gap--aabc9e1304.md)
- [gap](Web-CSS-Reference-Properties-gap--19bf0cc7a8.md)

The grid specification originally contained the definition for the properties [grid-row-gap](Web-CSS-Reference-Properties-row-gap--00c22a8680.md), [grid-column-gap](Web-CSS-Reference-Properties-column-gap--aabc9e1304.md) and [grid-gap](Web-CSS-Reference-Properties-gap--19bf0cc7a8.md). These have since been moved into the Box Alignment specification and aliased to [row-gap](Web-CSS-Reference-Properties-row-gap--00c22a8680.md), [column-gap](Web-CSS-Reference-Properties-column-gap--aabc9e1304.md), and [gap](Web-CSS-Reference-Properties-gap--19bf0cc7a8.md). This allows them to be used for other layout methods where a gap between items makes sense.

## See also

- [CSS box alignment](Web-CSS-Guides-Box_alignment--002ccb327f.md) module
- [Box alignment overview](Web-CSS-Guides-Box_alignment-Overview--ea8d6e6f02.md)
- [Box alignment in flexbox](Web-CSS-Guides-Box_alignment-In_flexbox--4c2696d4de.md)
- [Box alignment in multiple-column layout](Web-CSS-Guides-Box_alignment-In_multi-column_layout--d3793fa85c.md)
- [Box alignment for block, absolutely positioned, and table layouts](Web-CSS-Guides-Box_alignment-In_block_abspos_tables--f212c148a9.md)
- [Aligning items in CSS grid layout](Web-CSS-Guides-Grid_layout-Box_alignment--e046ba9b0f.md)
