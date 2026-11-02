---
title: MDN — Logical properties
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Glossary/Logical_properties
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: bcfc65464df6ae94ffe0567d64afb35024ea3483a2fb72564afac8ee7182188a
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 358
---

# MDN — Logical properties

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSS logical properties and values](../web-css/Web-CSS-Guides-Logical_properties_and_values--77b9f3c020.md) · [`border-bottom-left-radius` CSS property](../web-css/Web-CSS-Reference-Properties-border-bottom-left-radius--8e3705b096.md) · [`border-end-end-radius` CSS property](../web-css/Web-CSS-Reference-Properties-border-end-end-radius--f1375da742.md) · [`padding-block-end` CSS property](../web-css/Web-CSS-Reference-Properties-padding-block-end--2e70bc85dc.md) · [`padding-bottom` CSS property](../web-css/Web-CSS-Reference-Properties-padding-bottom--19b800ee06.md) · [`right` CSS property](../web-css/Web-CSS-Reference-Properties-right--3a0610df33.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Glossary/Logical_properties) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/glossary/logical_properties/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/glossary/logical_properties/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `glossary-definition`

## Reference text

CSS **logical properties** provide a way to lay out content based on the document's writing mode and direction rather than the physical dimensions of the viewport. This enables more flexible and maintainable designs, especially for websites supporting multiple languages.

Whereas [physical properties](https://developer.mozilla.org/en-US/docs/Glossary/physical%20properties), like [top](../web-css/Web-CSS-Reference-Properties-top--7c0d87a01f.md), [right](../web-css/Web-CSS-Reference-Properties-right--3a0610df33.md), [padding-bottom](../web-css/Web-CSS-Reference-Properties-padding-bottom--19b800ee06.md), and [border-bottom-left-radius](../web-css/Web-CSS-Reference-Properties-border-bottom-left-radius--8e3705b096.md), define positions and features based on physical directions and reference specific sides of an element, logical properties such as [inset-block-start](https://developer.mozilla.org/en-US/docs/Web/CSS/inset-block-start), [inset-inline-end](https://developer.mozilla.org/en-US/docs/Web/CSS/inset-inline-end), [padding-block-end](../web-css/Web-CSS-Reference-Properties-padding-block-end--2e70bc85dc.md), and [border-end-end-radius](../web-css/Web-CSS-Reference-Properties-border-end-end-radius--f1375da742.md) use logical directional keywords that are relative to the content flow along the block and inline axes.

## Block direction

The **block axis** refers to the axis that defines the stacking order of elements in a block layout. It's essentially the direction along which blocks of content — like paragraphs ([p](../web-html/Web-HTML-Reference-Elements-p--efd25df974.md)), headings, and divs ([div](../web-html/Web-HTML-Reference-Elements-div--54711d13fa.md)) — are laid out on a webpage. This is also known as the **block direction**. In left-to-right and left-to-right languages, the block direction is the vertical direction of the content flow, going from top to bottom.

The **block-start** and **block-end** directions represent the _start edge_ and _end edge_ of content along the block axis, or the "from" and "to" directions, respectively, with `block-start` being the equivalent of `top` and `block-end` being the equivalent of `bottom` in horizontal writing modes.

## Inline direction

The **inline axis** is perpendicular to the block axis. The inline axis represents the direction along which inline content such as text flows within a block. This is also known as the **inline direction**. In left-to-right writing modes, like English, the inline direction is horizontal, left-to-right. In right-to-left languages, like Arabic and Hebrew, the inline direction is horizontal, right-to-left.

**Inline-start** and **inline-end** represent the _start edge_ and _end edge_ of content along the inline axis, respectively, with the values and properties `inline-start` and `inline-end` being equivalent to `left` and `right` properties and values in horizontal writing modes. Which ones are equivalent to `right` or `left` depends on the writing direction — for example `inline-start` is `left` in left-to-right languages and `right` in right-to-left languages.

## See also

- [CSS logical properties and values](../web-css/Web-CSS-Guides-Logical_properties_and_values--77b9f3c020.md) module
