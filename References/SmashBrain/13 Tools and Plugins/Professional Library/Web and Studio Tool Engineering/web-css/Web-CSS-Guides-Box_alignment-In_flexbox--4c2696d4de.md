---
title: MDN — Box alignment in flexbox
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Box_alignment/In_flexbox
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 628a9cd2b7397560ac72b48f8c329bb5d8ced7cdb2d0bb59ccebd79286b0d56e
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 703
---

# MDN — Box alignment in flexbox

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSS box alignment](Web-CSS-Guides-Box_alignment--002ccb327f.md) · [Box alignment for block, absolutely positioned, and table layouts](Web-CSS-Guides-Box_alignment-In_block_abspos_tables--f212c148a9.md) · [Box alignment in grid layout](Web-CSS-Guides-Box_alignment-In_grid_layout--764d808a9f.md) · [Box alignment in multi-column layout](Web-CSS-Guides-Box_alignment-In_multi-column_layout--d3793fa85c.md) · [CSS box alignment overview](Web-CSS-Guides-Box_alignment-Overview--ea8d6e6f02.md) · [Aligning items in a flex container](Web-CSS-Guides-Flexible_box_layout-Aligning_items--cd42585023.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Box_alignment/In_flexbox) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/guides/box_alignment/in_flexbox/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/guides/box_alignment/in_flexbox/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `guide`

## Reference text

The [box alignment](Web-CSS-Guides-Box_alignment--002ccb327f.md) module details how alignment works in various layout methods. In this guide, we explore how box alignment works in the context of [flexbox](Web-CSS-Guides-Flexible_box_layout-Basic_concepts--045069fbb6.md). As this guide aims to detail things which are specific to flexbox and box alignment, it should be read in conjunction with the [box alignment overview](Web-CSS-Guides-Box_alignment-Overview--ea8d6e6f02.md) guide, which details the common features of box alignment across layout methods.

## Basic example

In this flexbox example, three flex items are aligned on the main axis using [justify-content](Web-CSS-Reference-Properties-justify-content--63a1418125.md) and on the cross axis using [align-items](Web-CSS-Reference-Properties-align-items--a05351cdc5.md). The first item overrides the `align-items` values set on the group by setting [align-self](Web-CSS-Reference-Properties-align-self--da11feb303.md) to `center`.

```css hidden live-sample___gap live-sample___flex-align-items live-sample___auto-margins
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

```html live-sample___flex-align-items
<div class="box">
  <div>One</div>
  <div>Two</div>
  <div>Three <br />has <br />extra <br />text</div>
</div>
```

```css live-sample___flex-align-items
.box {
  display: flex;
  align-items: flex-start;
  justify-content: space-between;
  border: 2px dotted rgb(96 139 168);
}

.box :first-child {
  align-self: center;
}
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Box_alignment/In_flexbox)

## The axes and flex-direction

Flexbox respects the writing mode of the document, therefore if you are working in English and set [justify-content](Web-CSS-Reference-Properties-justify-content--63a1418125.md) to `flex-end` this will align the items to the end of the flex container. If you are working with [flex-direction](Web-CSS-Reference-Properties-flex-direction--fdb55e33d7.md) set to `row`, this alignment will be in the inline direction.

However, in flexbox you can change the main axis by setting `flex-direction` to `column`. In this case, `justify-content` will align items in the block direction. Therefore it is easiest to think about the main and cross axis when working in flexbox like so:

- The main axis = direction set by `flex-direction` = alignment via `justify-content`
- The cross axis = runs across the main axis = alignment via [align-content](Web-CSS-Reference-Properties-align-content--fd25c475d6.md), [align-self](Web-CSS-Reference-Properties-align-self--da11feb303.md)/[align-items](Web-CSS-Reference-Properties-align-items--a05351cdc5.md)

### Main Axis Alignment

- [justify-content](Web-CSS-Reference-Properties-justify-content--63a1418125.md)

### Cross Axis Alignment

- [align-self](Web-CSS-Reference-Properties-align-self--da11feb303.md)
- [align-items](Web-CSS-Reference-Properties-align-items--a05351cdc5.md)
- [align-content](Web-CSS-Reference-Properties-align-content--fd25c475d6.md)

### There is no justify-self in flexbox

On the main axis, Flexbox deals with the flex items as a group. The amount of space required to lay out the items is calculated, and the leftover space is then available for distribution. The `justify-content` property controls how that leftover space is used. Set `justify-content: flex-end` and the extra space is placed before the items, `justify-content: space-around` and it is placed either side of the item in that dimension, etc.

This means that a `justify-self` property does not make sense in flexbox as we are always dealing with moving the entire group of items around.

On the cross axis `align-self` makes sense as we potentially have additional space in the flex container in that dimension, in which a single item can be moved to the start and end.

## Alignment and auto margins

There is a specific use case in flexbox where we might think that a `justify-self` property is what we need, and this is when we want to split a set of flex items, perhaps to create a split navigation pattern. For this use case, we can use an `auto` margin. A margin set to `auto` will absorb all available space in its dimension. This is how centering a block with auto margins works. By setting the left and right margin to `auto`, both sides of our block try to take up all of the available space and so push the box into the center.

By setting a [margin](Web-CSS-Reference-Properties-margin--6cbf8101cb.md) of `auto` on one item in a set of flex items all aligned to start, we can create a split navigation. This works well with flexbox and the alignment properties. As soon as there is no space available for the auto margin, the item behaves in the same way as all the other flex items and shrinks to try to fit into space.

```html live-sample___auto-margins
<div class="box">
  <div>One</div>
  <div>Two</div>
  <div>Three</div>
  <div class="push">Four</div>
  <div>Five</div>
</div>
```

```css live-sample___auto-margins
.box {
  display: flex;
  border: 2px dotted rgb(96 139 168);
}
.push {
  margin-left: auto;
}
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Box_alignment/In_flexbox)

## The `gap` properties

- [row-gap](Web-CSS-Reference-Properties-row-gap--00c22a8680.md)
- [column-gap](Web-CSS-Reference-Properties-column-gap--aabc9e1304.md)
- [gap](Web-CSS-Reference-Properties-gap--19bf0cc7a8.md)

### Creating fixed size gaps between items

On the main axis, the `column-gap` property creates fixed size gaps between adjacent items.

On the cross axis the `row-gap` property creates spacing between adjacent flex lines, therefore [flex-wrap](Web-CSS-Reference-Properties-flex-wrap--7d668a6935.md) must also be set to `wrap` for this to have any effect.

```html live-sample___gap
<div class="box">
  <div>One</div>
  <div>Two</div>
  <div>Three</div>
  <div>Four</div>
  <div>Five</div>
  <div>Six</div>
</div>
```

```css live-sample___gap
.box {
  width: 450px;
  display: flex;
  flex-wrap: wrap;
  row-gap: 10px;
  column-gap: 2em;
  border: 2px dotted rgb(96 139 168);
}

.box > * {
  flex: 1;
}
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Box_alignment/In_flexbox)

## See also

- [CSS box alignment](Web-CSS-Guides-Box_alignment--002ccb327f.md) module
- [Box alignment overview](Web-CSS-Guides-Box_alignment-Overview--ea8d6e6f02.md)
- [Box alignment in CSS grid layout](Web-CSS-Guides-Box_alignment-In_grid_layout--764d808a9f.md)
- [Box alignment in multiple-column layout](Web-CSS-Guides-Box_alignment-In_multi-column_layout--d3793fa85c.md)
- [Box alignment for block, absolutely positioned, and table layouts](Web-CSS-Guides-Box_alignment-In_block_abspos_tables--f212c148a9.md)
- [Aligning items in flex container](Web-CSS-Guides-Flexible_box_layout-Aligning_items--cd42585023.md)
- [Cross axis](https://developer.mozilla.org/en-US/docs/Glossary/Cross%20axis)
- [Main axis](https://developer.mozilla.org/en-US/docs/Glossary/Main%20axis)
