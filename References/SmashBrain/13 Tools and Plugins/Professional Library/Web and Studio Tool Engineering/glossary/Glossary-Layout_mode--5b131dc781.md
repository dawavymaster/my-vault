---
title: MDN — Layout mode
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Glossary/Layout_mode
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 96b5324b74233e514385205158453d0de93011e5fe3e4f3b46b702d6bf80c9cd
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 294
---

# MDN — Layout mode

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSS: Cascading Style Sheets](../web-css/Web-CSS--2f6ea8623d.md) · [CSS display](../web-css/Web-CSS-Guides-Display--e14f15843d.md) · [Block and inline layout in normal flow](../web-css/Web-CSS-Guides-Display-Block_and_inline_layout--b41eda4125.md) · [CSS flow layout](../web-css/Web-CSS-Guides-Display-Flow_layout--2c40249bfe.md) · [Visual formatting model](../web-css/Web-CSS-Guides-Display-Visual_formatting_model--150a803093.md) · [CSS flexible box layout](../web-css/Web-CSS-Guides-Flexible_box_layout--e0fc27343d.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Glossary/Layout_mode) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/glossary/layout_mode/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/glossary/layout_mode/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `glossary-definition`

## Reference text

A **layout mode**, sometimes called _layout_, is a [CSS](../web-css/Web-CSS--2f6ea8623d.md) algorithm that determines the position and size of element boxes based on the way they interact with their sibling and ancestor boxes.

There are several layout modes:

- **[Flow layout or normal flow](../web-css/Web-CSS-Guides-Display-Flow_layout--2c40249bfe.md)**
  - : All elements are part of normal flow until you do something to take them out of it. Normal flow includes:
    - **[Block layout](../web-css/Web-CSS-Guides-Display-Block_and_inline_layout--b41eda4125.md)**
      - : Designed for laying out boxes such as paragraphs.
    - **[Inline layout](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Inline_layout)**
      - : Designed for laying out inline items such as text.

- **[Table layout](../web-css/Web-CSS-Guides-Table--48ceb75079.md)**
  - : Designed for laying out tables.
- **Float layout**
  - : Designed to cause an item to position itself left or right with the rest of the content in normal flow wrapping around it.
- **[Positioned layout](../web-css/Web-CSS-Guides-Positioned_layout--463ace1036.md)**
  - : Designed for positioning elements without much interaction with other elements.
- **[Multi-column layout](../web-css/Web-CSS-Guides-Multicol_layout--8f627d03da.md)**
  - : Designed for laying content out in columns as in a newspaper.
- **[Flexible box layout](../web-css/Web-CSS-Guides-Flexible_box_layout--e0fc27343d.md)**
  - : Designed for laying out complex pages that can be resized smoothly.
- **[Grid layout](../web-css/Web-CSS-Guides-Grid_layout--4bc4fb2e41.md)**
  - : Designed for laying out elements relative to a fixed grid.

> [!NOTE]
> Not all [CSS properties](../web-css/Web-CSS-Reference--80e800cf7b.md) apply to all _layout modes_. Most of them apply to one or two of them and have no effect if they are set on an element participating in another layout mode.

## See also

- [Visual formatting model](../web-css/Web-CSS-Guides-Display-Visual_formatting_model--150a803093.md)
- [CSS display](../web-css/Web-CSS-Guides-Display--e14f15843d.md) module
