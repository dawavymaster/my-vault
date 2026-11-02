---
title: MDN — CSS positioned layout
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Positioned_layout
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 9f38f0a8cf240144bb4e2af324f0f932d1daf7f80e8bcc6d3e5ba27f4fef459d
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 425
---

# MDN — CSS positioned layout

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Flow relative values](../glossary/Glossary-Flow_relative_values--0640865cb8.md) · [Positioning](../learn_web_development/Learn_web_development-Core-CSS_layout-Positioning--51167f76bb.md) · [Popover API](../web-api/Web-API-Popover_API--416c138a35.md) · [CSS anchor positioning](Web-CSS-Guides-Anchor_positioning--91b2a2291b.md) · [Layout and the containing block](Web-CSS-Guides-Display-Containing_block--db779886b9.md) · [CSS flexible box layout](Web-CSS-Guides-Flexible_box_layout--e0fc27343d.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Positioned_layout) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/guides/positioned_layout/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/guides/positioned_layout/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-module`
- spec-urls: `['https://drafts.csswg.org/css-position/', 'https://drafts.csswg.org/css-position-4/']`

## Reference text

The **CSS positioned layout** module defines the coordinate-based positioning and offsetting schemes available in CSS and the properties used to position and stack elements on a web page. The module is best known for defining the basic positioning methods, including relative positioning, sticky positioning, absolute positioning, and fixed positioning. It also defines how positioned elements are painted and layered, clarifying stacking behavior and visual order.

The positioned layout module defines the physical, logical, and shorthand [inset properties](https://developer.mozilla.org/en-US/docs/Glossary/inset%20properties). The logical properties enable developing with internationalization and responsiveness in mind.

Like all CSS modules, this module impacts and is impacted by other modules. This module describes how positioning interacts with other layout modules such as [CSS flexible box layout](Web-CSS-Guides-Flexible_box_layout--e0fc27343d.md) and [CSS Grid layout](Web-CSS-Guides-Grid_layout--4bc4fb2e41.md). Other modules, such as [CSS anchor positioning](Web-CSS-Guides-Anchor_positioning--91b2a2291b.md), build upon this module to enable positioning elements relative to other elements and layers.

## Reference

### Properties

- [bottom](Web-CSS-Reference-Properties-bottom--d7c0dcdd85.md)
- [inset](Web-CSS-Reference-Values-basic-shape-inset--9318927819.md)
- [inset-block](https://developer.mozilla.org/en-US/docs/Web/CSS/inset-block)
- [inset-block-end](https://developer.mozilla.org/en-US/docs/Web/CSS/inset-block-end)
- [inset-block-start](https://developer.mozilla.org/en-US/docs/Web/CSS/inset-block-start)
- [inset-inline](https://developer.mozilla.org/en-US/docs/Web/CSS/inset-inline)
- [inset-inline-end](https://developer.mozilla.org/en-US/docs/Web/CSS/inset-inline-end)
- [inset-inline-start](https://developer.mozilla.org/en-US/docs/Web/CSS/inset-inline-start)
- [left](Web-CSS-Reference-Properties-left--07d3f9e195.md)
- [overlay](Web-CSS-Reference-Properties-overlay--fddcab66ec.md)
- [position](Web-CSS-Reference-Properties-position--eb23718820.md)
- [right](Web-CSS-Reference-Properties-right--3a0610df33.md)
- [top](Web-CSS-Reference-Properties-top--7c0d87a01f.md)

### Selectors

- [::backdrop](Web-CSS-Reference-Selectors--backdrop--aedba70b25.md)

### Glossary terms and definitions

- [Block direction](../glossary/Glossary-Flow_relative_values--0640865cb8.md)
- [Containing block](Web-CSS-Guides-Display-Containing_block--db779886b9.md)
- [Flow relative values](https://developer.mozilla.org/en-US/docs/Glossary/Flow%20relative%20values)
- [Inline direction](../glossary/Glossary-Flow_relative_values--0640865cb8.md)
- [Inset properties](https://developer.mozilla.org/en-US/docs/Glossary/Inset%20properties)
- [Positioning context](../learn_web_development/Learn_web_development-Core-CSS_layout-Positioning--51167f76bb.md)
- [Relative position](Web-CSS-Reference-Properties-position--eb23718820.md)
- [Stacking context](https://developer.mozilla.org/en-US/docs/Glossary/Stacking%20context)
- [Static positioning](../learn_web_development/Learn_web_development-Core-CSS_layout-Positioning--51167f76bb.md)
- [Top layer](https://developer.mozilla.org/en-US/docs/Glossary/Top%20layer)

## Guides

- [Understanding z-index](Web-CSS-Guides-Positioned_layout-Understanding_z-index--8a1e2f1ba1.md)
  - : Presents the notion of stacking context and explains how z-ordering works, with several examples.
- [Stacking without the `z-index` property](Web-CSS-Guides-Positioned_layout-Stacking_without_z-index--2b0b9e0bed.md)
  - : The stacking rules that apply when `z-index` is not used.
- [Stacking floating elements](Web-CSS-Guides-Positioned_layout-Stacking_floating_elements--169c7c04b1.md)
  - : How floating elements are handled with stacking.
- [Using `z-index`](Web-CSS-Guides-Positioned_layout-Using_z-index--8b6f2f0740.md)
  - : How to use `z-index` to change default stacking.
- [Stacking context](Web-CSS-Guides-Positioned_layout-Stacking_context--16209137e3.md)
  - : CSS stacking context, the CSS features that create new stacking contexts, and nested stacking contexts.
- [Learn: positioning](../learn_web_development/Learn_web_development-Core-CSS_layout-Positioning--51167f76bb.md)
  - : The different position values and how to use them.

## Related concepts

- [float](Web-CSS-Reference-Properties-float--aff2662e61.md)
- [clear](Web-CSS-Reference-Properties-clear--b7cab5a4e5.md)
- [transition-property](https://developer.mozilla.org/en-US/docs/Web/CSS/transition-property)
- [transition-behavior](Web-CSS-Reference-Properties-transition-behavior--9d63e930b9.md)
- [Popover API](../web-api/Web-API-Popover_API--416c138a35.md)
- [dialog](../web-html/Web-HTML-Reference-Elements-dialog--decf8a60a2.md) element

- [CSS anchor positioning](Web-CSS-Guides-Anchor_positioning--91b2a2291b.md) module
  - [position-anchor](Web-CSS-Reference-Properties-position-anchor--89b7aaeb70.md)
  - [position-area](Web-CSS-Reference-Properties-position-area--7fb5a4269b.md)
  - [position-try-fallbacks](Web-CSS-Reference-Properties-position-try-fallbacks--82a7eb6445.md)
  - [position-try-order](Web-CSS-Reference-Properties-position-try-order--e2800e30f2.md)
  - [position-try](Web-CSS-Reference-Properties-position-try--c4693cbf03.md) shorthand
  - [position-visibility](Web-CSS-Reference-Properties-position-visibility--537d6dd3f8.md)

- [CSS transforms](Web-CSS-Guides-Transforms--03ddaefe3c.md) module
  - [transform](Web-CSS-Reference-Properties-transform--5b65cb0acf.md)
  - [transform-origin](Web-CSS-Reference-Properties-transform-origin--61efa842a8.md)
  - [translate](https://developer.mozilla.org/en-US/docs/Web/CSS/translate)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Positioned_layout)

## See also

- Other CSS `*-position` properties:
  - [background-position](Web-CSS-Reference-Properties-background-position--996f99cb33.md)
  - [background-position](Web-CSS-Reference-Properties-background-position--996f99cb33.md)
  - [background-position](Web-CSS-Reference-Properties-background-position--996f99cb33.md)
  - [font-synthesis-position](Web-CSS-Reference-Properties-font-synthesis-position--896560c5d6.md)
  - [font-variant-position](Web-CSS-Reference-Properties-font-variant-position--9971c6abd7.md)
  - [list-style-position](Web-CSS-Reference-Properties-list-style-position--1374f1ad1f.md)
  - [mask-position](Web-CSS-Reference-Properties-mask-position--95ae8a9aee.md)
  - [object-position](Web-CSS-Reference-Properties-object-position--befd35a627.md)
  - [offset-position](Web-CSS-Reference-Properties-offset-position--10d76e87bc.md)
  - [ruby-position](Web-CSS-Reference-Properties-ruby-position--161278f66a.md)
  - [text-emphasis-position](Web-CSS-Reference-Properties-text-emphasis-position--3ded1f672e.md)
  - [text-underline-position](Web-CSS-Reference-Properties-text-underline-position--8aab502cd2.md)
- Position-related [data types](Web-CSS-Reference-Values-Data_types--2bc94b08f9.md)
  - [baseline-position](Web-CSS-Reference-Values-baseline-position--4e5055ca2f.md)
  - [content-position](Web-CSS-Reference-Values-content-position--856d07f934.md)
  - [overflow-position](Web-CSS-Reference-Values-overflow-position--a90b252077.md)
  - [self-position](Web-CSS-Reference-Values-self-position--ead081a742.md)
- [CSS Scroll Snap](Web-CSS-Guides-Scroll_snap--4f97903a2d.md) module
  - [Snap positions](https://developer.mozilla.org/en-US/docs/Glossary/Snap%20positions)
