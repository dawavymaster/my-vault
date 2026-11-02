---
title: MDN — Comparison of CSS Selectors and XPath
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/XML/XPath/Guides/Comparison_with_CSS_selectors
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 34841760b8863c88f0226944cbb306594de1c550dcf7f4db505818f059a08703
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 194
---

# MDN — Comparison of CSS Selectors and XPath

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSS selectors](../web-css/Web-CSS-Guides-Selectors--7e03e72fb3.md) · [`:has()` CSS pseudo-class](../web-css/Web-CSS-Reference-Selectors--has--96d5097472.md) · [`:host` CSS pseudo-class](../web-css/Web-CSS-Reference-Selectors--host--38d10f8446.md) · [`:scope` CSS pseudo-class](../web-css/Web-CSS-Reference-Selectors--scope--3142de7e72.md) · [Attribute selectors](../web-css/Web-CSS-Reference-Selectors-Attribute_selectors--03a89582bc.md) · [Subsequent-sibling combinator](../web-css/Web-CSS-Reference-Selectors-Subsequent-sibling_combinator--f76bfa303c.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/XML/XPath/Guides/Comparison_with_CSS_selectors) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/xml/xpath/guides/comparison_with_css_selectors/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/xml/xpath/guides/comparison_with_css_selectors/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `guide`

## Reference text

This article seeks to document the difference between CSS Selectors and XPath for web developers to be able to better choose the right tool for the right job.

| [XPath feature](Web-XML-XPath--ac7adad541.md)                                                                                                                                                                             | [CSS equivalent](../web-css/Web-CSS-Guides-Selectors--7e03e72fb3.md)                                                                                                                                               |
| ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| [`ancestor`](Web-XML-XPath-Reference-Axes--59b65b6691.md), [`parent`](Web-XML-XPath-Reference-Axes--59b65b6691.md) or [`preceding-sibling`](Web-XML-XPath-Reference-Axes--59b65b6691.md) axis | [:has()](../web-css/Web-CSS-Reference-Selectors--has--96d5097472.md) selector                                                                                                                                                                |
| [`attribute`](Web-XML-XPath-Reference-Axes--59b65b6691.md) axis                                                                                                                                                 | [Attribute selectors](../web-css/Web-CSS-Reference-Selectors-Attribute_selectors--03a89582bc.md)                                                                                                                   |
| [`child`](Web-XML-XPath-Reference-Axes--59b65b6691.md) axis                                                                                                                                                         | [Child combinator](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/Child_combinator)                                                                                                                         |
| [`descendant`](Web-XML-XPath-Reference-Axes--59b65b6691.md) axis                                                                                                                                               | [Descendant combinator](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/Descendant_combinator)                                                                                                               |
| [`following-sibling`](Web-XML-XPath-Reference-Axes--59b65b6691.md) axis                                                                                                                                 | [Subsequent-sibling combinator](../web-css/Web-CSS-Reference-Selectors-Subsequent-sibling_combinator--f76bfa303c.md) or [Next-sibling combinator](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/Next-sibling_combinator) |
| [`self`](Web-XML-XPath-Reference-Axes--59b65b6691.md) axis                                                                                                                                                           | [:scope](../web-css/Web-CSS-Reference-Selectors--scope--3142de7e72.md) or [:host](../web-css/Web-CSS-Reference-Selectors--host--38d10f8446.md) selector                                                                                                                                               |
