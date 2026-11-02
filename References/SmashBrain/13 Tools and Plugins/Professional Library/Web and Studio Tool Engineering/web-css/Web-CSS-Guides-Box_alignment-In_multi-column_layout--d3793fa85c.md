---
title: MDN — Box alignment in multi-column layout
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Box_alignment/In_multi-column_layout
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: a2b58e314456f4b4ed79cfe7b61fc05490feb128d393ac868452f988dae6ad84
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 333
---

# MDN — Box alignment in multi-column layout

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSS box alignment](Web-CSS-Guides-Box_alignment--002ccb327f.md) · [Box alignment for block, absolutely positioned, and table layouts](Web-CSS-Guides-Box_alignment-In_block_abspos_tables--f212c148a9.md) · [Box alignment in flexbox](Web-CSS-Guides-Box_alignment-In_flexbox--4c2696d4de.md) · [Box alignment in grid layout](Web-CSS-Guides-Box_alignment-In_grid_layout--764d808a9f.md) · [CSS box alignment overview](Web-CSS-Guides-Box_alignment-Overview--ea8d6e6f02.md) · [CSS multi-column layout](Web-CSS-Guides-Multicol_layout--8f627d03da.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Box_alignment/In_multi-column_layout) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/guides/box_alignment/in_multi-column_layout/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/guides/box_alignment/in_multi-column_layout/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `guide`

## Reference text

The [CSS box alignment](Web-CSS-Guides-Box_alignment--002ccb327f.md) module details how alignment works in various layout methods; in this guide, we explore how box alignment works in the context of [multi-column layout](Web-CSS-Guides-Multicol_layout--8f627d03da.md). As this guide aims to detail things that are specific to both modules, it should be read in conjunction with the [box alignment overview](Web-CSS-Guides-Box_alignment-Overview--ea8d6e6f02.md) guide, which details the common features of box alignment across layout methods.

In [multi-column layout](Web-CSS-Guides-Multicol_layout-Basic_concepts--7f61303f2e.md), the [alignment container](https://developer.mozilla.org/en-US/docs/Glossary/alignment%20container) is the content box of the multicol container. The [alignment subject](https://developer.mozilla.org/en-US/docs/Glossary/alignment%20subject) is the column box. The properties which apply to multi-column layouts are detailed below.

## align-content and justify-content

The [align-content](Web-CSS-Reference-Properties-align-content--fd25c475d6.md) property applies to the block axis and [justify-content](Web-CSS-Reference-Properties-justify-content--63a1418125.md) to the inline axis. Any spacing added to the columns due to use of space distribution will be added to the gap between the columns, therefore making the gap larger than might be specified by the [column-gap](Web-CSS-Reference-Properties-column-gap--aabc9e1304.md) (or [gap](Web-CSS-Reference-Properties-gap--19bf0cc7a8.md) shorthand) property.

Using a value of `justify-content` other than `normal` or `stretch` will cause column boxes to display at the [column-width](Web-CSS-Reference-Properties-column-width--53006a8a24.md) specified on the multicol container, and the remaining space distributed according to the value of `justify-content`.

## column-gap

The [column-gap](Web-CSS-Reference-Properties-column-gap--aabc9e1304.md) property was originally specified in the multiple-column layout specification and then later unified with the gap properties for other layout methods in box alignment. While other layout methods treat the initial value of `column-gap` as `0`, multi-column layout treats it as `1em` — you generally want a gap between columns.

## See also

- [CSS box alignment](Web-CSS-Guides-Box_alignment--002ccb327f.md) module
- [Box alignment overview](Web-CSS-Guides-Box_alignment-Overview--ea8d6e6f02.md)
- [Box alignment in flexbox](Web-CSS-Guides-Box_alignment-In_flexbox--4c2696d4de.md)
- [Box alignment in grid layout](Web-CSS-Guides-Box_alignment-In_grid_layout--764d808a9f.md)
- [Box alignment for block, absolutely positioned, and table layouts](Web-CSS-Guides-Box_alignment-In_block_abspos_tables--f212c148a9.md)
