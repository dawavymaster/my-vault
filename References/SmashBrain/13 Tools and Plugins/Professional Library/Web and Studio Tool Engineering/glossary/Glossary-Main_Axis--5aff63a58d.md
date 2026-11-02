---
title: MDN — Main axis
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Glossary/Main_Axis
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: c19b578b0e415305f2c0e6ecaf172bc433b8b866a259c21799135bae5294599a
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 220
---

# MDN — Main axis

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Flexbox](Glossary-Flexbox--6514ef6512.md) · [Aligning items in a flex container](../web-css/Web-CSS-Guides-Flexible_box_layout-Aligning_items--cd42585023.md) · [Basic concepts of flexbox](../web-css/Web-CSS-Guides-Flexible_box_layout-Basic_concepts--045069fbb6.md) · [Controlling ratios of flex items along the main axis](../web-css/Web-CSS-Guides-Flexible_box_layout-Controlling_flex_item_ratios--2f8486adda.md) · [`flex` CSS property](../web-css/Web-CSS-Reference-Properties-flex--8a44a2eb92.md) · [`flex-basis` CSS property](../web-css/Web-CSS-Reference-Properties-flex-basis--597d00d7f1.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Glossary/Main_Axis) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/glossary/main_axis/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/glossary/main_axis/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `glossary-definition`

## Reference text

The main axis in [flexbox](Glossary-Flexbox--6514ef6512.md) is defined by the direction set by the [flex-direction](../web-css/Web-CSS-Reference-Properties-flex-direction--fdb55e33d7.md) property. There are four possible values for `flex-direction`. These are:

- `row`
- `row-reverse`
- `column`
- `column-reverse`

Should you choose `row` or `row-reverse` then your main axis will run along the row in the inline direction.

[Source image: In this image the flex-direction is row which forms the main axis](https://developer.mozilla.org/en-US/docs/Glossary/Main_Axis/basics1.png)

Choose `column` or `column-reverse` and your main axis will run top to bottom of the page in the block direction.

[Source image: Three flex items taking up the full width of the container, displayed one below the other in code order. Flex-direction is set to column. The main axis is vertical i.e., from top to bottom](https://developer.mozilla.org/en-US/docs/Glossary/Main_Axis/basics2.png)

On the main axis you can control the sizing of flex items by adding any available space to the items themselves, by way of `flex` properties on the items. Or, you can control the space between and around items by using the `justify-content` property.

## See also

### Property reference

- [flex-basis](../web-css/Web-CSS-Reference-Properties-flex-basis--597d00d7f1.md)
- [flex-direction](../web-css/Web-CSS-Reference-Properties-flex-direction--fdb55e33d7.md)
- [flex-grow](../web-css/Web-CSS-Reference-Properties-flex-grow--8353ee1147.md)
- [flex-shrink](../web-css/Web-CSS-Reference-Properties-flex-shrink--b0bb516728.md)
- [justify-content](../web-css/Web-CSS-Reference-Properties-justify-content--63a1418125.md)
- [flex](../web-css/Web-CSS-Reference-Properties-flex--8a44a2eb92.md)

### Further reading

- CSS flexbox guides:
  - [Basic concepts of flexbox](../web-css/Web-CSS-Guides-Flexible_box_layout-Basic_concepts--045069fbb6.md)
  - [Aligning items in a flex container](../web-css/Web-CSS-Guides-Flexible_box_layout-Aligning_items--cd42585023.md)
  - [Controlling Ratios of flex items along the main axis](../web-css/Web-CSS-Guides-Flexible_box_layout-Controlling_flex_item_ratios--2f8486adda.md)
