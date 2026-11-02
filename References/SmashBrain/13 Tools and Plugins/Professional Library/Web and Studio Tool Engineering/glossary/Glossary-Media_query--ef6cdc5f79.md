---
title: MDN — Media query
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Glossary/Media_query
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 14b85f8cd28af3fcc452d2e58473a69f46807a7490da44dc434caf7e898f03c8
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 329
---

# MDN — Media query

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [HTMLImageElement: sizes property](../web-api/Web-API-HTMLImageElement-sizes--ce4723257e.md) · [Window: matchMedia() method](../web-api/Web-API-Window-matchMedia--8e8b5413b9.md) · [Using media queries](../web-css/Web-CSS-Guides-Media_queries-Using--e3b7e64ac8.md) · [`@import` CSS at-rule](../web-css/Web-CSS-Reference-At-rules--import--95293e565f.md) · [`@media` CSS at-rule](../web-css/Web-CSS-Reference-At-rules--media--680d5f3b8d.md) · [HTML: HyperText Markup Language](../web-html/Web-HTML--861c0fcac6.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Glossary/Media_query) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/glossary/media_query/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/glossary/media_query/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `glossary-definition`

## Reference text

A **media query** is a logical expression that is a method for CSS, JavaScript, HTML, and other web languages, to check aspects of the user agent or device that the document is being displayed in, independent of the document contents, to determine whether the associated code block or feature should be applied.

Media queries are used to conditionally apply CSS styles with the CSS [@media](../web-css/Web-CSS-Reference-At-rules--media--680d5f3b8d.md) and [@import](../web-css/Web-CSS-Reference-At-rules--import--95293e565f.md) at-rules and in JavaScript to test and monitor media states such as with the [matchMedia()](../web-api/Web-API-Window-matchMedia--8e8b5413b9.md) method, [matches](https://developer.mozilla.org/en-US/docs/Web/API/MediaQueryList/matches) property, and [change](https://developer.mozilla.org/en-US/docs/Web/API/MediaQueryList/change_event) event. Media queries are used as values of the [`<link>`](../web-html/Web-HTML-Reference-Elements-link--3d96bb0983.md), [`<source>`](../web-html/Web-HTML-Reference-Elements-source--7bd7eb7f37.md), and [`<style>`](../web-html/Web-HTML-Reference-Elements-style--95c6887f65.md) [HTML](../web-html/Web-HTML--861c0fcac6.md) element `media` attributes, conditionally applying the link, source, or style if the media query is true. When a `media` attribute is omitted, it defaults to `true`. Media queries are also used as the value of the [`sizes`](../web-api/Web-API-HTMLImageElement-sizes--ce4723257e.md) attribute of the [img](../web-html/Web-HTML-Reference-Elements-img--54b84efd38.md) element.

Media queries are made up of optional media query modifiers and media types, and zero or more media conditions, along with logical operators.

Media queries are re-evaluated in response to changes in the user environment, such as when a user expands a browser window or flips a mobile device onto its side changing from portrait to landscape orientation.

Multiple comma-separated media queries create a **media query list**. A media query list is true if any of its component media queries are true, and false only if all of its component media queries are false.

A media query may optionally be prefixed by a single media query modifier or `not` or `only`, which in the case of `not`, alters the meaning of the following media query.

## See also

- [Using media queries](../web-css/Web-CSS-Guides-Media_queries-Using--e3b7e64ac8.md)
- [CSS media queries](../web-css/Web-CSS-Guides-Media_queries-Using--e3b7e64ac8.md) module
