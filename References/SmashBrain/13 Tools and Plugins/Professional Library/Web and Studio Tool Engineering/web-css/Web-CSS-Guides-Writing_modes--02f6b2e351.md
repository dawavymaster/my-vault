---
title: MDN — CSS writing modes
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Writing_modes
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: a71b329f46bba2a6afb03670223b098b0bfedcd9bd1dfc3eee9cc2873922b887
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 433
---

# MDN — CSS writing modes

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Baseline (typography)](../glossary/Glossary-Baseline-Typography--f6d79697b0.md) · [Leading](../glossary/Glossary-Leading--fbc83fecc3.md) · [CSS: Cascading Style Sheets](Web-CSS--2f6ea8623d.md) · [CSS containment](Web-CSS-Guides-Containment--7e7f415270.md) · [CSS counter styles](Web-CSS-Guides-Counter_styles--14e515aa8a.md) · [CSS display](Web-CSS-Guides-Display--e14f15843d.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Writing_modes) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/guides/writing_modes/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/guides/writing_modes/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-module`
- spec-urls: `['https://drafts.csswg.org/css-writing-modes/', 'https://drafts.csswg.org/css-writing-modes-3/']`

## Reference text

The **CSS writing modes** module defines support for various international writing modes and their combinations, including left-to-right and right-to-left text ordering as well as horizontal and vertical orientations.

A _writing mode_ in CSS is determined by the [writing-mode](Web-CSS-Reference-Properties-writing-mode--35c2634f7d.md), [direction](Web-CSS-Reference-Properties-direction--2b4002ad01.md), and [text-orientation](Web-CSS-Reference-Properties-text-orientation--583f162597.md) properties defined in this module. It is defined primarily in terms of its inline base direction and block flow direction.

Some horizontal languages are left-to-right, including Latin and Indic scripts. Other horizontal languages are written right-to-left, including Hebrew and Arabic scripts. Sometimes text needs to be bidirectional, such as when mixing left-to-right and right-to-left scripts. Some languages can be written with a vertical orientation, for example, Chinese, Japanese, and Korean (CJK) scripts.

The CSS writing modes module addresses the orientations of all writing modes. Other modules, such as the [CSS ruby layout](Web-CSS--2f6ea8623d.md) module, provide rendering models and formatting controls related to the display text annotations.

## Reference

### Properties

- [direction](Web-CSS-Reference-Properties-direction--2b4002ad01.md)
- [glyph-orientation-vertical](https://developer.mozilla.org/en-US/docs/Web/CSS/glyph-orientation-vertical)
- [text-combine-upright](Web-CSS-Reference-Properties-text-combine-upright--fc1e237a01.md)
- [text-orientation](Web-CSS-Reference-Properties-text-orientation--583f162597.md)
- [unicode-bidi](Web-CSS-Reference-Properties-unicode-bidi--1449b132f7.md)
- [writing-mode](Web-CSS-Reference-Properties-writing-mode--35c2634f7d.md)

### Glossary and terms

- [Baseline](../glossary/Glossary-Baseline-Typography--f6d79697b0.md)
- [Internationalization](https://developer.mozilla.org/en-US/docs/Glossary/Internationalization)
- [Localization](https://developer.mozilla.org/en-US/docs/Glossary/Localization)
- [Leading](../glossary/Glossary-Leading--fbc83fecc3.md)

## Guides

- [Creating vertical form controls](Web-CSS-Guides-Writing_modes-Vertical_controls--33440b42da.md)
  - : The article explains how to use the CSS [writing-mode](Web-CSS-Reference-Properties-writing-mode--35c2634f7d.md) and [direction](Web-CSS-Reference-Properties-direction--2b4002ad01.md) properties to create and configure vertical form controls.
- [Introduction to writing mode systems](Web-CSS-Guides-Writing_modes-Writing_mode_systems--19180e1950.md)
  - : A brief overview of writing mode systems and their directionalities.

## Related concepts

[CSS text](Web-CSS-Guides-Text--f85f254c2a.md) module

- [hanging-punctuation](Web-CSS-Reference-Properties-hanging-punctuation--f025bd0a6b.md)
- [hyphens](Web-CSS-Reference-Properties-hyphens--589522cf6e.md)
- [letter-spacing](Web-CSS-Reference-Properties-letter-spacing--b75f62b206.md)
- [line-break](Web-CSS-Reference-Properties-line-break--85a49a38dd.md)
- [overflow-wrap](Web-CSS-Reference-Properties-overflow-wrap--018d7c483b.md)
- [text-align](Web-CSS-Reference-Properties-text-align--b67fb403b7.md)
- [text-align-last](Web-CSS-Reference-Properties-text-align-last--e0b2826560.md)
- [text-indent](Web-CSS-Reference-Properties-text-indent--8619154971.md)
- [text-justify](Web-CSS-Reference-Properties-text-justify--fa0b5b40e5.md)
- [word-break](Web-CSS-Reference-Properties-word-break--45e6101ba1.md)
- [word-spacing](Web-CSS-Reference-Properties-word-spacing--59776ec869.md)

[CSS inline layout](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Inline_layout) module

- [alignment-baseline](Web-CSS-Reference-Properties-alignment-baseline--bc75ffa99d.md)
- [dominant-baseline](Web-CSS-Reference-Properties-dominant-baseline--8f67246ee3.md)
- [line-height](Web-CSS-Reference-Properties-line-height--51671039c0.md)
- [text-box-edge](Web-CSS-Reference-Properties-text-box-edge--4bb3d722bf.md)
- [text-box-trim](Web-CSS-Reference-Properties-text-box-trim--56d29a65b7.md)
- [text-box](Web-CSS-Reference-Properties-text-box--d5b41919c1.md) shorthand
- [text-edge](Web-CSS-Reference-Values-text-edge--c1951f7790.md)

[CSS logical properties and values](Web-CSS-Guides-Logical_properties_and_values--77b9f3c020.md) module

- [Flow relative values](https://developer.mozilla.org/en-US/docs/Glossary/Flow%20relative%20values)
- [Inset properties](https://developer.mozilla.org/en-US/docs/Glossary/Inset%20properties)
- [Logical properties](https://developer.mozilla.org/en-US/docs/Glossary/Logical%20properties)
- [Physical properties](https://developer.mozilla.org/en-US/docs/Glossary/Physical%20properties)

[CSS display](Web-CSS-Guides-Display--e14f15843d.md) module

- [display](https://developer.mozilla.org/en-US/docs/Web/CSS/display)

- [&lt;display-internal&gt;](Web-CSS-Reference-Values-display-internal--571fcfcd70.md)
- [Visual formatting model](Web-CSS-Guides-Display-Visual_formatting_model--150a803093.md)

[CSS generated content](Web-CSS-Guides-Generated_content--c763742bd2.md)

- [quotes](Web-CSS-Reference-Properties-quotes--6f5f37e49e.md)

[SVG](../web-svg/Web-SVG--08f1599d21.md)

- [glyph-orientation-horizontal](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/glyph-orientation-horizontal) *[deprecated]*
- [glyph-orientation-vertical](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/glyph-orientation-vertical) *[deprecated]*
- [writing-mode](../web-svg/Web-SVG-Reference-Attribute-writing-mode--70e6ca8e7b.md)

[HTML](../web-html/Web-HTML--861c0fcac6.md)

- [bdo](../web-html/Web-HTML-Reference-Elements-bdo--84262a9664.md)
- [blockquote](../web-html/Web-HTML-Reference-Elements-blockquote--506412081b.md)
- [q](../web-html/Web-HTML-Reference-Elements-q--7e021ee412.md)
- [ruby](../web-html/Web-HTML-Reference-Elements-ruby--fbbd3f524c.md)
- [sub](../web-html/Web-HTML-Reference-Elements-sub--107e6b3ef8.md)
- [sup](../web-html/Web-HTML-Reference-Elements-sup--00a10e9fd8.md)
- [`dir`](../web-html/Web-HTML-Reference-Global_attributes-dir--8cc75033fd.md) attribute
- [`lang`](../web-html/Web-HTML-Reference-Global_attributes-lang--0d2ec34950.md) attribute

[JavaScript](../web-javascript/Web-JavaScript--814772e047.md)

- [Internationalization guide](../web-javascript/Web-JavaScript-Guide-Internationalization--0d6e1ee681.md)
- [`Intl`](../web-javascript/Web-JavaScript-Reference-Global_Objects-Intl--280c28db7b.md) object

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Writing_modes)

## See also

- [CSS fonts](Web-CSS-Guides-Fonts--8c2bae9eac.md) module
- [CSS ruby layout](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Ruby_layout) module
- [CSS text decoration](Web-CSS-Guides-Text_decoration--09f979270d.md) module
- [CSS counter styles](Web-CSS-Guides-Counter_styles--14e515aa8a.md) module
- [CSS lists](Web-CSS-Guides-Lists--d8a05b0195.md) module
- [CSS containment](Web-CSS-Guides-Containment--7e7f415270.md) module: [contain-intrinsic-block-size](Web-CSS-Reference-Properties-contain-intrinsic-block-size--2f8e1d99cc.md) and [contain-intrinsic-inline-size](Web-CSS-Reference-Properties-contain-intrinsic-inline-size--85f23841c9.md)
- [CSS overflow](Web-CSS-Guides-Overflow--04cf47984e.md) module: [overflow-block](https://developer.mozilla.org/en-US/docs/Web/CSS/overflow-block) and [overflow-inline](Web-CSS-Reference-Properties-overflow-inline--e119afdb57.md)
- [CSS overscroll behavior](Web-CSS-Guides-Overscroll_behavior--44ffceddfe.md) module: [overscroll-behavior-block](Web-CSS-Reference-Properties-overscroll-behavior-block--467b8a7ea5.md) and [overscroll-behavior-inline](Web-CSS-Reference-Properties-overscroll-behavior-inline--edfaa1671d.md)
