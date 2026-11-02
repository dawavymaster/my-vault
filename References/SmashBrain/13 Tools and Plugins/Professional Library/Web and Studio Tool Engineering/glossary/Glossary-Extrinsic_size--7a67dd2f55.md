---
title: MDN — Extrinsic size
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Glossary/Extrinsic_size
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 63ae1a0dd0152f5283efab996ae4b20abe0934e6ec4854428e275ee747626a7b
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 186
---

# MDN — Extrinsic size

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [The box model](../learn_web_development/Learn_web_development-Core-Styling_basics-Box_model--f73d62ca1a.md) · [CSS box sizing](../web-css/Web-CSS-Guides-Box_sizing--0696515fd8.md) · [Layout and the containing block](../web-css/Web-CSS-Guides-Display-Containing_block--db779886b9.md) · [`height` CSS property](../web-css/Web-CSS-Reference-Properties-height--40f535d07f.md) · [`max-width` CSS property](../web-css/Web-CSS-Reference-Properties-max-width--b49537626f.md) · [`min-height` CSS property](../web-css/Web-CSS-Reference-Properties-min-height--6cda6dc6cf.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Glossary/Extrinsic_size) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/glossary/extrinsic_size/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/glossary/extrinsic_size/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `glossary-definition`

## Reference text

In CSS, the **extrinsic size** of an element is determined by its layout context, that is, by constraints imposed from outside the element, without regard for its contents. This is the opposite of an element's [intrinsic size](https://developer.mozilla.org/en-US/docs/Glossary/intrinsic%20size), which is based on its content.

Extrinsic sizing occurs when you explicitly set or constrain the size of an element using [CSS box model](../learn_web_development/Learn_web_development-Core-Styling_basics-Box_model--f73d62ca1a.md) properties such as [width](../web-css/Web-CSS-Reference-Properties-width--b5ceaed3be.md), [height](../web-css/Web-CSS-Reference-Properties-height--40f535d07f.md), [block-size](https://developer.mozilla.org/en-US/docs/Web/CSS/block-size), [inline-size](https://developer.mozilla.org/en-US/docs/Web/CSS/inline-size), [max-width](../web-css/Web-CSS-Reference-Properties-max-width--b49537626f.md), and [min-height](../web-css/Web-CSS-Reference-Properties-min-height--6cda6dc6cf.md).
For example, when you set `width: 200px`, you're specifying an extrinsic size.

Percentage values are also extrinsic; they're calculated relative to the element's [containing block](../web-css/Web-CSS-Guides-Display-Containing_block--db779886b9.md).
For example, `width: 50%` means the width of the element will be `50%` of the width of its containing block, regardless of the content inside the element.

Block-level elements are sized extrinsically. When a width isn't specified, the block element's default width is `auto`, which resolves to `100%` width of its containing block.

## See also

- Related glossary terms:
  - [Intrinsic size](https://developer.mozilla.org/en-US/docs/Glossary/Intrinsic%20size)
- [CSS box sizing](../web-css/Web-CSS-Guides-Box_sizing--0696515fd8.md) module
- [CSS Box Sizing Module Level 3](https://drafts.csswg.org/css-sizing-3/#extrinsic) specification
