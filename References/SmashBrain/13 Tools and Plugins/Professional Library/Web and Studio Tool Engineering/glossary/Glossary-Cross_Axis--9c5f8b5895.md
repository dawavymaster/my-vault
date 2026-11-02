---
title: MDN — Cross Axis
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Glossary/Cross_Axis
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 56fbc65fd257dc4168ada6e03cc163c3a6202195b9d5d671e47f634c2143742c
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 164
---

# MDN — Cross Axis

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Flex](Glossary-Flex--4f00f5f7e6.md) · [Flexbox](Glossary-Flexbox--6514ef6512.md) · [Grid](Glossary-Grid--04d3072cad.md) · [Aligning items in a flex container](../web-css/Web-CSS-Guides-Flexible_box_layout-Aligning_items--cd42585023.md) · [Basic concepts of flexbox](../web-css/Web-CSS-Guides-Flexible_box_layout-Basic_concepts--045069fbb6.md) · [Mastering wrapping of flex items](../web-css/Web-CSS-Guides-Flexible_box_layout-Wrapping_items--f5e9f9d301.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Glossary/Cross_Axis) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/glossary/cross_axis/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/glossary/cross_axis/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `glossary-definition`

## Reference text

The **cross axis** in [flexbox](Glossary-Flexbox--6514ef6512.md) runs perpendicular to the [main axis](https://developer.mozilla.org/en-US/docs/Glossary/main%20axis), therefore if your [flex-direction](../web-css/Web-CSS-Reference-Properties-flex-direction--fdb55e33d7.md) is either `row` or `row-reverse` then the cross axis runs down the columns.

[Source image: The cross axis runs down the column](https://developer.mozilla.org/en-US/docs/Glossary/Cross_Axis/basics3.png)

If your main axis is `column` or `column-reverse` then the cross axis runs along the rows.

[Source image: The cross axis runs along the row.](https://developer.mozilla.org/en-US/docs/Glossary/Cross_Axis/basics4.png)

Alignment of items on the cross axis is achieved with the `align-items` property on the flex container or `align-self` property on individual items. In the case of a multi-line flex container, with additional space on the cross axis, you can use `align-content` to control the spacing of the rows.

## See also

### Property reference

- [align-content](../web-css/Web-CSS-Reference-Properties-align-content--fd25c475d6.md)
- [align-items](../web-css/Web-CSS-Reference-Properties-align-items--a05351cdc5.md)
- [align-self](../web-css/Web-CSS-Reference-Properties-align-self--da11feb303.md)
- [flex-wrap](../web-css/Web-CSS-Reference-Properties-flex-wrap--7d668a6935.md)
- [flex-direction](../web-css/Web-CSS-Reference-Properties-flex-direction--fdb55e33d7.md)
- [flex](../web-css/Web-CSS-Reference-Properties-flex--8a44a2eb92.md)
- [flex-basis](../web-css/Web-CSS-Reference-Properties-flex-basis--597d00d7f1.md)
- [flex-flow](../web-css/Web-CSS-Reference-Properties-flex-flow--1e67d4559e.md)
- [flex-grow](../web-css/Web-CSS-Reference-Properties-flex-grow--8353ee1147.md)
- [flex-shrink](../web-css/Web-CSS-Reference-Properties-flex-shrink--b0bb516728.md)
- [justify-content](../web-css/Web-CSS-Reference-Properties-justify-content--63a1418125.md)
- [order](../web-css/Web-CSS-Reference-Properties-order--b618d756a5.md)

### Further reading

CSS flexbox guides:

- [Basic concepts of flexbox](../web-css/Web-CSS-Guides-Flexible_box_layout-Basic_concepts--045069fbb6.md)
- [Aligning items in a flex container](../web-css/Web-CSS-Guides-Flexible_box_layout-Aligning_items--cd42585023.md)
- [Mastering wrapping of flex items](../web-css/Web-CSS-Guides-Flexible_box_layout-Wrapping_items--f5e9f9d301.md)
- Related glossary terms:
  - [Flex](Glossary-Flex--4f00f5f7e6.md)
  - [Flex Container](https://developer.mozilla.org/en-US/docs/Glossary/Flex%20Container)
  - [Flex Item](https://developer.mozilla.org/en-US/docs/Glossary/Flex%20Item)
  - [Grid](Glossary-Grid--04d3072cad.md)
