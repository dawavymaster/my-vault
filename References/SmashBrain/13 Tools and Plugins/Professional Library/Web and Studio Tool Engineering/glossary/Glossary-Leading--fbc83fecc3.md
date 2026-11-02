---
title: MDN — Leading
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Glossary/Leading
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 6440dceec8d17916f5ffd8da475df291d89b779937265b5404bf5be8c00d17a7
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 188
---

# MDN — Leading

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Baseline (typography)](Glossary-Baseline-Typography--f6d79697b0.md) · [`line-height` CSS property](../web-css/Web-CSS-Reference-Properties-line-height--51671039c0.md) · [`text-box` CSS property](../web-css/Web-CSS-Reference-Properties-text-box--d5b41919c1.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Glossary/Leading) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/glossary/leading/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/glossary/leading/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `glossary-definition`

## Reference text

In typography, **leading** is an amount of space included above and below text to provide spacing between lines. Historically, in physical typesetting, pieces of actual [lead](https://en.wikipedia.org/wiki/Lead) were used to implement this spacing, which is where the name comes from.

In CSS, typographic leading is the difference between the content height and the line-height, generally set by the [line-height](../web-css/Web-CSS-Reference-Properties-line-height--51671039c0.md) property. Leading set via `line-height` provides spacing between lines, which can be negative. The space is distributed equally above and below the text, which is referred to as **half-leading**.

The area of a font above the cap baseline is referred to as the _over edge_. The area below the [alphabetic baseline](Glossary-Baseline-Typography--f6d79697b0.md) is referred to as the _under edge_. Likewise, the half-leading above and below a line is referred to as the _over leading_ and _under leading_, respectively.

The half-leading can be trimmed from the block-start edge and block-end edge of a text element's block container using the [text-box](../web-css/Web-CSS-Reference-Properties-text-box--d5b41919c1.md) properties.

## See also

- [line-height](../web-css/Web-CSS-Reference-Properties-line-height--51671039c0.md)
- [text-box](../web-css/Web-CSS-Reference-Properties-text-box--d5b41919c1.md)
- [CSS inline layout](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Inline_layout) module
- [Leading](https://en.wikipedia.org/wiki/Leading) on Wikipedia
- [The Thing With Lead­ing in CSS](https://matthiasott.com/notes/the-thing-with-leading-in-css) on matthiasott.com (2022)
