---
title: MDN — Box alignment for block, absolutely positioned, and table layouts
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Box_alignment/In_block_abspos_tables
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 66c32aeef5f24d4fb837bda4c3b5d1b708c00c84bfb71ae076784de4a6983f07
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 504
---

# MDN — Box alignment for block, absolutely positioned, and table layouts

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Alignment subject](../glossary/Glossary-Alignment_Subject--773e122b9c.md) · [CSS box alignment](Web-CSS-Guides-Box_alignment--002ccb327f.md) · [Box alignment in flexbox](Web-CSS-Guides-Box_alignment-In_flexbox--4c2696d4de.md) · [Box alignment in grid layout](Web-CSS-Guides-Box_alignment-In_grid_layout--764d808a9f.md) · [Box alignment in multi-column layout](Web-CSS-Guides-Box_alignment-In_multi-column_layout--d3793fa85c.md) · [CSS box alignment overview](Web-CSS-Guides-Box_alignment-Overview--ea8d6e6f02.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Box_alignment/In_block_abspos_tables) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/guides/box_alignment/in_block_abspos_tables/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/guides/box_alignment/in_block_abspos_tables/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `guide`

## Reference text

The [CSS box alignment](Web-CSS-Guides-Box_alignment--002ccb327f.md) module details how alignment works in various layout methods. In this guide, we explore how box alignment works in the context of block layout, including floated, positioned, and table elements. As this guide aims to detail things which are specific to block layout and box alignment, it should be read in conjunction with the [box alignment](Web-CSS-Guides-Box_alignment-Overview--ea8d6e6f02.md) guide, which details the common features of box alignment across layout methods.

## align-content and justify-content

The [justify-content](Web-CSS-Reference-Properties-justify-content--63a1418125.md) property does not apply to block containers or table cells.

The [align-content](Web-CSS-Reference-Properties-align-content--fd25c475d6.md) property applies to the block axis in order to align the contents of the box within its container. If a content distribution method such as `space-between`, `space-around` or `space-evenly` is requested then the fallback alignment will be used, as the content is treated as a single [alignment subject](../glossary/Glossary-Alignment_Subject--773e122b9c.md).

## justify-self

The [justify-self](Web-CSS-Reference-Properties-justify-self--7e5fa3a1f8.md) property is used to align an item inside its containing block on the inline axis.

This property does not apply to floated elements or table cells.

## align-self

The [align-self](Web-CSS-Reference-Properties-align-self--da11feb303.md) property does not apply to block-level boxes (including floats), because there is more than one item in the block axis. It also does not apply to table cells.

### Absolutely positioned elements

The alignment container is the positioned block, accounting for the offset values of top, left, bottom, and right. The normal keyword resolves to `stretch`, unless the positioned item is a replaced element, in which case it resolves to `start`.

## Aligning in these layout methods today

As we do not currently have browser support for box alignment in block layout, your options for alignment are either to use one of the existing alignment methods or, to make even a single item inside a container a flex item in order to use the alignment properties as specified in flexbox.

Alignment of blocks horizontally prior to flexbox was typically achieved by way of setting auto margins on the block. A [margin](Web-CSS-Reference-Properties-margin--6cbf8101cb.md) of `auto` will absorb all available space in that dimension, therefore setting a left and right margin of auto, you can push a block into the center:

```css
.container {
  width: 20em;
  margin-left: auto;
  margin-right: auto;
}
```

In table layout, you have access to the [vertical-align](Web-CSS-Reference-Properties-vertical-align--9e126d3125.md) property to align the contents of a cell inside that cell.

For many use cases, turning the block container into a flex item will give you the alignment capability that you are looking for. In the example below, a container with a single item inside has been turned into a flex container for the purpose of being able to use the alignment properties.

```html live-sample___intro
<div class="box">
  <div></div>
</div>
```

```css live-sample___intro
.box {
  height: 300px;
  border: 2px dotted rgb(96 139 168);
}

.box > * {
  border: 2px solid rgb(96 139 168);
  border-radius: 5px;
  background-color: rgb(96 139 168 / 0.2);
}
.box {
  display: flex;
  align-items: center;
  justify-content: center;
}

.box div {
  width: 100px;
  height: 100px;
}
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Box_alignment/In_block_abspos_tables)

## See also

- [CSS box alignment](Web-CSS-Guides-Box_alignment--002ccb327f.md) module
- [Box alignment overview](Web-CSS-Guides-Box_alignment-Overview--ea8d6e6f02.md)
- [Box alignment in flexbox](Web-CSS-Guides-Box_alignment-In_flexbox--4c2696d4de.md)
- [Box alignment in CSS grid layout](Web-CSS-Guides-Box_alignment-In_grid_layout--764d808a9f.md)
- [Box alignment in multiple-column layout](Web-CSS-Guides-Box_alignment-In_multi-column_layout--d3793fa85c.md)
