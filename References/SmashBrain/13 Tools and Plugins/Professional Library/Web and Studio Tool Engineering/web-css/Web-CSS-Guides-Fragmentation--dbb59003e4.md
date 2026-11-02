---
title: MDN — CSS fragmentation
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Fragmentation
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: b07af8558e76061cf43a53f29fd8593c2bb812636fd61a08204d4ff2718424fc
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 373
---

# MDN — CSS fragmentation

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Viewport Segments API](../web-api/Web-API-Viewport_segments_API--b9be0872c5.md) · [CSS display](Web-CSS-Guides-Display--e14f15843d.md) · [Block formatting context](Web-CSS-Guides-Display-Block_formatting_context--9311693afb.md) · [Visual formatting model](Web-CSS-Guides-Display-Visual_formatting_model--150a803093.md) · [CSS multi-column layout](Web-CSS-Guides-Multicol_layout--8f627d03da.md) · [Handling content breaks in multi-column layout](Web-CSS-Guides-Multicol_layout-Handling_content_breaks--73a49654d4.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Fragmentation) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/guides/fragmentation/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/guides/fragmentation/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-module`
- spec-urls: `https://drafts.csswg.org/css-break/`

## Reference text

The **CSS fragmentation** module defines how content is displayed when it is broken (fragmented) and flows across multiple [pages](Web-CSS-Guides-Paged_media--7933629505.md), regions, or [columns](Web-CSS-Guides-Multicol_layout--8f627d03da.md). This module defines features for pagination, breaking variable fragment size and orientation, widows and orphans.

This module explains how content breaks across fragmentation containers and how such breaks can be controlled by the author. The generic term for breaking content across containers is _fragmentation_. Fragmentation occurs when an inline box wraps onto multiple lines. This can happen when using layout features such as [CSS multi-column layout](Web-CSS-Guides-Multicol_layout--8f627d03da.md): For example, when a block spans more than one column inside a column layout container, or spans a page break when printed. Each piece of the rendering for the element is called a _fragment_.

When content is physically printed or displayed as a print preview, there are page breaks. In this paged media, as opposed to continuous media, document content can be split between one or more pages, or fragments. To avoid awkward breaks, such as halfway through a line of text or with a lone word on its own page, browsers can move content that would otherwise fall across the page break in a process is called _pagination_.

## Reference

### Properties

- [box-decoration-break](Web-CSS-Reference-Properties-box-decoration-break--4af5d661c4.md)
- [break-after](Web-CSS-Reference-Properties-break-after--72e36d48bb.md)
- [break-before](Web-CSS-Reference-Properties-break-before--dbd41d24f5.md)
- [break-inside](Web-CSS-Reference-Properties-break-inside--f8a550a69b.md)
- [orphans](Web-CSS-Reference-Properties-orphans--9f31580182.md)
- [widows](Web-CSS-Reference-Properties-widows--fb778c46f1.md)

### Glossary terms

- [Fragmentainer](https://developer.mozilla.org/en-US/docs/Glossary/Fragmentainer)

## Guides

- [Handling content breaks in multi-column layout](Web-CSS-Guides-Multicol_layout-Handling_content_breaks--73a49654d4.md)
  - : Introduction to the fragmentation specification and how to control where column content breaks.

## Related concepts

- [overflow](https://developer.mozilla.org/en-US/docs/Web/CSS/overflow)
- [height](Web-CSS-Reference-Properties-height--40f535d07f.md), [max-height](Web-CSS-Reference-Properties-max-height--465bc59496.md), and [block-size](https://developer.mozilla.org/en-US/docs/Web/CSS/block-size) CSS properties
- [width](Web-CSS-Reference-Properties-width--b5ceaed3be.md), [max-width](Web-CSS-Reference-Properties-max-width--b49537626f.md), and [inline-size](https://developer.mozilla.org/en-US/docs/Web/CSS/inline-size) CSS properties
- [Block formatting context](Web-CSS-Guides-Display-Block_formatting_context--9311693afb.md)

[CSS paged media](Web-CSS-Guides-Paged_media--7933629505.md) module

- [page](Web-CSS-Reference-Properties-page--db248446ad.md)
- [@page](Web-CSS-Reference-At-rules--page--b685b777e3.md)

[CSS display](Web-CSS-Guides-Display--e14f15843d.md) module

- [Principal box](Web-CSS-Guides-Display-Visual_formatting_model--150a803093.md) term
- [Block formatting context](Web-CSS-Guides-Display-Block_formatting_context--9311693afb.md) guide

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Fragmentation)

## See also

- [`horizontal-viewport-segments`](Web-CSS-Reference-At-rules--media-horizontal-viewport-segments--75d36d9dbf.md) and [`vertical-viewport-segments`](Web-CSS-Reference-At-rules--media-vertical-viewport-segments--b91bdc521f.md) `@media` descriptors
- [Viewport Segments API](../web-api/Web-API-Viewport_segments_API--b9be0872c5.md)
- [CSS multi-column layout](Web-CSS-Guides-Multicol_layout--8f627d03da.md) module
