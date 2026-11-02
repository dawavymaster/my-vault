---
title: MDN — CSS lists and counters
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Lists
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 65b007c52f43d980a52fc0337e53afb35a4f91cc85ffd18d3ca590da82a51241
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 310
---

# MDN — CSS lists and counters

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSS counter styles](Web-CSS-Guides-Counter_styles--14e515aa8a.md) · [Using CSS counters](Web-CSS-Guides-Counter_styles-Using_counters--f761d1b90a.md) · [CSS generated content](Web-CSS-Guides-Generated_content--c763742bd2.md) · [Consistent list indentation](Web-CSS-Guides-Lists-Indenting--922aa4733c.md) · [CSS pseudo-elements](Web-CSS-Guides-Pseudo-elements--65c0340b34.md) · [`@counter-style` CSS at-rule](Web-CSS-Reference-At-rules--counter-style--09535adf42.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Lists) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/guides/lists/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/guides/lists/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-module`
- spec-urls: `https://drafts.csswg.org/css-lists/`

## Reference text

The **CSS lists and counters** module enables styling and positioning of list item bullets and manipulating their values with a combination of strings, counters, and other features.

A list item's marker, whether a bullet symbol or ordinal counter, is its defining feature. List items are not limited to [li](../web-html/Web-HTML-Reference-Elements-li--0c366cd0ed.md) elements nested within [ol](../web-html/Web-HTML-Reference-Elements-ol--d71f44885f.md) or [ul](../web-html/Web-HTML-Reference-Elements-ul--e22f246f51.md) elements. Rather, list items are any element with `display: list-item` set.

This module defines CSS features to set and reset a list's counters, set which [counter-styles](Web-CSS-Guides-Counter_styles--14e515aa8a.md) or symbols to use as its markers, and position those markers. It also provides developers with the ability to create customized markers.

## Reference

### Properties

- [counter-increment](Web-CSS-Reference-Properties-counter-increment--ae5a86248d.md)
- [counter-reset](Web-CSS-Reference-Properties-counter-reset--a1ba1b5579.md)
- [counter-set](Web-CSS-Reference-Properties-counter-set--4ef812e0c6.md)
- [list-style-image](Web-CSS-Reference-Properties-list-style-image--8af21a7c54.md)
- [list-style-type](Web-CSS-Reference-Properties-list-style-type--39a80a7b98.md)
- [list-style-position](Web-CSS-Reference-Properties-list-style-position--1374f1ad1f.md)
- [list-style](Web-CSS-Reference-Properties-list-style--6a9651798c.md) shorthand

There is also a `marker-side` property, which is yet to be fully defined or implemented.

### Pseudo-elements

- [::marker](Web-CSS-Reference-Selectors--marker--63e857b3fa.md)

### Functions

- [counter](Web-CSS-Reference-Values-counter--8e0cf4597c.md)
- [counters](Web-CSS-Reference-Values-counters--62b8039616.md)

### Data types

- [`<counter>`](Web-CSS-Reference-Properties-content--d4510d39ad.md)
- [`<counter-name>`](Web-CSS-Reference-Values-counter--8e0cf4597c.md)
- [`<counter-style>`](Web-CSS-Reference-Values-counter--8e0cf4597c.md)

## Guides

- [Consistent list indentation](Web-CSS-Guides-Lists-Indenting--922aa4733c.md)
  - : Explains how to achieve consistent list indentation across different browsers.

- [Using CSS Counters](Web-CSS-Guides-Counter_styles-Using_counters--f761d1b90a.md)
  - : Explains how to use the CSS counter properties to control list counters.

## Related concepts

- [CSS counter styles](Web-CSS-Guides-Counter_styles--14e515aa8a.md)
  - [@counter-style](Web-CSS-Reference-At-rules--counter-style--09535adf42.md) at-rule
  - [`<counter-style-name>`](Web-CSS-Reference-At-rules--counter-style--09535adf42.md) data type
  - [`<symbol>`](Web-CSS-Reference-At-rules--counter-style-symbols--a5fb6a2aee.md) data type
  - [symbols()](https://developer.mozilla.org/en-US/docs/Web/CSS/symbols) function

- [ol](../web-html/Web-HTML-Reference-Elements-ol--d71f44885f.md) `start`, `reversed`, and `type` attributes
- [ul](../web-html/Web-HTML-Reference-Elements-ul--e22f246f51.md) `type` attribute
- [li](../web-html/Web-HTML-Reference-Elements-li--0c366cd0ed.md) `type` and `value` attributes

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Lists)

## See also

- [CSS counter styles](Web-CSS-Guides-Counter_styles--14e515aa8a.md) module
- [CSS pseudo-elements](Web-CSS-Guides-Pseudo-elements--65c0340b34.md) module
- [CSS generated content](Web-CSS-Guides-Generated_content--c763742bd2.md) module
