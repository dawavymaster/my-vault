---
title: MDN — CSS box alignment overview
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Box_alignment/Overview
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 361925c65876d866c4dfb05e89dbe2a2cb918797f2e681d9fd6fc4bd28e603b2
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 1852
---

# MDN — CSS box alignment overview

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSS box alignment](Web-CSS-Guides-Box_alignment--002ccb327f.md) · [Box alignment for block, absolutely positioned, and table layouts](Web-CSS-Guides-Box_alignment-In_block_abspos_tables--f212c148a9.md) · [Box alignment in flexbox](Web-CSS-Guides-Box_alignment-In_flexbox--4c2696d4de.md) · [Box alignment in grid layout](Web-CSS-Guides-Box_alignment-In_grid_layout--764d808a9f.md) · [Box alignment in multi-column layout](Web-CSS-Guides-Box_alignment-In_multi-column_layout--d3793fa85c.md) · [CSS display](Web-CSS-Guides-Display--e14f15843d.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Box_alignment/Overview) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/guides/box_alignment/overview/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/guides/box_alignment/overview/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `guide`

## Reference text

The [CSS box alignment](Web-CSS-Guides-Box_alignment--002ccb327f.md) module specifies CSS features that relate to the alignment of boxes in the various CSS box layout models. The module aims to create a consistent method of alignment across all of CSS. The CSS box alignment properties provide full horizontal and vertical alignment capabilities.

This guide details the general concepts found in this module. Additional guides provide more information on box alignment in [flexbox](Web-CSS-Guides-Box_alignment-In_flexbox--4c2696d4de.md), [grid layout](Web-CSS-Guides-Box_alignment-In_grid_layout--764d808a9f.md), [multiple-column layout](Web-CSS-Guides-Box_alignment-In_multi-column_layout--d3793fa85c.md), and [block, absolutely positioned and table layout](Web-CSS-Guides-Box_alignment-In_block_abspos_tables--f212c148a9.md). Alignment of text is covered by the [CSS text](Web-CSS-Guides-Text--f85f254c2a.md) and [CSS inline layout](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Inline_layout) modules.

## Key concepts and terminology

The specification details some alignment terminology to make it easier to discuss these alignment properties outside their implementation within a particular layout method. There are also some key concepts which are common to all layout methods.

### Relationship to writing modes

Alignment is linked to writing modes in that when we align an item we do not consider whether we are aligning it to the physical dimensions of top, right, bottom and left. Instead we describe alignment in terms of the start and end of the particular dimension we are working with. This ensures that alignment works in the same way whichever writing mode the document has.

### Two dimensions of alignment

When using the box alignment properties you will align content on one of two axes — the inline (or main) axis, and the block (or cross) axis. The inline axis is the axis along which words in a sentence flow in the writing mode being used. For English, for example, the inline axis is horizontal. The block axis is the axis along which blocks, such as paragraph elements, are laid out; it runs across the Inline axis.

[Source image: Inline axis is the left / right, or horizontal, direction. Block axis is vertical, or top / bottom.](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Box_alignment/Overview/two-axes.png)

When aligning items on the inline axis you will use the properties that begin with `justify-`:

- [justify-items](Web-CSS-Reference-Properties-justify-items--8fca263948.md)
- [justify-self](Web-CSS-Reference-Properties-justify-self--7e5fa3a1f8.md)
- [justify-content](Web-CSS-Reference-Properties-justify-content--63a1418125.md)

When aligning items on the block axis you will use the properties that begin with `align-`:

- [align-items](Web-CSS-Reference-Properties-align-items--a05351cdc5.md)
- [align-self](Web-CSS-Reference-Properties-align-self--da11feb303.md)
- [align-content](Web-CSS-Reference-Properties-align-content--fd25c475d6.md)

Flexbox adds an additional complication in that the above is true when [flex-direction](Web-CSS-Reference-Properties-flex-direction--fdb55e33d7.md) is set to `row`. The properties are swapped when flexbox is set to `column`. Therefore, when working with flexbox it is generally easier to think about the main and cross axis rather than inline and block. The `justify-` properties are always used to align on the main axis, the `align-` properties on the cross axis.

### The alignment subject

The **[alignment subject](https://developer.mozilla.org/en-US/docs/Glossary/alignment%20subject)** is the thing that is being aligned. For `justify-self` or `align-self`, or when setting these values as a group with `justify-items` or `align-items`, this will be the margin box of the element that this property is being used on. The `justify-content` and `align-content` properties differ per layout method.

### The alignment container

The **[alignment container](https://developer.mozilla.org/en-US/docs/Glossary/alignment%20container)** is the box the subject is being aligned inside. This will typically be the alignment subject's containing block. An alignment container may contain one or many alignment subjects.

The below image shows an alignment container with two alignment subjects inside.

[Source image: A box containing two rectangles of the same width but different heights. The two rectangles are top aligned, meaning they both have their top lines about 10px inside the top of the box in which they are contained.](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Box_alignment/Overview/align-container-subjects.png)

## Types of alignment

There are three different types of alignment that the specification details; these use keyword values.

- [Positional alignment](#positional_alignment)
- [Baseline alignment](#baseline_alignment)
- [Distributed alignment](#distributed_alignment)

### Positional alignment

**Positional alignment** is the position of an alignment subject with relation to its alignment container. The positional alignment keyword values are defined for positional alignment, and can be used as values for content alignment with `justify-content` and `align-content` and also for self alignment with `justify-self` and `align-self`.

- `center`
- `start`
- `end`
- `self-start`
- `self-end`
- `flex-start` for flexbox only
- `flex-end` for flexbox only
- `left`
- `right`

Other than the physical values of `left` and `right`, which relate to physical attributes of the screen, all of the other values, the [self-position](Web-CSS-Reference-Values-self-position--ead081a742.md) and [content-position](Web-CSS-Reference-Values-content-position--856d07f934.md) values, are logical values and relate to the writing mode of the content.

For example, when working in CSS grid layout, if you are working in English and set `justify-content` to `start` this will move the items in the inline dimension to the start, which will be the left as sentences in English start on the left-hand side of the page. If you were using Arabic, a right-to-left language, then the same value of `start` would result in the items moving to the right, as sentences in Arabic start on the right-hand side of the page.

[Source image: There are two boxes, each with 3 children of differing heights but similar widths. The first box has three children with the letters A, B, and C. These three boxes are all aligned to the left. The second box has three children with arabic letters in them. Those three boxes are all aligned to the right.](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Box_alignment/Overview/writing-mode-start.png)

Both have `justify-content: start`, but the location of the two starts is different because of the writing mode.

### Baseline alignment

**Baseline alignment** is the relationship among the baselines of multiple alignment subjects within an alignment context. The Baseline alignment [baseline-position](Web-CSS-Reference-Values-baseline-position--4e5055ca2f.md) keywords are used to align the baselines of boxes across a group of alignment subjects. They can be used as values for content alignment with `justify-content` and `align-content` and self-alignment with `justify-self` and `align-self`.

- `baseline`
- `first baseline`
- `last baseline`

Baseline content alignment — specifying a baseline alignment value for `justify-content` or `align-content` — works in layout methods that lay items out in rows. The alignment subjects are baseline aligned against each other by adding padding inside the boxes.

Baseline self-alignment shifts the boxes to align by baseline by adding a margin outside the boxes. Self-alignment is done for singular boxes using `justify-self` or `align-self`, or for groups of boxes using `justify-items` and `align-items`.

### Distributed alignment

**Distributed alignment** defines alignment as a distribution of space among alignment subjects. The distributed alignment [content-distribution](Web-CSS-Reference-Values-content-distribution--4b45d53a60.md) keywords are used with the `align-content` and `justify-content` properties. These keywords define what happens to any additional space after alignment subjects have been displayed. The values are as follows:

- `stretch`
- `space-between`
- `space-around`
- `space-evenly`

For example, in Flex Layout items are aligned with `flex-start` initially. Working in a horizontal top-to-bottom writing mode (with a language such as English), with `flex-direction` set to `row`, the items start on the far left, and any available space after displaying the items is placed after them.

[Source image: Three rectangles of different widths are inside a box. They are all aligned to the left side of the containing box, with about 10px between them, and 10px between the left side of the first rectangle and the parent container.](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Box_alignment/Overview/justify-content-start.png)

If you set `justify-content: space-between` on the flex container, the available space is now shared out and placed between the items.

[Source image: Three rectangles of different widths are inside a box. The first rectangle is aligned to the left side of the containing box, the third rectangle is aligned right, and the middle rectangle is equally spaced between the first and last.](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Box_alignment/Overview/justify-content-space-between.png)

For these keywords to take effect, space is required along the dimension in which you wish to align the items. With no space, there is nothing to distribute.

### Basic examples

The following examples demonstrate how some of the box alignment properties are applied in [Grid](Web-CSS-Guides-Grid_layout--4bc4fb2e41.md) and [Flexbox](Web-CSS-Guides-Flexible_box_layout--e0fc27343d.md).

#### CSS grid layout alignment example

In this grid layout example, there is extra space in the grid container after laying out the fixed-width tracks on the inline (main) axis. This space is distributed using [justify-content](Web-CSS-Reference-Properties-justify-content--63a1418125.md). On the block (cross) axis, the alignment of the items inside their grid areas is controlled with [align-items](Web-CSS-Reference-Properties-align-items--a05351cdc5.md). The first item overrides the `align-items` value set on the group by setting [align-self](Web-CSS-Reference-Properties-align-self--da11feb303.md) to `center`.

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
  font: 1.2em sans-serif;
}

.box {
  border: 2px dotted rgb(96 139 168);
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
}

.box :first-child {
  align-self: center;
}
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Box_alignment/Overview)

#### Flexbox Alignment Example

In this example, three flex items are aligned on the main axis using `justify-content` and on the cross axis using `align-items`. The first item overrides the `align-items` set on the group by setting `align-self` to `center`.

```html live-sample___flex-align-items
<div class="box">
  <div>One</div>
  <div>Two</div>
  <div>Three <br />has <br />extra <br />text</div>
</div>
```

```css hidden live-sample___flex-align-items
body {
  font: 1.2em sans-serif;
}

.box {
  border: 2px dotted rgb(96 139 168);
}

.box > * {
  padding: 20px;
  border: 2px solid rgb(96 139 168);
  border-radius: 5px;
  background-color: rgb(96 139 168 / 0.2);
}
```

```css live-sample___flex-align-items
.box {
  display: flex;
  align-items: flex-start;
  justify-content: space-between;
}

.box :first-child {
  align-self: center;
}
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Box_alignment/Overview)

## Overflow alignment

The [overflow-position](Web-CSS-Reference-Values-overflow-position--a90b252077.md) keywords `safe` and `unsafe` help define behavior when an alignment subject is larger than the alignment container. The `safe` keyword will align to `start` in the case of a specified alignment causing an overflow, the aim being to avoid "data loss" where part of the item is outside the boundaries of the alignment container and can't be scrolled to.

If you specify `unsafe` then the alignment will be honored even if it would cause such data loss.

## Gaps between boxes

The box alignment specification also includes the `gap`, `row-gap`, and `column-gap` properties. These properties enable the setting of a consistent gap between items in a row or column, in any layout method which has items arranged in this way.

The `gap` property is a shorthand for `row-gap` and `column-gap`, which allows us to set these properties at once:

- [row-gap](Web-CSS-Reference-Properties-row-gap--00c22a8680.md)
- [column-gap](Web-CSS-Reference-Properties-column-gap--aabc9e1304.md)
- [gap](Web-CSS-Reference-Properties-gap--19bf0cc7a8.md)

In the below example, a grid layout uses the `gap` shorthand to set a `10px` gap between row tracks, and a `2em` gap between column tracks.

```html live-sample___grid-gap
<div class="box">
  <div>One</div>
  <div>Two</div>
  <div>Three</div>
  <div>Four</div>
  <div>Five</div>
  <div>Six</div>
</div>
```

```css hidden live-sample___grid-gap
body {
  font: 1.2em sans-serif;
}

.box {
  border: 2px dotted rgb(96 139 168);
}

.box > * {
  padding: 20px;
  border: 2px solid rgb(96 139 168);
  border-radius: 5px;
  background-color: rgb(96 139 168 / 0.2);
}
```

```css live-sample___grid-gap
.box {
  display: grid;
  grid-template-columns: 1fr 1fr 1fr;
  gap: 10px 2em;
}

.box :first-child {
  align-self: center;
}
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Box_alignment/Overview)

Early grid implementations included `gap` properties prefixed with `grid-`. All browsers support the unprefixed properties, though you may see the following properties in a code-base: [grid-row-gap](Web-CSS-Reference-Properties-row-gap--00c22a8680.md), [grid-column-gap](Web-CSS-Reference-Properties-column-gap--aabc9e1304.md), and [grid-gap](Web-CSS-Reference-Properties-gap--19bf0cc7a8.md). The prefixed versions are aliases of the unprefixed ones.

Be aware that other things may increase the visual gap displayed, for example using the space distribution keywords or adding margins to items.

## Box-alignment by layout type

As the CSS box alignment properties are implemented differently depending on the specification they interact with, refer to the following guides for details of how to use the alignment properties with each layout type:

- [Box alignment in flexbox](Web-CSS-Guides-Box_alignment-In_flexbox--4c2696d4de.md)
- [Box alignment in CSS grid layout](Web-CSS-Guides-Box_alignment-In_grid_layout--764d808a9f.md)
- [Box alignment in multiple-column layout](Web-CSS-Guides-Box_alignment-In_multi-column_layout--d3793fa85c.md)
- [Box alignment for block, absolutely positioned and table layout](Web-CSS-Guides-Box_alignment-In_block_abspos_tables--f212c148a9.md)

## See also

- [CSS box alignment](Web-CSS-Guides-Box_alignment--002ccb327f.md) module
- [Box alignment in grid layout](Web-CSS-Guides-Box_alignment-In_grid_layout--764d808a9f.md)
- [CSS display](Web-CSS-Guides-Display--e14f15843d.md) module
- [CSS flex layout](Web-CSS-Guides-Flexible_box_layout--e0fc27343d.md) module
- [Basic concepts of flexbox](Web-CSS-Guides-Flexible_box_layout-Basic_concepts--045069fbb6.md)
- [Aligning items in a flex container](Web-CSS-Guides-Flexible_box_layout-Aligning_items--cd42585023.md)
- [CSS grid layout](Web-CSS-Guides-Grid_layout--4bc4fb2e41.md) module
