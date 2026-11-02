---
title: MDN — Gamut
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Glossary/Gamut
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 678cf2a59acf84a8a885219a93dff8cff680712a4437020145bfa2a8bca56cc2
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 189
---

# MDN — Gamut

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Color space](Glossary-Color_space--ad2bcc55fd.md) · [Using media queries](../web-css/Web-CSS-Guides-Media_queries-Using--e3b7e64ac8.md) · [`color-gamut` CSS media feature](../web-css/Web-CSS-Reference-At-rules--media-color-gamut--972912bf42.md) · [`lab()` CSS function](../web-css/Web-CSS-Reference-Values-color_value-lab--5306e7d65c.md) · [`lch()` CSS function](../web-css/Web-CSS-Reference-Values-color_value-lch--d2e8f46bd9.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Glossary/Gamut) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/glossary/gamut/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/glossary/gamut/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `glossary-definition`

## Reference text

A color **gamut** is a subset of colors, usually representing the colors that a display or a printing device can represent.

No display or printer can represent the whole range of colors that a human eye can perceive. The device _gamut_ represents the set that it supports.

Traditionally, in web development, the only gamut used was _[sRGB](https://en.wikipedia.org/wiki/SRGB)_ (Standard Red-Green-Blue), where each color is described using three bytes, one for each primary color. However, "wide-color" monitors and professional printers support a wider range of colors, that can't be represented using this gamut.

Since 2021, browsers have started to provide functionality for other gamuts, like _[Display-P3](Glossary-Color_space--ad2bcc55fd.md)_, widely used in the movie industry, and _[rec2020](Glossary-Color_space--ad2bcc55fd.md)_.

Developers can define different sets of colors for devices supporting larger gamuts using the [@media/color-gamut](../web-css/Web-CSS-Reference-At-rules--media-color-gamut--972912bf42.md) [media feature](../web-css/Web-CSS-Guides-Media_queries-Using--e3b7e64ac8.md). They can describe colors outside the RGB gamut using specific CSS functions like [color_value/lch](../web-css/Web-CSS-Reference-Values-color_value-lch--d2e8f46bd9.md) for the LCH cylindrical coordinate system, or [color_value/lab](../web-css/Web-CSS-Reference-Values-color_value-lab--5306e7d65c.md) for the Lab coordinate system.

## See also

- [_Gamut_](https://en.wikipedia.org/wiki/Gamut) on _Wikipedia_.
