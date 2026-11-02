---
title: MDN — CSS flexible box layout
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Flexible_box_layout
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: c845f80cac97d9633a7774f2dbb9914c501a89ebc81735ce3981d173bd4be2af
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 542
---

# MDN — CSS flexible box layout

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Flex](../glossary/Glossary-Flex--4f00f5f7e6.md) · [Flexbox](../glossary/Glossary-Flexbox--6514ef6512.md) · [Flexbox](../learn_web_development/Learn_web_development-Core-CSS_layout-Flexbox--b4668412f8.md) · [CSS box alignment](Web-CSS-Guides-Box_alignment--002ccb327f.md) · [Box alignment in flexbox](Web-CSS-Guides-Box_alignment-In_flexbox--4c2696d4de.md) · [CSS box sizing](Web-CSS-Guides-Box_sizing--0696515fd8.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Flexible_box_layout) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/guides/flexible_box_layout/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/guides/flexible_box_layout/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-module`
- spec-urls: `['https://drafts.csswg.org/css-flexbox-2/', 'https://drafts.csswg.org/css-flexbox/']`

## Reference text

The **CSS flexible box layout** module defines a CSS box model optimized for user interface design, and the layout of items in one dimension. In the flex layout model, the children of a flex container can be laid out in any direction, and can "flex" their sizes, either growing to fill unused space or shrinking to avoid overflowing the parent. Both horizontal and vertical alignment of the children can be easily manipulated.

## Flexible box layout in action

In the following example, a container has been set to `display: flex`, which means that the three child items become flex items. The value of `justify-content` has been set to `space-between` in order to space the items out evenly on the main axis. An equal amount of space is placed between each item with the left and right items being flush with the edges of the flex container. You can also see that the items are stretching on the cross axis, due to the default value of `align-items` being `stretch`. The items stretch to the height of the flex container, making them each appear as tall as the tallest item.

```html live-sample___simple-example
<div class="box">
  <div>One</div>
  <div>Two</div>
  <div>Three <br />has <br />extra <br />text</div>
</div>
```

```css live-sample___simple-example
body {
  font-family: sans-serif;
}

.box {
  border: 2px dotted rgb(96 139 168);
  display: flex;
  justify-content: space-between;
}

.box > * {
  border: 2px solid rgb(96 139 168);
  border-radius: 5px;
  background-color: rgb(96 139 168 / 0.2);
  padding: 1em;
}
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Flexible_box_layout)

## Reference

### Properties

- [align-content](Web-CSS-Reference-Properties-align-content--fd25c475d6.md)
- [align-items](Web-CSS-Reference-Properties-align-items--a05351cdc5.md)
- [align-self](Web-CSS-Reference-Properties-align-self--da11feb303.md)
- [flex](Web-CSS-Reference-Properties-flex--8a44a2eb92.md)
- [flex-basis](Web-CSS-Reference-Properties-flex-basis--597d00d7f1.md)
- [flex-direction](Web-CSS-Reference-Properties-flex-direction--fdb55e33d7.md)
- [flex-flow](Web-CSS-Reference-Properties-flex-flow--1e67d4559e.md)
- [flex-grow](Web-CSS-Reference-Properties-flex-grow--8353ee1147.md)
- [flex-line-count](Web-CSS-Reference-Properties-flex-line-count--c1e11912e5.md)
- [flex-shrink](Web-CSS-Reference-Properties-flex-shrink--b0bb516728.md)
- [flex-wrap](Web-CSS-Reference-Properties-flex-wrap--7d668a6935.md)
- [justify-content](Web-CSS-Reference-Properties-justify-content--63a1418125.md)

### Glossary terms

- [Flexbox](../glossary/Glossary-Flexbox--6514ef6512.md)
- [Flex container](https://developer.mozilla.org/en-US/docs/Glossary/Flex%20container)
- [Flex item](https://developer.mozilla.org/en-US/docs/Glossary/Flex%20item)
- [Main axis](https://developer.mozilla.org/en-US/docs/Glossary/Main%20axis)
- [Cross axis](https://developer.mozilla.org/en-US/docs/Glossary/Cross%20axis)
- [Flex](../glossary/Glossary-Flex--4f00f5f7e6.md)

## Guides

- [Basic concepts of flexbox](Web-CSS-Guides-Flexible_box_layout-Basic_concepts--045069fbb6.md)
  - : An overview of the features of Flexbox.
- [Relationship of flexbox to other layout methods](Web-CSS-Guides-Flexible_box_layout-Relationship_with_other_layout--35b01bc9d8.md)
  - : How Flexbox relates to other layout methods and other CSS specifications.
- [Aligning items in a flex container](Web-CSS-Guides-Flexible_box_layout-Aligning_items--cd42585023.md)
  - : How the box alignment properties work with Flexbox.
- [Ordering flex items](Web-CSS-Guides-Flexible_box_layout-Ordering_items--0bbc13d99e.md)
  - : Explaining the different ways to change the order and direction of items, and covering the potential issues in doing so.
- [Controlling ratios of flex items along the main axis](Web-CSS-Guides-Flexible_box_layout-Controlling_flex_item_ratios--2f8486adda.md)
  - : Explaining the flex-grow, flex-shrink and flex-basis properties.
- [Mastering wrapping of flex items](Web-CSS-Guides-Flexible_box_layout-Wrapping_items--f5e9f9d301.md)
  - : How to create flex containers with multiple lines and control the display of the items in those lines.
- [Typical use cases of flexbox](Web-CSS-Guides-Flexible_box_layout-Use_cases--c25ab51f5c.md)
  - : Common design patterns that are typical Flexbox use cases.
- [CSS layout: flexbox](../learn_web_development/Learn_web_development-Core-CSS_layout-Flexbox--b4668412f8.md)
  - : Learn how to use flexbox layout to create web layouts.
- [Box alignment in flexbox](Web-CSS-Guides-Box_alignment-In_flexbox--4c2696d4de.md)
  - : Details features of [CSS box alignment](Web-CSS-Guides-Box_alignment--002ccb327f.md) which are specific to flexbox.
- [Defining CSS gaps](Web-CSS-Guides-Gaps-Defining_gaps--22b608974f.md)
  - : Understanding and defining gaps in grid, flexbox, and multi-column layouts, including how percentage values are resolved.

## Related concepts

[CSS display module](Web-CSS-Guides-Display--e14f15843d.md)

- [display](https://developer.mozilla.org/en-US/docs/Web/CSS/display)
- [order](Web-CSS-Reference-Properties-order--b618d756a5.md)

[CSS box alignment](Web-CSS-Guides-Box_alignment--002ccb327f.md) module

- [align-content](Web-CSS-Reference-Properties-align-content--fd25c475d6.md)
- [align-items](Web-CSS-Reference-Properties-align-items--a05351cdc5.md)
- [align-self](Web-CSS-Reference-Properties-align-self--da11feb303.md)
- [justify-items](Web-CSS-Reference-Properties-justify-items--8fca263948.md)
- [place-content](Web-CSS-Reference-Properties-place-content--93cf09b7e3.md)
- [place-items](Web-CSS-Reference-Properties-place-items--619692e255.md)

[CSS gaps](Web-CSS-Guides-Gaps--a6854bc75f.md) module

- [column-gap](Web-CSS-Reference-Properties-column-gap--aabc9e1304.md)
- [column-rule](Web-CSS-Reference-Properties-column-rule--fa88431bb7.md)
- [gap](Web-CSS-Reference-Properties-gap--19bf0cc7a8.md)
- [row-gap](Web-CSS-Reference-Properties-row-gap--00c22a8680.md)
- [row-rule](Web-CSS-Reference-Properties-row-rule--66d6bf476d.md)
- [rule](Web-CSS-Reference-Properties-rule--b36613b631.md)
- [rule-color](Web-CSS-Reference-Properties-rule-color--812e428170.md)
- [rule-inset](https://developer.mozilla.org/en-US/docs/Web/CSS/rule-inset)
- [rule-overlap](Web-CSS-Reference-Properties-rule-overlap--859db67066.md)
- [rule-style](Web-CSS-Reference-Properties-rule-style--8d52ab36b7.md)
- [rule-width](Web-CSS-Reference-Properties-rule-width--c4751ddb34.md)

[CSS box sizing](Web-CSS-Guides-Box_sizing--0696515fd8.md) module

- [aspect-ratio](https://developer.mozilla.org/en-US/docs/Web/CSS/aspect-ratio)
- [max-content](https://developer.mozilla.org/en-US/docs/Web/CSS/max-content) value
- [min-content](https://developer.mozilla.org/en-US/docs/Web/CSS/min-content) value
- [fit-content](Web-CSS-Reference-Values-fit-content--7f44424aeb.md) value
- [intrinsic size](https://developer.mozilla.org/en-US/docs/Glossary/intrinsic%20size) glossary term

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Flexible_box_layout)

## See also

- [CSS grid layout](Web-CSS-Guides-Grid_layout--4bc4fb2e41.md) module
- [CSS writing modes](Web-CSS-Guides-Writing_modes--02f6b2e351.md) module
- [Using the multi-keyword syntax with CSS display](Web-CSS-Guides-Display-Multi-keyword_syntax--86028d8cc7.md)
