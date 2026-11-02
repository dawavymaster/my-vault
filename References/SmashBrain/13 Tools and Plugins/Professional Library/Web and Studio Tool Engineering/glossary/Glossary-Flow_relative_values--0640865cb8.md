---
title: MDN — Flow relative values
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Glossary/Flow_relative_values
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: b565c144d989a6dbd56b2e3738cb5c158e28a1e876639c6c4818bd23358a9c2f
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 431
---

# MDN — Flow relative values

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSS logical properties and values](../web-css/Web-CSS-Guides-Logical_properties_and_values--77b9f3c020.md) · [Basic concepts of logical properties and values](../web-css/Web-CSS-Guides-Logical_properties_and_values-Basic_concepts--64ccc6c1a0.md) · [`text-align` CSS property](../web-css/Web-CSS-Reference-Properties-text-align--b67fb403b7.md) · [`<div>` HTML content division element](../web-html/Web-HTML-Reference-Elements-div--54711d13fa.md) · [`<p>` HTML paragraph element](../web-html/Web-HTML-Reference-Elements-p--efd25df974.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Glossary/Flow_relative_values) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/glossary/flow_relative_values/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/glossary/flow_relative_values/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `glossary-definition`

## Reference text

In CSS, **flow relative values** are directional keyword values relative to an element's block and inline axes. These values include `block-start`, `block-end`, `inline-start`, `inline-end`, `start`, and `end`.

In CSS, [physical properties](https://developer.mozilla.org/en-US/docs/Glossary/physical%20properties) define positions based on physical directions and reference specific sides of an element.

CSS [logical properties](https://developer.mozilla.org/en-US/docs/Glossary/logical%20properties) on the other hand define styles based on the document's writing mode and direction rather than the physical dimensions of the viewport. Logical properties are relative to the content flow and use directional keywords relative to the block and inline axes.

## Block direction

The **block axis** refers to the axis that defines the stacking order of elements in a block layout. It's essentially the direction along which blocks of content — like paragraphs ([p](../web-html/Web-HTML-Reference-Elements-p--efd25df974.md)), headings, and divs ([div](../web-html/Web-HTML-Reference-Elements-div--54711d13fa.md)) — are laid out on a webpage. This is also known as the **block direction**. In left-to-right and right-to-left languages, the block direction is the vertical direction of the content flow, going from top to bottom.

The **block-start** and **block-end** directions represent the _start edge_ and _end edge_ of content along the block axis, or the "from" and "to" directions, respectively, with `block-start` being the equivalent of `top` and `block-end` being the equivalent of `bottom` in horizontal writing modes.

## Inline direction

The **inline axis** is perpendicular to the block axis. The inline axis represents the direction along which inline content like text flows within a block. This is also known as the **inline direction**. In left-to-right writing modes, like English, the inline direction is horizontal, left-to-right. In right-to-left languages, like Arabic and Hebrew, the inline direction is horizontal, right-to-left.

**Inline-start** and **inline-end** represent the _start edge_ and _end edge_ of content along the inline axis, respectively, with the values and properties `inline-start` and `inline-end` being the equivalent of `left` and `right` properties and values in horizontal writing modes. Whether they are equivalent to `right` or `left` depends on the writing direction. For example, `inline-start` is equivalent to `left` in left-to-right languages and `right` in right-to-left languages.

## Start and end

A CSS property's effects can be either one-dimensional or two-dimensional. For example, [text-align](../web-css/Web-CSS-Reference-Properties-text-align--b67fb403b7.md) concerns the inline direction of text only, so is one-dimensional. When contextually constrained to one dimension, the flow-relative keywords are abbreviated to just `start` or `end`.

## See also

- [CSS logical properties and values](../web-css/Web-CSS-Guides-Logical_properties_and_values--77b9f3c020.md) module
- [Basic concepts of logical properties and values](../web-css/Web-CSS-Guides-Logical_properties_and_values-Basic_concepts--64ccc6c1a0.md)
