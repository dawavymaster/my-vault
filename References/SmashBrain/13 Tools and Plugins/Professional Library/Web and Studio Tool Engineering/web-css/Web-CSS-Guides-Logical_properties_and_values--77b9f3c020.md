---
title: MDN — CSS logical properties and values
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Logical_properties_and_values
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 6bf727952c51c1919a3f03d6105a481fd8d8619bab479219b325bf885ece8997
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 623
---

# MDN — CSS logical properties and values

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Inset properties](../glossary/Glossary-Inset_properties--f13a06a25a.md) · [CSS backgrounds and borders](Web-CSS-Guides-Backgrounds_and_borders--4e4f6dd022.md) · [CSS box model](Web-CSS-Guides-Box_model--e33c7bade5.md) · [CSS box sizing](Web-CSS-Guides-Box_sizing--0696515fd8.md) · [CSS containment](Web-CSS-Guides-Containment--7e7f415270.md) · [Flow layout and writing modes](Web-CSS-Guides-Display-Flow_layout_and_writing_modes--bf504194e0.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Logical_properties_and_values) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/guides/logical_properties_and_values/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/guides/logical_properties_and_values/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-module`
- spec-urls: `https://drafts.csswg.org/css-logical/`

## Reference text

The **CSS logical properties and values** module defines logical properties and values that can control layout through logical rather than physical direction and dimension mappings. Logical properties define direction‐relative equivalents to their corresponding physical properties.

The start of a line is not always the left side of a line. Different writing systems operate in various directions. For example:

- English and Portuguese are written from left to right with new lines added below the previous ones.
- Hebrew and Arabic are right-to-left languages with new lines again being added below the previous ones.
- In some writing modes, the text lines are vertical, written from top to bottom. Chinese, Vietnamese, Korean, and Japanese are traditionally written vertically, from top to bottom, with each new vertical line added to the left of the previous one.
- Traditional Mongolian is also a top-to-bottom language, but new lines are to the right of previous ones.

The logical properties defined in this module enable defining properties relative to the content's writing direction, rather than a physical direction. This means content translated into languages with different writing modes will be rendered as intended.

Logical properties and values use the abstract terms _block_ and _inline_ to describe the direction in which they flow. The physical meaning of these terms depends on the [writing mode](Web-CSS-Guides-Writing_modes--02f6b2e351.md).

The **block dimension** is perpendicular to the flow of text within a line, i.e., the vertical dimension in horizontal writing modes, and the horizontal dimension in vertical writing modes. For standard English text, it is the vertical dimension.

The **inline dimension** is parallel to the flow of text within a line, i.e., the horizontal dimension in horizontal writing modes, and the vertical dimension in vertical writing modes. For standard English text, it is the horizontal dimension.

CSS was initially designed with only physical coordinates. The logical properties and values module defines flow–relative equivalents for many [values](Web-CSS-Guides-Values_and_units--907911575e.md) and [properties](https://developer.mozilla.org/en-US/docs/Glossary/Property/CSS). Properties that once only accepted physical values (`top`, `bottom`, `left`, `right`) now also accept flow-relative logical values (`block-start`, `block-end`, `inline-start`, `inline-end`).

## Reference

### Properties

- [block-size](https://developer.mozilla.org/en-US/docs/Web/CSS/block-size)
- [border-block](Web-CSS-Reference-Properties-border-block--ef07351146.md)
- [border-block-color](https://developer.mozilla.org/en-US/docs/Web/CSS/border-block-color)
- [border-block-end](Web-CSS-Reference-Properties-border-block-end--603f90a41a.md)
- [border-block-end-color](https://developer.mozilla.org/en-US/docs/Web/CSS/border-block-end-color)
- [border-block-end-style](https://developer.mozilla.org/en-US/docs/Web/CSS/border-block-end-style)
- [border-block-end-width](https://developer.mozilla.org/en-US/docs/Web/CSS/border-block-end-width)
- [border-block-start](Web-CSS-Reference-Properties-border-block-start--f10fa38622.md)
- [border-block-start-color](https://developer.mozilla.org/en-US/docs/Web/CSS/border-block-start-color)
- [border-block-start-style](https://developer.mozilla.org/en-US/docs/Web/CSS/border-block-start-style)
- [border-block-start-width](https://developer.mozilla.org/en-US/docs/Web/CSS/border-block-start-width)
- [border-block-style](https://developer.mozilla.org/en-US/docs/Web/CSS/border-block-style)
- [border-block-width](https://developer.mozilla.org/en-US/docs/Web/CSS/border-block-width)
- [border-end-end-radius](Web-CSS-Reference-Properties-border-end-end-radius--f1375da742.md)
- [border-end-start-radius](Web-CSS-Reference-Properties-border-end-start-radius--41bbb667d2.md)
- [border-inline](Web-CSS-Reference-Properties-border-inline--9115bf9977.md)
- [border-inline-color](https://developer.mozilla.org/en-US/docs/Web/CSS/border-inline-color)
- [border-inline-end](Web-CSS-Reference-Properties-border-inline-end--43b4c2cc49.md)
- [border-inline-end-color](https://developer.mozilla.org/en-US/docs/Web/CSS/border-inline-end-color)
- [border-inline-end-style](https://developer.mozilla.org/en-US/docs/Web/CSS/border-inline-end-style)
- [border-inline-end-width](https://developer.mozilla.org/en-US/docs/Web/CSS/border-inline-end-width)
- [border-inline-start](Web-CSS-Reference-Properties-border-inline-start--49faa0fb13.md)
- [border-inline-start-color](https://developer.mozilla.org/en-US/docs/Web/CSS/border-inline-start-color)
- [border-inline-start-style](https://developer.mozilla.org/en-US/docs/Web/CSS/border-inline-start-style)
- [border-inline-start-width](https://developer.mozilla.org/en-US/docs/Web/CSS/border-inline-start-width)
- [border-inline-style](https://developer.mozilla.org/en-US/docs/Web/CSS/border-inline-style)
- [border-inline-width](https://developer.mozilla.org/en-US/docs/Web/CSS/border-inline-width)
- [border-start-end-radius](Web-CSS-Reference-Properties-border-start-end-radius--e68256a948.md)
- [border-start-start-radius](Web-CSS-Reference-Properties-border-start-start-radius--6192fd642b.md)
- [inline-size](https://developer.mozilla.org/en-US/docs/Web/CSS/inline-size)
- [inset](Web-CSS-Reference-Values-basic-shape-inset--9318927819.md)
- [inset-block](https://developer.mozilla.org/en-US/docs/Web/CSS/inset-block)
- [inset-block-end](https://developer.mozilla.org/en-US/docs/Web/CSS/inset-block-end)
- [inset-block-start](https://developer.mozilla.org/en-US/docs/Web/CSS/inset-block-start)
- [inset-inline](https://developer.mozilla.org/en-US/docs/Web/CSS/inset-inline)
- [inset-inline-end](https://developer.mozilla.org/en-US/docs/Web/CSS/inset-inline-end)
- [inset-inline-start](https://developer.mozilla.org/en-US/docs/Web/CSS/inset-inline-start)
- [margin-block](Web-CSS-Reference-Properties-margin-block--bd6c984f4c.md)
- [margin-block-end](https://developer.mozilla.org/en-US/docs/Web/CSS/margin-block-end)
- [margin-block-start](https://developer.mozilla.org/en-US/docs/Web/CSS/margin-block-start)
- [margin-inline](Web-CSS-Reference-Properties-margin-inline--6d3cac4b34.md)
- [margin-inline-end](https://developer.mozilla.org/en-US/docs/Web/CSS/margin-inline-end)
- [margin-inline-start](https://developer.mozilla.org/en-US/docs/Web/CSS/margin-inline-start)
- [max-block-size](Web-CSS-Reference-Properties-max-block-size--9789fa415f.md)
- [max-inline-size](https://developer.mozilla.org/en-US/docs/Web/CSS/max-inline-size)
- [min-block-size](https://developer.mozilla.org/en-US/docs/Web/CSS/min-block-size)
- [min-inline-size](https://developer.mozilla.org/en-US/docs/Web/CSS/min-inline-size)
- [padding-block](Web-CSS-Reference-Properties-padding-block--74f249264c.md)
- [padding-block-end](Web-CSS-Reference-Properties-padding-block-end--2e70bc85dc.md)
- [padding-block-start](Web-CSS-Reference-Properties-padding-block-start--e69f15182f.md)
- [padding-inline](Web-CSS-Reference-Properties-padding-inline--4d65b6e447.md)
- [padding-inline-end](Web-CSS-Reference-Properties-padding-inline-end--aab9eb0d11.md)
- [padding-inline-start](Web-CSS-Reference-Properties-padding-inline-start--422fd31bc2.md)

### Data types and values

[Flow relative values](https://developer.mozilla.org/en-US/docs/Glossary/Flow%20relative%20values):

- `block-start`
- `block-end`
- `inline-start`
- `inline-end`
- `start`
- `end`

### Glossary terms

- [Flow relative values](https://developer.mozilla.org/en-US/docs/Glossary/Flow%20relative%20values)
- [Inset properties](https://developer.mozilla.org/en-US/docs/Glossary/Inset%20properties)
- [Logical properties](https://developer.mozilla.org/en-US/docs/Glossary/Logical%20properties)
- [Physical properties](https://developer.mozilla.org/en-US/docs/Glossary/Physical%20properties)

## Guides

- [Basic concepts of logical properties and values](Web-CSS-Guides-Logical_properties_and_values-Basic_concepts--64ccc6c1a0.md)
  - : Overview of flow relative properties and values.

- [Logical properties for sizing](Web-CSS-Guides-Logical_properties_and_values-Sizing--17ec20242d.md)
  - : Flow-relative mappings between physical properties and logical properties used for sizing elements on the page.

- [Logical properties for margins, borders, and padding](Web-CSS-Guides-Logical_properties_and_values-Margins_borders_padd--46a8fdedbf.md)
  - : Flow-relative mappings for the various margin, border, and padding properties and their shorthands.

- [Logical properties for floating and positioning](Web-CSS-Guides-Logical_properties_and_values-Floating_and_positio--ac859c373e.md)
  - : Details mappings between the physical and logical values for `float` and `clear`, [inset properties](../glossary/Glossary-Inset_properties--f13a06a25a.md), and `resize`.

## Related concepts

- [caption-side](Web-CSS-Reference-Properties-caption-side--2aba17ddf8.md)
- [clear](Web-CSS-Reference-Properties-clear--b7cab5a4e5.md)
- [float](Web-CSS-Reference-Properties-float--aff2662e61.md)
- [resize](Web-CSS-Reference-Properties-resize--3ee7927915.md)
- [text-align](Web-CSS-Reference-Properties-text-align--b67fb403b7.md)

[CSS box model](Web-CSS-Guides-Box_model--e33c7bade5.md)

- [margin](Web-CSS-Reference-Properties-margin--6cbf8101cb.md) shorthand
- [padding](Web-CSS-Reference-Properties-padding--304cfc6ba6.md) shorthand

[CSS box sizing](Web-CSS-Guides-Box_sizing--0696515fd8.md)

- [max-height](Web-CSS-Reference-Properties-max-height--465bc59496.md)
- [max-width](Web-CSS-Reference-Properties-max-width--b49537626f.md)
- [min-height](Web-CSS-Reference-Properties-min-height--6cda6dc6cf.md)
- [min-width](Web-CSS-Reference-Properties-min-width--d983542a20.md)

[CSS backgrounds and borders](Web-CSS-Guides-Backgrounds_and_borders--4e4f6dd022.md)

- [border-color](Web-CSS-Reference-Properties-border-color--f1fc4640ec.md)
- [border-style](Web-CSS-Reference-Properties-border-style--d125c3721e.md)
- [border-width](Web-CSS-Reference-Properties-border-width--de7e6a6114.md)
- [border](Web-CSS-Reference-Properties-border--0cf5caaf6b.md) shorthand
- [border-radius](Web-CSS-Reference-Properties-border-radius--c4dc916bf2.md)

[CSS positioned layout](Web-CSS-Guides-Positioned_layout--463ace1036.md)

- [top](Web-CSS-Reference-Properties-top--7c0d87a01f.md)
- [right](Web-CSS-Reference-Properties-right--3a0610df33.md)
- [bottom](Web-CSS-Reference-Properties-bottom--d7c0dcdd85.md)
- [left](Web-CSS-Reference-Properties-left--07d3f9e195.md)

[CSS writing modes](Web-CSS-Guides-Writing_modes--02f6b2e351.md)

- [direction](Web-CSS-Reference-Properties-direction--2b4002ad01.md)
- [text-orientation](Web-CSS-Reference-Properties-text-orientation--583f162597.md)
- [writing-mode](Web-CSS-Reference-Properties-writing-mode--35c2634f7d.md)

[CSS containment](Web-CSS-Guides-Containment--7e7f415270.md)

- [contain-intrinsic-block-size](Web-CSS-Reference-Properties-contain-intrinsic-block-size--2f8e1d99cc.md)
- [contain-intrinsic-inline-size](Web-CSS-Reference-Properties-contain-intrinsic-inline-size--85f23841c9.md)

[CSS overflow](Web-CSS-Guides-Overflow--04cf47984e.md)

- [overflow-block](https://developer.mozilla.org/en-US/docs/Web/CSS/overflow-block)
- [overflow-inline](Web-CSS-Reference-Properties-overflow-inline--e119afdb57.md)

[CSS overscroll behavior](Web-CSS-Guides-Overscroll_behavior--44ffceddfe.md)

- [overscroll-behavior-block](Web-CSS-Reference-Properties-overscroll-behavior-block--467b8a7ea5.md)
- [overscroll-behavior-inline](Web-CSS-Reference-Properties-overscroll-behavior-inline--edfaa1671d.md)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Logical_properties_and_values)

## See also

- [Flow layout and writing modes](Web-CSS-Guides-Display-Flow_layout_and_writing_modes--bf504194e0.md)
- [CSS flexible box layout](Web-CSS-Guides-Flexible_box_layout--e0fc27343d.md) module
- [CSS grid layout](Web-CSS-Guides-Grid_layout--4bc4fb2e41.md) module
