---
title: MDN — CSS counter styles
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Counter_styles
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 340e32a8f59717d4560d91de81ee19863c427ad1a56455aa336cae442c74d8b4
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 362
---

# MDN — CSS counter styles

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSSCounterStyleRule](../web-api/Web-API-CSSCounterStyleRule--57e2e96389.md) · [Using CSS counters](Web-CSS-Guides-Counter_styles-Using_counters--f761d1b90a.md) · [CSS generated content](Web-CSS-Guides-Generated_content--c763742bd2.md) · [CSS lists and counters](Web-CSS-Guides-Lists--d8a05b0195.md) · [CSS pseudo-elements](Web-CSS-Guides-Pseudo-elements--65c0340b34.md) · [`@counter-style` CSS at-rule](Web-CSS-Reference-At-rules--counter-style--09535adf42.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Counter_styles) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/guides/counter_styles/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/guides/counter_styles/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-module`
- spec-urls: `https://drafts.csswg.org/css-counter-styles/`

## Reference text

The **CSS counter styles** module lets you define your own counter styles to manage the appearance of [markers](Web-CSS-Reference-Selectors--marker--63e857b3fa.md) in lists and counters in [generated content](Web-CSS-Guides-Generated_content--c763742bd2.md). It also enables you to extend native browser list styles with your own customizations.

While we think of counters as numbers, they are actually strings with components that can be incremented. The counter styles module defines the `@counter-style` rule with ten descriptors, which enable developers to precisely define how counters are converted into strings. This module enables defining which characters to use for the counter bullets, the prefix to put before the counter and postfix that comes after, along with how to handle negative values. The descriptors can also set a range to limit the values a counter style can handle, while also providing fallback styles for when the counter value falls outside the defined range or otherwise can't render the counter value. The module also enables defining how the counter is read out loud by speech synthesizers.

## Reference

### Properties

No properties are defined in this module

### Functions

- [symbols()](https://developer.mozilla.org/en-US/docs/Web/CSS/symbols)

### Data types

- [`<counter-style-name>`](Web-CSS-Reference-At-rules--counter-style--09535adf42.md)
- [`<symbol>`](Web-CSS-Reference-At-rules--counter-style-symbols--a5fb6a2aee.md)
- [`<symbols-type>`](Web-CSS-Reference-Values-symbols--4a962ead5c.md)

### At-rules and descriptors

- [@counter-style](Web-CSS-Reference-At-rules--counter-style--09535adf42.md)
  - [system](Web-CSS-Reference-At-rules--counter-style-system--9273f33f24.md)
  - [symbols](Web-CSS-Reference-At-rules--counter-style-symbols--a5fb6a2aee.md)
  - [additive-symbols](Web-CSS-Reference-At-rules--counter-style-additive-symbols--d327afaeb0.md)
  - [negative](Web-CSS-Reference-At-rules--counter-style-negative--3ab97d84cc.md)
  - [prefix](https://developer.mozilla.org/en-US/docs/Web/CSS/@counter-style/prefix)
  - [suffix](https://developer.mozilla.org/en-US/docs/Web/CSS/@counter-style/suffix)
  - [range](Web-CSS-Reference-At-rules--counter-style-range--b8faeb3c5c.md)
  - [pad](Web-CSS-Reference-At-rules--counter-style-pad--827dfe3433.md)
  - [speak-as](Web-CSS-Reference-At-rules--counter-style-speak-as--f185867959.md)
  - [fallback](Web-CSS-Reference-At-rules--counter-style-fallback--8a9b7aa94a.md)

### Interfaces

- [CSSCounterStyleRule](../web-api/Web-API-CSSCounterStyleRule--57e2e96389.md) interface

## Guides

- [Using CSS counters](Web-CSS-Guides-Counter_styles-Using_counters--f761d1b90a.md)
  - : Describes how to use counters to number any HTML element or to perform complex counting.

## Related concepts

[CSS lists and counters](Web-CSS-Guides-Lists--d8a05b0195.md) module:

- [counter-increment](Web-CSS-Reference-Properties-counter-increment--ae5a86248d.md) property
- [counter-reset](Web-CSS-Reference-Properties-counter-reset--a1ba1b5579.md) property
- [counter-set](Web-CSS-Reference-Properties-counter-set--4ef812e0c6.md) property
- [list-style-type](Web-CSS-Reference-Properties-list-style-type--39a80a7b98.md) property
- [list-style](Web-CSS-Reference-Properties-list-style--6a9651798c.md) shorthand property
- [counter()](Web-CSS-Reference-Values-counter--8e0cf4597c.md) function
- [counters()](Web-CSS-Reference-Values-counters--62b8039616.md) function

[CSS pseudo-elements](Web-CSS-Guides-Pseudo-elements--65c0340b34.md) module:

- [::after](Web-CSS-Reference-Selectors--after--632edf527e.md) pseudo-element
- [::before](Web-CSS-Reference-Selectors--before--6ca277e890.md) pseudo-element
- [::marker](Web-CSS-Reference-Selectors--marker--63e857b3fa.md) pseudo-element

[CSS generated content](Web-CSS-Guides-Generated_content--c763742bd2.md) module:

- [content](Web-CSS-Reference-Properties-content--d4510d39ad.md) property

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Counter_styles)

## See also

- [CSS lists and counters](Web-CSS-Guides-Lists--d8a05b0195.md) module
- [CSS pseudo-elements](Web-CSS-Guides-Pseudo-elements--65c0340b34.md) module
- [CSS generated content](Web-CSS-Guides-Generated_content--c763742bd2.md) module
- [Ready-made counter styles](https://w3c.github.io/predefined-counter-styles/#builtins) via W3C (2023)
