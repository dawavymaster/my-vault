---
title: MDN — Ink overflow
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Glossary/Ink_overflow
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 8b2ab1e139d8e1c60b65785639c2281870f0cf24fc4a9f9b2a2f1658e76ab140
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 173
---

# MDN — Ink overflow

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Overflowing content](../learn_web_development/Learn_web_development-Core-Styling_basics-Overflow--366d8de2dc.md) · [CSS backgrounds and borders](../web-css/Web-CSS-Guides-Backgrounds_and_borders--4e4f6dd022.md) · [Introduction to formatting contexts](../web-css/Web-CSS-Guides-Display-Formatting_contexts--134cfa760a.md) · [CSS overflow](../web-css/Web-CSS-Guides-Overflow--04cf47984e.md) · [CSS text decoration](../web-css/Web-CSS-Guides-Text_decoration--09f979270d.md) · [`box-shadow` CSS property](../web-css/Web-CSS-Reference-Properties-box-shadow--3671c335c8.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Glossary/Ink_overflow) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/glossary/ink_overflow/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/glossary/ink_overflow/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `glossary-definition`

## Reference text

The **ink overflow** of a box refers to the part of the box and its contents that creates a visual effect outside of the box's border box. Being visual only, ink overflow does not affect layout as it has no impact on box model properties.

Ink overflow is the overflow of painting effects such as [box shadows](../web-css/Web-CSS-Reference-Properties-box-shadow--3671c335c8.md), [border images](../web-css/Web-CSS-Guides-Backgrounds_and_borders--4e4f6dd022.md), [text decoration](../web-css/Web-CSS-Guides-Text_decoration--09f979270d.md), [outlines](../web-css/Web-CSS-Reference-Properties-outline--293c0829fe.md), etc. that do not affect layout or otherwise extend the scrollable overflow area. Ink overflow is also the overhanging of glyphs, such as ascenders and descenders extending outside the em box.

As [replaced elements](https://developer.mozilla.org/en-US/docs/Glossary/replaced%20elements) always establish an independent [formatting context](../web-css/Web-CSS-Guides-Display-Formatting_contexts--134cfa760a.md), any overflow of replaced content is always ink overflow (as opposed to [scrollable overflow](../learn_web_development/Learn_web_development-Core-Styling_basics-Overflow--366d8de2dc.md)).

## See also

- [CSS overflow module](../web-css/Web-CSS-Guides-Overflow--04cf47984e.md)
