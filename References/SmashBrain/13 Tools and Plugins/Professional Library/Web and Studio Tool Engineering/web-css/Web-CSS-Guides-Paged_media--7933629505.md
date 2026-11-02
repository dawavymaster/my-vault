---
title: MDN — CSS paged media
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Paged_media
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: a00de7f68fca4c61ded4c338d5578894e02b61ab1912139b23a398debe13ee3d
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 256
---

# MDN — CSS paged media

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSS fragmentation](Web-CSS-Guides-Fragmentation--dbb59003e4.md) · [CSS generated content](Web-CSS-Guides-Generated_content--c763742bd2.md) · [CSS media queries](Web-CSS-Guides-Media_queries--5f79203313.md) · [Printing](Web-CSS-Guides-Media_queries-Printing--ac6a582800.md) · [`@page` CSS at-rule](Web-CSS-Reference-At-rules--page--b685b777e3.md) · [`page-orientation` CSS at-rule descriptor](Web-CSS-Reference-At-rules--page-page-orientation--fde65162d8.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Paged_media) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/guides/paged_media/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/guides/paged_media/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-module`
- spec-urls: `https://drafts.csswg.org/css-page/`

## Reference text

The **CSS paged media** module defines the properties that control the presentation of content for print or any other media that splits content into discrete pages. It allows you to set page breaks, control printable areas, and style left and right pages differently.

The CSS paged media module specifies how pages are generated and laid out to hold fragmented content in a paged presentation, including content that is printed or represented as a print preview. The module defines functionality for controlling page margins, size, orientation, and headers and footers. It extends [generated content](Web-CSS-Guides-Generated_content--c763742bd2.md) to provide functionality for generating page numbers and running headers and footers.

The process of paginating content into generated pages and controlling breaks inside elements is covered in the [CSS fragmentation module](Web-CSS-Guides-Fragmentation--dbb59003e4.md).

## Reference

### Properties

- [page](Web-CSS-Reference-Properties-page--db248446ad.md)

### At-rules and descriptors

- [@page](Web-CSS-Reference-At-rules--page--b685b777e3.md)
  - [page-orientation](Web-CSS-Reference-At-rules--page-page-orientation--fde65162d8.md) descriptor
  - [size](Web-CSS-Reference-At-rules--page-size--9a8dab043c.md) descriptor
  - [Margin descriptors](Web-CSS-Reference-Properties-margin--6cbf8101cb.md)
- [Margin at-rules](Web-CSS-Reference-At-rules--page--b685b777e3.md)

The CSS paged media module also introduces the `bleeds` and `marks` descriptors of the `@page` at-rule. Currently, no browsers support these features.

### Selectors

- [:blank](https://developer.mozilla.org/en-US/docs/Web/CSS/:blank)
- [:first](https://developer.mozilla.org/en-US/docs/Web/CSS/:first)
- [:left](Web-CSS-Reference-Selectors--left--b7f6ae1771.md)
- [:right](Web-CSS-Reference-Selectors--right--458d7427e7.md)

## Guides

- [Printing](Web-CSS-Guides-Media_queries-Printing--ac6a582800.md)
  - : Tips and techniques for helping improve web content printer output.

## Related concepts

- [CSS fragmentation](Web-CSS-Guides-Fragmentation--dbb59003e4.md) module
  - [break-after](Web-CSS-Reference-Properties-break-after--72e36d48bb.md) property
  - [break-before](Web-CSS-Reference-Properties-break-before--dbd41d24f5.md) property
  - [break-inside](Web-CSS-Reference-Properties-break-inside--f8a550a69b.md) property
  - [orphans](Web-CSS-Reference-Properties-orphans--9f31580182.md) property
  - [widows](Web-CSS-Reference-Properties-widows--fb778c46f1.md) property

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Paged_media)

## See also

- [CSS fragmentation](Web-CSS-Guides-Fragmentation--dbb59003e4.md) module
- [CSS media queries](Web-CSS-Guides-Media_queries--5f79203313.md) module
