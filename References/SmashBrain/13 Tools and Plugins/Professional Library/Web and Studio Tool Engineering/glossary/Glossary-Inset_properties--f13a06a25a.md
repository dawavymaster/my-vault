---
title: MDN — Inset properties
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Glossary/Inset_properties
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 2872c5e2ee2b4b0e9c70e0864076890b2850f66bb3dd297062e32a9ad2b4f22f
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 250
---

# MDN — Inset properties

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSS anchor positioning](../web-css/Web-CSS-Guides-Anchor_positioning--91b2a2291b.md) · [Using CSS anchor positioning](../web-css/Web-CSS-Guides-Anchor_positioning-Using--5e0a46bf4a.md) · [Layout and the containing block](../web-css/Web-CSS-Guides-Display-Containing_block--db779886b9.md) · [CSS logical properties and values](../web-css/Web-CSS-Guides-Logical_properties_and_values--77b9f3c020.md) · [CSS positioned layout](../web-css/Web-CSS-Guides-Positioned_layout--463ace1036.md) · [`bottom` CSS property](../web-css/Web-CSS-Reference-Properties-bottom--d7c0dcdd85.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Glossary/Inset_properties) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/glossary/inset_properties/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/glossary/inset_properties/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `glossary-definition`

## Reference text

In CSS, **inset properties** control positioned elements' location by specifying offsets from the elements' default positions. There are physical, logical, and shorthand inset properties.

The inset properties include the [top](../web-css/Web-CSS-Reference-Properties-top--7c0d87a01f.md), [left](../web-css/Web-CSS-Reference-Properties-left--07d3f9e195.md), [bottom](../web-css/Web-CSS-Reference-Properties-bottom--d7c0dcdd85.md), and [right](../web-css/Web-CSS-Reference-Properties-right--3a0610df33.md) physical properties, their [inset-block-start](https://developer.mozilla.org/en-US/docs/Web/CSS/inset-block-start), [inset-block-end](https://developer.mozilla.org/en-US/docs/Web/CSS/inset-block-end), [inset-inline-start](https://developer.mozilla.org/en-US/docs/Web/CSS/inset-inline-start), and [inset-inline-end](https://developer.mozilla.org/en-US/docs/Web/CSS/inset-inline-end) flow-relative [logical property](https://developer.mozilla.org/en-US/docs/Glossary/logical%20properties) equivalents, and the [inset-block](https://developer.mozilla.org/en-US/docs/Web/CSS/inset-block), [inset-inline](https://developer.mozilla.org/en-US/docs/Web/CSS/inset-inline), and [inset](../web-css/Web-CSS-Reference-Values-basic-shape-inset--9318927819.md) shorthands.

**Physical properties** reference specific physical sides of an element. Logical properties use directional keywords relative to the block and inline axes. **Block axis** refers to the axis that defines the stacking order of elements in a block layout. The **inline axis** is perpendicular to the block axis, representing the direction along which inline content like text flows within a block. The mapping depends on the element's [writing-mode](../web-css/Web-CSS-Reference-Properties-writing-mode--35c2634f7d.md), [direction](../web-css/Web-CSS-Reference-Properties-direction--2b4002ad01.md), and [text-orientation](../web-css/Web-CSS-Reference-Properties-text-orientation--583f162597.md).

The interpretation of inset properties depends on the value of the [position](../web-css/Web-CSS-Reference-Properties-position--eb23718820.md) property. When `position: absolute` is set, they represent insets from the [containing block](../web-css/Web-CSS-Guides-Display-Containing_block--db779886b9.md) or [anchor element](../web-css/Web-CSS-Guides-Anchor_positioning-Using--5e0a46bf4a.md). With `position: relative`, they represent insets from the box's default margin edge position. With `sticky`, they represent insets from the [scroll container](https://developer.mozilla.org/en-US/docs/Glossary/scroll%20container) edge. The `fixed` value is similar to `absolute`, except the element is positioned and sized relative to its fixed positioning containing block, which is often the viewport.

## See also

- [Layout and the containing block](../web-css/Web-CSS-Guides-Display-Containing_block--db779886b9.md)
- [CSS positioned layout](../web-css/Web-CSS-Guides-Positioned_layout--463ace1036.md) module
- [CSS logical properties and values](../web-css/Web-CSS-Guides-Logical_properties_and_values--77b9f3c020.md) module
- [CSS anchor positioning](../web-css/Web-CSS-Guides-Anchor_positioning--91b2a2291b.md) module
