---
title: MDN — CSS box model
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Box_model
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: d309b0abb89b6c00703d4fe41f9ed9bd074017db67e2d66cfe13214bd37093a5
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 569
---

# MDN — CSS box model

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSS backgrounds and borders](Web-CSS-Guides-Backgrounds_and_borders--4e4f6dd022.md) · [Introduction to the CSS box model](Web-CSS-Guides-Box_model-Introduction--10bf19c076.md) · [Mastering margin collapsing](Web-CSS-Guides-Box_model-Margin_collapsing--5ff625ee4c.md) · [CSS box sizing](Web-CSS-Guides-Box_sizing--0696515fd8.md) · [Understanding and setting aspect ratios](Web-CSS-Guides-Box_sizing-Aspect_ratios--ca21c10485.md) · [CSS display](Web-CSS-Guides-Display--e14f15843d.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Box_model) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/guides/box_model/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/guides/box_model/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-module`
- spec-urls: `https://drafts.csswg.org/css-box-4/`

## Reference text

The **CSS box model** module defines the `margin` and `padding` properties, which along with the [height](Web-CSS-Guides-Box_sizing--0696515fd8.md), [width](Web-CSS-Guides-Box_sizing--0696515fd8.md) and [border properties](Web-CSS-Guides-Backgrounds_and_borders--4e4f6dd022.md), make up the CSS [box model](Web-CSS-Guides-Box_model-Introduction--10bf19c076.md).

Every visible element on a webpage is a box laid out according to the [visual formatting model](Web-CSS-Guides-Display-Visual_formatting_model--150a803093.md). CSS properties define their size, position, and stacking level, with the box model properties (and others) defining the extrinsic size of each box, and the space around them.

Each box has a rectangular content area, inside which any text, images, and other content is displayed. The content may be surrounded by padding, a border, and a margin, on one or more sides. The padding is around the content, the border is around the padding, and the margin sits outside the border. The box model describes how these features — the content, padding, border, and margin — work together to create a box as displayed by CSS.

[Source image: The components of the CSS box model](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Box_model/boxmodel.png)

The CSS box model module defines physical (or "page relative") properties such as `margin-top` and `padding-top`. Flow-relative properties such as `margin-block-start` and `margin-inline-start` (which relate to text direction) are defined in [Logical Properties and Values](Web-CSS-Guides-Logical_properties_and_values--77b9f3c020.md). The box model module is extended by the [CSS box sizing module](Web-CSS-Guides-Box_sizing--0696515fd8.md), which introduces the [intrinsic size](https://developer.mozilla.org/en-US/docs/Glossary/intrinsic%20size) value and enables defining [aspect ratio](https://developer.mozilla.org/en-US/docs/Glossary/aspect%20ratio) for elements that are auto-sized in at least one dimension.

## Reference

### Properties

- [margin](Web-CSS-Reference-Properties-margin--6cbf8101cb.md) shorthand
- [margin-bottom](Web-CSS-Reference-Properties-margin-bottom--ea3476c239.md)
- [margin-left](Web-CSS-Reference-Properties-margin-left--7f340a3fd2.md)
- [margin-right](Web-CSS-Reference-Properties-margin-right--2a01f93b03.md)
- [margin-top](Web-CSS-Reference-Properties-margin-top--3d98887bd5.md)
- [margin-trim](Web-CSS-Reference-Properties-margin-trim--3a3a7e6ace.md)
- [padding](Web-CSS-Reference-Properties-padding--304cfc6ba6.md) shorthand
- [padding-bottom](Web-CSS-Reference-Properties-padding-bottom--19b800ee06.md)
- [padding-left](Web-CSS-Reference-Properties-padding-left--372154fb8f.md)
- [padding-right](Web-CSS-Reference-Properties-padding-right--b9df97082f.md)
- [padding-top](Web-CSS-Reference-Properties-padding-top--ed942fb9ca.md)

### Data types

- [box-edge](Web-CSS-Reference-Values-box-edge--682fba4562.md)
  - [`<visual-box>`](Web-CSS-Reference-Values-box-edge--682fba4562.md)
  - [`<layout-box>`](Web-CSS-Reference-Values-box-edge--682fba4562.md)
  - [`<paint-box>`](Web-CSS-Reference-Values-box-edge--682fba4562.md)
  - [`<coord-box>`](Web-CSS-Reference-Values-box-edge--682fba4562.md)
  - [`<geometry-box>`](Web-CSS-Reference-Values-box-edge--682fba4562.md)

## Guides

- [Introduction to the CSS box model](Web-CSS-Guides-Box_model-Introduction--10bf19c076.md)
  - : Explains one of the fundamental concepts of CSS: the box model. This model defines how CSS lays out elements, including their content, padding, border, and margin areas.

- [Mastering margin collapsing](Web-CSS-Guides-Box_model-Margin_collapsing--5ff625ee4c.md)
  - : Sometimes, two adjacent margins are collapsed into one. This article describes the rules that govern when and why this happens, and how to control it.

- [Visual formatting model](Web-CSS-Guides-Display-Visual_formatting_model--150a803093.md)
  - : Explains the visual formatting model.

## Related concepts

- [CSS backgrounds and borders](Web-CSS-Guides-Backgrounds_and_borders--4e4f6dd022.md) module
  - [border-width](Web-CSS-Reference-Properties-border-width--de7e6a6114.md) shorthand
  - [border-bottom-width](https://developer.mozilla.org/en-US/docs/Web/CSS/border-bottom-width)
  - [border-left-width](https://developer.mozilla.org/en-US/docs/Web/CSS/border-left-width)
  - [border-right-width](https://developer.mozilla.org/en-US/docs/Web/CSS/border-right-width)
  - [border-top-width](https://developer.mozilla.org/en-US/docs/Web/CSS/border-top-width)
- [CSS logical properties](Web-CSS-Guides-Logical_properties_and_values--77b9f3c020.md) module
  - [block-size](https://developer.mozilla.org/en-US/docs/Web/CSS/block-size)
  - [inline-size](https://developer.mozilla.org/en-US/docs/Web/CSS/inline-size)
  - [max-block-size](Web-CSS-Reference-Properties-max-block-size--9789fa415f.md)
  - [max-inline-size](https://developer.mozilla.org/en-US/docs/Web/CSS/max-inline-size)
  - [min-block-size](https://developer.mozilla.org/en-US/docs/Web/CSS/min-block-size)
  - [min-inline-size](https://developer.mozilla.org/en-US/docs/Web/CSS/min-inline-size)
  - [margin-block](Web-CSS-Reference-Properties-margin-block--bd6c984f4c.md)
  - [margin-block-end](https://developer.mozilla.org/en-US/docs/Web/CSS/margin-block-end)
  - [margin-block-start](https://developer.mozilla.org/en-US/docs/Web/CSS/margin-block-start)
  - [margin-inline](Web-CSS-Reference-Properties-margin-inline--6d3cac4b34.md)
  - [margin-inline-end](https://developer.mozilla.org/en-US/docs/Web/CSS/margin-inline-end)
  - [margin-inline-start](https://developer.mozilla.org/en-US/docs/Web/CSS/margin-inline-start)
  - [padding-block](Web-CSS-Reference-Properties-padding-block--74f249264c.md)
  - [padding-block-end](Web-CSS-Reference-Properties-padding-block-end--2e70bc85dc.md)
  - [padding-block-start](Web-CSS-Reference-Properties-padding-block-start--e69f15182f.md)
  - [padding-inline](Web-CSS-Reference-Properties-padding-inline--4d65b6e447.md)
  - [padding-inline-end](Web-CSS-Reference-Properties-padding-inline-end--aab9eb0d11.md)
  - [padding-inline-start](Web-CSS-Reference-Properties-padding-inline-start--422fd31bc2.md)
  - [border-block](Web-CSS-Reference-Properties-border-block--ef07351146.md)
  - [border-block-end](Web-CSS-Reference-Properties-border-block-end--603f90a41a.md)
  - [border-block-end-width](https://developer.mozilla.org/en-US/docs/Web/CSS/border-block-end-width)
  - [border-block-start](Web-CSS-Reference-Properties-border-block-start--f10fa38622.md)
  - [border-block-start-width](https://developer.mozilla.org/en-US/docs/Web/CSS/border-block-start-width)
  - [border-block-style](https://developer.mozilla.org/en-US/docs/Web/CSS/border-block-style)
  - [border-block-width](https://developer.mozilla.org/en-US/docs/Web/CSS/border-block-width)
  - [border-inline](Web-CSS-Reference-Properties-border-inline--9115bf9977.md)
  - [border-inline-end](Web-CSS-Reference-Properties-border-inline-end--43b4c2cc49.md)
  - [border-inline-end-width](https://developer.mozilla.org/en-US/docs/Web/CSS/border-inline-end-width)
  - [border-inline-start](Web-CSS-Reference-Properties-border-inline-start--49faa0fb13.md)
  - [border-inline-start-width](https://developer.mozilla.org/en-US/docs/Web/CSS/border-inline-start-width)
  - [border-inline-width](https://developer.mozilla.org/en-US/docs/Web/CSS/border-inline-width)
- [CSS box sizing](Web-CSS-Guides-Box_sizing--0696515fd8.md) module
  - [aspect-ratio](https://developer.mozilla.org/en-US/docs/Web/CSS/aspect-ratio)
  - [box-sizing](Web-CSS-Reference-Properties-box-sizing--c355f25fa3.md)
  - [contain-intrinsic-block-size](Web-CSS-Reference-Properties-contain-intrinsic-block-size--2f8e1d99cc.md)
  - [contain-intrinsic-height](Web-CSS-Reference-Properties-contain-intrinsic-height--b254e13f49.md)
  - [contain-intrinsic-inline-size](Web-CSS-Reference-Properties-contain-intrinsic-inline-size--85f23841c9.md)
  - [contain-intrinsic-size](Web-CSS-Reference-Properties-contain-intrinsic-size--9d91c5e652.md)
  - [contain-intrinsic-width](Web-CSS-Reference-Properties-contain-intrinsic-width--519cad7734.md)
  - [height](Web-CSS-Reference-Properties-height--40f535d07f.md)
  - [max-height](Web-CSS-Reference-Properties-max-height--465bc59496.md)
  - [max-width](Web-CSS-Reference-Properties-max-width--b49537626f.md)
  - [min-height](Web-CSS-Reference-Properties-min-height--6cda6dc6cf.md)
  - [min-width](Web-CSS-Reference-Properties-min-width--d983542a20.md)
  - [width](Web-CSS-Reference-Properties-width--b5ceaed3be.md)
- [CSS overflow](Web-CSS-Guides-Overflow--04cf47984e.md) module
  - [overflow](https://developer.mozilla.org/en-US/docs/Web/CSS/overflow) shorthand
  - [overflow-block](https://developer.mozilla.org/en-US/docs/Web/CSS/overflow-block)
  - [overflow-clip-margin](https://developer.mozilla.org/en-US/docs/Web/CSS/overflow-clip-margin)
  - [overflow-inline](Web-CSS-Reference-Properties-overflow-inline--e119afdb57.md)
  - [overflow-x](Web-CSS-Reference-Properties-overflow-x--91e14fea6d.md)
  - [overflow-y](Web-CSS-Reference-Properties-overflow-y--347f136cb2.md)
  - [text-overflow](Web-CSS-Reference-Properties-text-overflow--5e2eb0a55f.md)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Box_model)

## See also

- [CSS display](Web-CSS-Guides-Display--e14f15843d.md) module
- [CSS flex layout](Web-CSS-Guides-Flexible_box_layout--e0fc27343d.md) module
- [CSS grid layout](Web-CSS-Guides-Grid_layout--4bc4fb2e41.md) module
- [CSS table](Web-CSS-Guides-Table--48ceb75079.md) module
- [CSS positioned layout](Web-CSS-Guides-Positioned_layout--463ace1036.md) module
- [CSS fragmentation](Web-CSS-Guides-Fragmentation--dbb59003e4.md) module
- [Understanding aspect ratios](Web-CSS-Guides-Box_sizing-Aspect_ratios--ca21c10485.md)
