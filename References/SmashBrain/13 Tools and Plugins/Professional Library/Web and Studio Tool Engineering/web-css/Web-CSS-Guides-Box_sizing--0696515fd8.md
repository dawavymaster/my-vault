---
title: MDN — CSS box sizing
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Box_sizing
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: b653336a5c7172d0559a68ea50093678202b513a46b7a9fb05604a0828d30fe3
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 611
---

# MDN — CSS box sizing

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSS backgrounds and borders](Web-CSS-Guides-Backgrounds_and_borders--4e4f6dd022.md) · [CSS box model](Web-CSS-Guides-Box_model--e33c7bade5.md) · [Introduction to the CSS box model](Web-CSS-Guides-Box_model-Introduction--10bf19c076.md) · [Mastering margin collapsing](Web-CSS-Guides-Box_model-Margin_collapsing--5ff625ee4c.md) · [Understanding and setting aspect ratios](Web-CSS-Guides-Box_sizing-Aspect_ratios--ca21c10485.md) · [Using CSS containment](Web-CSS-Guides-Containment-Using--8bc61fe8bf.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Box_sizing) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/guides/box_sizing/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/guides/box_sizing/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-module`
- spec-urls: `['https://drafts.csswg.org/css-sizing-4/', 'https://drafts.csswg.org/css-sizing-3/']`

## Reference text

The **CSS box sizing** module enables you to specify how elements fit their content or fit into a particular layout context. It defines sizing, minimum sizing, and maximum sizing properties, and also extends the CSS sizing properties with keywords that represent content-based [intrinsic size](https://developer.mozilla.org/en-US/docs/Glossary/intrinsic%20size) and context-based [extrinsic size](https://developer.mozilla.org/en-US/docs/Glossary/extrinsic%20size).

Elements can either be extrinsically or intrinsically sized. The [CSS box model](Web-CSS-Guides-Box_model--e33c7bade5.md) defines page-relative properties to explicitly, or "extrinsically" set an element's size, including `width`, `height`, `padding`, and `margin` properties (along with `border` properties defined in the [CSS backgrounds and borders](Web-CSS-Guides-Backgrounds_and_borders--4e4f6dd022.md) module). This CSS box sizing module extends the CSS box model module to enable an element to be sized intrinsically — setting element size based on the size of its content.

The sizing values introduced in this module allow elements with [size containment](Web-CSS-Guides-Containment-Using--8bc61fe8bf.md) to take explicit intrinsic sizes, as if their in-flow content's width and height match the specified explicit intrinsic size, rather than being sized as if they were empty.

This module also introduced the ability to define an aspect ratio for an element's box, meaning the browser can automatically adjust an element's dimensions to maintain a specified aspect ratio as long as one of the dimensions is automatically sized.

The [logical properties and values module](Web-CSS-Guides-Logical_properties_and_values--77b9f3c020.md) expanded the properties available in the box model and box sizing modules to include writing-mode-relative equivalents of the corresponding physical box model and intrinsic box sizing properties.

## Reference

### Properties

- [aspect-ratio](https://developer.mozilla.org/en-US/docs/Web/CSS/aspect-ratio)
- [box-sizing](Web-CSS-Reference-Properties-box-sizing--c355f25fa3.md)
- [contain-intrinsic-block-size](Web-CSS-Reference-Properties-contain-intrinsic-block-size--2f8e1d99cc.md)
- [contain-intrinsic-height](Web-CSS-Reference-Properties-contain-intrinsic-height--b254e13f49.md)
- [contain-intrinsic-inline-size](Web-CSS-Reference-Properties-contain-intrinsic-inline-size--85f23841c9.md)
- [contain-intrinsic-size](Web-CSS-Reference-Properties-contain-intrinsic-size--9d91c5e652.md)
- [contain-intrinsic-width](Web-CSS-Reference-Properties-contain-intrinsic-width--519cad7734.md)
- [frame-sizing](Web-CSS-Reference-Properties-frame-sizing--755d0453c6.md)
- [height](Web-CSS-Reference-Properties-height--40f535d07f.md)
- [max-height](Web-CSS-Reference-Properties-max-height--465bc59496.md)
- [max-width](Web-CSS-Reference-Properties-max-width--b49537626f.md)
- [min-height](Web-CSS-Reference-Properties-min-height--6cda6dc6cf.md)
- [min-width](Web-CSS-Reference-Properties-min-width--d983542a20.md)
- [width](Web-CSS-Reference-Properties-width--b5ceaed3be.md)

The CSS box sizing module also introduces the `min-intrinsic-sizing` property. Currently, no browsers support this feature.

### Data types and values

- [ratio](Web-CSS-Reference-Values-ratio--554db1b43f.md) data type
- [min-content](https://developer.mozilla.org/en-US/docs/Web/CSS/min-content) value
- [max-content](https://developer.mozilla.org/en-US/docs/Web/CSS/max-content) value
- [fit-content](Web-CSS-Reference-Values-fit-content--7f44424aeb.md) value

### Functions

- [`fit-content()`](Web-CSS-Reference-Values-fit-content_function--14d7c2dd14.md)

### Glossary terms

- [Intrinsic size](https://developer.mozilla.org/en-US/docs/Glossary/Intrinsic%20size)
- [Extrinsic size](https://developer.mozilla.org/en-US/docs/Glossary/Extrinsic%20size)

## Guides

- [Understanding aspect ratios](Web-CSS-Guides-Box_sizing-Aspect_ratios--ca21c10485.md)
  - : Learn about the `aspect-ratio` property, discuss aspect ratios for replaced and non-replaced elements, and examine some common aspect ratio use cases.

- [Introduction to the CSS box model](Web-CSS-Guides-Box_model-Introduction--10bf19c076.md)
  - : Explains one of the fundamental concepts of CSS: the box model. This model defines how CSS lays out elements, including their content, padding, border, and margin areas.

- [Mastering margin collapsing](Web-CSS-Guides-Box_model-Margin_collapsing--5ff625ee4c.md)
  - : Sometimes, two adjacent margins are collapsed into one. This article describes the rules that govern when and why this happens, and how to control it.

- [Visual formatting model](Web-CSS-Guides-Display-Visual_formatting_model--150a803093.md)
  - : Explains the visual formatting model.

- [Controlling ratios of flex items along the main axis](Web-CSS-Guides-Flexible_box_layout-Controlling_flex_item_ratios--2f8486adda.md)
  - : Explains intrinsic sizing as a precursor to understanding how to control the size and flexibility of flex items along the main axis using [flex-grow](Web-CSS-Reference-Properties-flex-grow--8353ee1147.md), [flex-shrink](Web-CSS-Reference-Properties-flex-shrink--b0bb516728.md), and [flex-basis](Web-CSS-Reference-Properties-flex-basis--597d00d7f1.md).

## Related concepts

- [CSS logical properties](Web-CSS-Guides-Logical_properties_and_values--77b9f3c020.md) module
  - [min-inline-size](https://developer.mozilla.org/en-US/docs/Web/CSS/min-inline-size)
  - [block-size](https://developer.mozilla.org/en-US/docs/Web/CSS/block-size)
  - [inline-size](https://developer.mozilla.org/en-US/docs/Web/CSS/inline-size)
  - [max-block-size](Web-CSS-Reference-Properties-max-block-size--9789fa415f.md)
  - [max-inline-size](https://developer.mozilla.org/en-US/docs/Web/CSS/max-inline-size)
  - [min-block-size](https://developer.mozilla.org/en-US/docs/Web/CSS/min-block-size)
  - [min-inline-size](https://developer.mozilla.org/en-US/docs/Web/CSS/min-inline-size)
  - [margin-block](Web-CSS-Reference-Properties-margin-block--bd6c984f4c.md)
  - [margin-inline](Web-CSS-Reference-Properties-margin-inline--6d3cac4b34.md)
  - [padding-block](Web-CSS-Reference-Properties-padding-block--74f249264c.md)
  - [padding-inline](Web-CSS-Reference-Properties-padding-inline--4d65b6e447.md)
  - [border-block](Web-CSS-Reference-Properties-border-block--ef07351146.md)
  - [border-inline](Web-CSS-Reference-Properties-border-inline--9115bf9977.md)
  - [contain-intrinsic-block-size](Web-CSS-Reference-Properties-contain-intrinsic-block-size--2f8e1d99cc.md)
  - [contain-intrinsic-inline-size](Web-CSS-Reference-Properties-contain-intrinsic-inline-size--85f23841c9.md)
  - [overflow-block](https://developer.mozilla.org/en-US/docs/Web/CSS/overflow-block)
  - [overflow-inline](Web-CSS-Reference-Properties-overflow-inline--e119afdb57.md)
  - [overscroll-behavior-block](Web-CSS-Reference-Properties-overscroll-behavior-block--467b8a7ea5.md)
  - [overscroll-behavior-inline](Web-CSS-Reference-Properties-overscroll-behavior-inline--edfaa1671d.md)
- [CSS box model](Web-CSS-Guides-Box_model--e33c7bade5.md) module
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
- [CSS backgrounds and borders](Web-CSS-Guides-Backgrounds_and_borders--4e4f6dd022.md) module
  - [border](Web-CSS-Reference-Properties-border--0cf5caaf6b.md) shorthand
  - [border-width](Web-CSS-Reference-Properties-border-width--de7e6a6114.md) shorthand
  - [border-bottom-width](https://developer.mozilla.org/en-US/docs/Web/CSS/border-bottom-width)
  - [border-left-width](https://developer.mozilla.org/en-US/docs/Web/CSS/border-left-width)
  - [border-right-width](https://developer.mozilla.org/en-US/docs/Web/CSS/border-right-width)
  - [border-top-width](https://developer.mozilla.org/en-US/docs/Web/CSS/border-top-width)
- [CSS overflow](Web-CSS-Guides-Overflow--04cf47984e.md) module
  - [overflow](https://developer.mozilla.org/en-US/docs/Web/CSS/overflow) shorthand
  - [overflow-block](https://developer.mozilla.org/en-US/docs/Web/CSS/overflow-block)
  - [overflow-clip-margin](https://developer.mozilla.org/en-US/docs/Web/CSS/overflow-clip-margin)
  - [overflow-inline](Web-CSS-Reference-Properties-overflow-inline--e119afdb57.md)
  - [overflow-x](Web-CSS-Reference-Properties-overflow-x--91e14fea6d.md)
  - [overflow-y](Web-CSS-Reference-Properties-overflow-y--347f136cb2.md)
  - [text-overflow](Web-CSS-Reference-Properties-text-overflow--5e2eb0a55f.md)
- [CSS grid layout](Web-CSS-Guides-Grid_layout--4bc4fb2e41.md) module
  - [grid](Web-CSS-Reference-Properties-grid--92e48df561.md)
  - [grid-auto-columns](Web-CSS-Reference-Properties-grid-auto-columns--1bf52612b3.md)
  - [grid-auto-rows](Web-CSS-Reference-Properties-grid-auto-rows--e78637bb00.md)
  - [grid-template-columns](Web-CSS-Reference-Properties-grid-template-columns--74a11edb9b.md)
  - [grid-template-rows](Web-CSS-Reference-Properties-grid-template-rows--7db6aeaff5.md)
  - [repeat](Web-CSS-Reference-Values-repeat--02dbf3c344.md)
  - [minmax](Web-CSS-Reference-Values-minmax--532afaf700.md) function
- [CSS flexible box layout](Web-CSS-Guides-Flexible_box_layout--e0fc27343d.md) module
  - [flex-basis](Web-CSS-Reference-Properties-flex-basis--597d00d7f1.md)
  - [flex](Web-CSS-Reference-Properties-flex--8a44a2eb92.md)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Box_sizing)

## See also

- [CSS display](Web-CSS-Guides-Display--e14f15843d.md) module
- [CSS flex layout](Web-CSS-Guides-Flexible_box_layout--e0fc27343d.md) module
- [CSS grid layout](Web-CSS-Guides-Grid_layout--4bc4fb2e41.md) module
- [CSS positioned layout](Web-CSS-Guides-Positioned_layout--463ace1036.md) module
- [CSS fragmentation](Web-CSS-Guides-Fragmentation--dbb59003e4.md) module
