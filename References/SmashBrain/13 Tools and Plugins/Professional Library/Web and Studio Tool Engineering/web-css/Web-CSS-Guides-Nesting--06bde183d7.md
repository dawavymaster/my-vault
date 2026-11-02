---
title: MDN — CSS nesting
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Nesting
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: d8e56ead3618341e65a65b0593d2c1a7279834c47e288a3d1f2595eab72d5b7b
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 227
---

# MDN — CSS nesting

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSS cascading and inheritance](Web-CSS-Guides-Cascade--6872787679.md) · [Specificity](Web-CSS-Guides-Cascade-Specificity--2b981d7af4.md) · [CSS nesting at-rules](Web-CSS-Guides-Nesting-At-rules--e9993ae506.md) · [CSS nesting and specificity](Web-CSS-Guides-Nesting-Nesting_and_specificity--01c4ab1346.md) · [Using CSS nesting](Web-CSS-Guides-Nesting-Using--369e006ea9.md) · [CSS selectors](Web-CSS-Guides-Selectors--7e03e72fb3.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Nesting) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/guides/nesting/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/guides/nesting/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-module`
- spec-urls: `https://drafts.csswg.org/css-nesting-1/`

## Reference text

The **CSS nesting** module defines a syntax for nesting selectors, providing the ability to nest one style rule inside another, with the selector of the child rule relative to the selector of the parent rule.

CSS nesting is different from CSS preprocessors such as [Sass](https://sass-lang.com/) in that it is parsed by the browser rather than being pre-compiled by a CSS preprocessor.

CSS nesting helps with the readability, modularity, and maintainability of CSS stylesheets. It also potentially helps reduce the size of CSS files, thereby decreasing the amount of data downloaded by users.

## Reference

### Selectors

- [`&` nesting selector](Web-CSS-Reference-Selectors-Nesting_selector--a4356351ae.md)

## Guides

- [Using CSS nesting](Web-CSS-Guides-Nesting-Using--369e006ea9.md)
  - : Explains how to use CSS nesting.
- [CSS nesting at-rules](Web-CSS-Guides-Nesting-At-rules--e9993ae506.md)
  - : Explains how to nest at-rules.
- [CSS nesting and specificity](Web-CSS-Guides-Nesting-Nesting_and_specificity--01c4ab1346.md)
  - : Explains the differences in specificity when nesting CSS.

## Related concepts

- [Selectors and combinators](Web-CSS-Guides-Selectors-Selectors_and_combinators--a61fcb71e4.md)
- [Pseudo-classes](Web-CSS-Reference-Selectors-Pseudo-classes--ab576c8b21.md)
- [CSS preprocessor](https://developer.mozilla.org/en-US/docs/Glossary/CSS_preprocessor)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Nesting)

## See also

- [Specificity](Web-CSS-Guides-Cascade-Specificity--2b981d7af4.md)
- [CSS cascading and inheritance module](Web-CSS-Guides-Cascade--6872787679.md)
- [CSS selectors module](Web-CSS-Guides-Selectors--7e03e72fb3.md)
