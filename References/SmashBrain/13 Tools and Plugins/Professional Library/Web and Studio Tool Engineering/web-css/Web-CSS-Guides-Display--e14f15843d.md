---
title: MDN — CSS display
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Display
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 49b682f24ef7c89b874aa153c3f52435a095cce6c7a0ba1fa9f60c7583d077ca
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 539
---

# MDN — CSS display

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Flex](../glossary/Glossary-Flex--4f00f5f7e6.md) · [Grid](../glossary/Glossary-Grid--04d3072cad.md) · [Block and inline layout in normal flow](Web-CSS-Guides-Display-Block_and_inline_layout--b41eda4125.md) · [Block formatting context](Web-CSS-Guides-Display-Block_formatting_context--9311693afb.md) · [Layout and the containing block](Web-CSS-Guides-Display-Containing_block--db779886b9.md) · [CSS flow layout](Web-CSS-Guides-Display-Flow_layout--2c40249bfe.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Display) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/guides/display/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/guides/display/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-module`
- spec-urls: `['https://drafts.csswg.org/css-display/', 'https://drafts.csswg.org/css-display-4/']`

## Reference text

The **CSS display** module defines how the CSS formatting box tree is generated from the document element tree and defines properties controlling it.

## Reference

### Properties

- [display](https://developer.mozilla.org/en-US/docs/Web/CSS/display)
- [order](Web-CSS-Reference-Properties-order--b618d756a5.md)
- [visibility](Web-CSS-Reference-Properties-visibility--1a31c14c53.md)
- [reading-flow](Web-CSS-Reference-Properties-reading-flow--7cf73970ed.md)
- [reading-order](Web-CSS-Reference-Properties-reading-order--df00f84389.md)

### Data types

- [&lt;display-outside&gt;](Web-CSS-Reference-Values-display-outside--f15554de45.md)
- [&lt;display-inside&gt;](Web-CSS-Reference-Values-display-inside--6487ff3002.md)
- [&lt;display-listitem&gt;](https://developer.mozilla.org/en-US/docs/Web/CSS/display-listitem)
- [&lt;display-box&gt;](Web-CSS-Reference-Values-display-box--2e587b0fe3.md)
- [&lt;display-internal&gt;](Web-CSS-Reference-Values-display-internal--571fcfcd70.md)
- [&lt;display-legacy&gt;](Web-CSS-Reference-Values-display-legacy--bd8d1ae772.md)

### Glossary terms and definitions

- [Block](https://developer.mozilla.org/en-US/docs/Glossary/block/css)
- [Block formatting context (BFC)](Web-CSS-Guides-Display-Block_formatting_context--9311693afb.md)
- [Block-level content](https://developer.mozilla.org/en-US/docs/Glossary/Block-level%20content)
- [Containing block](Web-CSS-Guides-Display-Containing_block--db779886b9.md)
- [Flow layout](Web-CSS-Guides-Display-Flow_layout--2c40249bfe.md)
- [Reading order](https://developer.mozilla.org/en-US/docs/Glossary/Reading%20order)
- [Replaced elements](https://developer.mozilla.org/en-US/docs/Glossary/Replaced%20elements)
- [Ruby](https://developer.mozilla.org/en-US/docs/Glossary/Ruby)

## Guides

- [Using the multi-keyword syntax with CSS display](Web-CSS-Guides-Display-Multi-keyword_syntax--86028d8cc7.md)
  - : Describes the multi-keyword syntax and compares this syntax with legacy single-keyword values.
- [Block and inline layout in normal flow](Web-CSS-Guides-Display-Block_and_inline_layout--b41eda4125.md)
  - : The basics of how block and inline elements behave when they are part of the normal flow.
- [Flow layout and overflow](Web-CSS-Guides-Display-Flow_layout_and_overflow--3050cc820e.md)
  - : How overflow works when working with normal flow.
- [Flow layout and writing modes](Web-CSS-Guides-Display-Flow_layout_and_writing_modes--bf504194e0.md)
  - : How flow layout behaves when used with different document writing modes.
- [Introduction to formatting contexts](Web-CSS-Guides-Display-Formatting_contexts--134cfa760a.md)
  - : Formatting contexts, including block, inline, and flex, their behaviors, and use.
- [In flow and out of flow](Web-CSS-Guides-Display-In_flow_and_out_of_flow--bab8e9663a.md)
  - : What takes elements out of flow, and the effect of creating new Block Formatting Contexts.

## Related Concepts

### Properties

- [overflow](https://developer.mozilla.org/en-US/docs/Web/CSS/overflow)
- [transition-behavior](Web-CSS-Reference-Properties-transition-behavior--9d63e930b9.md)

### Glossary terms and definitions

- [Flex](../glossary/Glossary-Flex--4f00f5f7e6.md)
- [Grid](../glossary/Glossary-Grid--04d3072cad.md)
- [Inline formatting context](Web-CSS-Guides-Inline_layout-Inline_formatting_context--ec68fa46d2.md)
- [Inline-level content](https://developer.mozilla.org/en-US/docs/Glossary/Inline-level%20content)

### Guides

- [CSS flexible box layout](Web-CSS-Guides-Flexible_box_layout--e0fc27343d.md) module
  - [Basic concepts of flexbox](Web-CSS-Guides-Flexible_box_layout-Basic_concepts--045069fbb6.md)
  - [Aligning items in a flex container](Web-CSS-Guides-Flexible_box_layout-Aligning_items--cd42585023.md)
  - [Controlling ratios of flex items along the main axis](Web-CSS-Guides-Flexible_box_layout-Controlling_flex_item_ratios--2f8486adda.md)
  - [Mastering wrapping of flex items](Web-CSS-Guides-Flexible_box_layout-Wrapping_items--f5e9f9d301.md)
  - [Ordering flex items](Web-CSS-Guides-Flexible_box_layout-Ordering_items--0bbc13d99e.md)
  - [Relationship of flexbox to other layout methods](Web-CSS-Guides-Flexible_box_layout-Relationship_with_other_layout--35b01bc9d8.md)
  - [Typical use cases of flexbox](Web-CSS-Guides-Flexible_box_layout-Use_cases--c25ab51f5c.md)

- [CSS grid layout](Web-CSS-Guides-Grid_layout--4bc4fb2e41.md) module
  - [Basic concepts of grid layout](Web-CSS-Guides-Grid_layout-Basic_concepts--8380416561.md)
  - [Relationship of grid layout to other layout methods](Web-CSS-Guides-Grid_layout-Relationship_with_other_layout_methods--abbe281e58.md)
  - [Line-based placement](Web-CSS-Guides-Grid_layout-Line-based_placement--5d70959501.md)
  - [Grid template areas](Web-CSS-Guides-Grid_layout-Grid_template_areas--a5bc110bc2.md)
  - [Layout using named grid lines](Web-CSS-Guides-Grid_layout-Named_grid_lines--103c613951.md)
  - [Auto-placement in grid layout](Web-CSS-Guides-Grid_layout-Auto-placement--906bf64cee.md)
  - [Box alignment in grid layout](Web-CSS-Guides-Grid_layout-Box_alignment--e046ba9b0f.md)
  - [Grids, logical values and writing modes](Web-CSS-Guides-Grid_layout-Logical_values_and_writing_modes--d956d1d2cc.md)
  - [CSS grid layout and accessibility](Web-CSS-Guides-Grid_layout-Accessibility--0d19cf0837.md)
  - [Realizing common layouts using grids](Web-CSS-Guides-Grid_layout-Common_grid_layouts--7ba831bacf.md)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Display)

## See also

- [CSS lists and counters](Web-CSS-Guides-Lists--d8a05b0195.md) module
- [CSS ruby layout](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Ruby_layout) module
- [CSS table](Web-CSS-Guides-Table--48ceb75079.md) module
- [Visual formatting model](Web-CSS-Guides-Display-Visual_formatting_model--150a803093.md)
