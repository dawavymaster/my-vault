---
title: MDN — CSS conditional rules
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Conditional_rules
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: fac30595d8c0c98cbfde8b517f6508846a8b978343d61b527bb85afbe90377ab
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 993
---

# MDN — CSS conditional rules

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Parse](../glossary/Glossary-Parse--f9d910a246.md) · [Supporting older browsers](../learn_web_development/Learn_web_development-Core-CSS_layout-Supporting_Older_Browsers--366f88252e.md) · [Implementing feature detection](../learn_web_development/Learn_web_development-Extensions-Testing-Feature_detection--da6a160c6d.md) · [CSS](../web-api/Web-API-CSS--1356f1370b.md) · [CSS: supports() static method](../web-api/Web-API-CSS-supports_static--8a10e3a39c.md) · [CSSRule](../web-api/Web-API-CSSRule--b0ce4dbfc0.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Conditional_rules) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/guides/conditional_rules/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/guides/conditional_rules/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-module`
- spec-urls: `['https://drafts.csswg.org/css-conditional-5/', 'https://drafts.csswg.org/css-conditional-4/', 'https://drafts.csswg.org/css-conditional-3/']`

## Reference text

The **CSS conditional rules** module defines CSS media and support queries, enabling you to define styles that are only applied if specific conditions are met. The conditional rules defined in this module are based on device, user-agent, and viewport capabilities. With conditional rules, you can target CSS styles based on query values or browser and device features, independent of the document being rendered.

The first CSS conditional rules were [media types](Web-CSS-Reference-At-rules--media--680d5f3b8d.md) specifying the intended destination medium for the linked styles, for example `screen` or `print`. These were set as the value of the HTML [link](../web-html/Web-HTML-Reference-Elements-link--3d96bb0983.md) and [style](../web-html/Web-HTML-Reference-Elements-style--95c6887f65.md) elements' `media` attributes or as a comma-separated list of media types within an [@import](Web-CSS-Reference-At-rules--import--95293e565f.md) statement or at-rule. The ability to conditionally apply CSS rules has been greatly expanded since the CSS 2.1 and HTML 4.01 implementations that limited conditional queries to a few media types.

CSS conditional rules now include feature queries; the `@supports` at-rule enables targeting CSS styles based on a user-agent's CSS capabilities. Additional conditions include which selector, font-formats, and font-techs are supported.

The CSS conditional rules module also expands `@media` to enable nesting at-rules, with the related [CSS media queries](Web-CSS-Guides-Media_queries--5f79203313.md) module removing unused media types and adding many media features and conditions that can be targeted.

The [CSS container queries module](Web-CSS-Guides-Containment-Container_queries--5b4eada970.md) defines similar conditional rules, but based on an element's parent rather than the viewport.

There are plans to further extend possible queries by adding the generalized conditional rule `@when` and the chained conditional rule `@else`. These two at-rules are not yet supported.

## Reference

### Properties

- [container](Web-CSS-Reference-Properties-container--bc8d4ea37b.md)
- [container-name](Web-CSS-Reference-Properties-container-name--54c0932826.md)
- [container-type](Web-CSS-Reference-Properties-container-type--5900aa71a5.md)

### At-rules and descriptors

- [@container](Web-CSS-Reference-At-rules--container--a7e66e5148.md)
  - [`aspect-ratio`](Web-CSS-Reference-At-rules--container--a7e66e5148.md)
  - [`block-size`](Web-CSS-Reference-At-rules--container--a7e66e5148.md)
  - [`fallback`](Web-CSS-Reference-At-rules--container--a7e66e5148.md)
  - [`height`](Web-CSS-Reference-At-rules--container--a7e66e5148.md)
  - [`inline-size`](Web-CSS-Reference-At-rules--container--a7e66e5148.md)
  - [`orientation`](Web-CSS-Reference-At-rules--container--a7e66e5148.md)
  - [`scrollable`](Web-CSS-Reference-At-rules--container--a7e66e5148.md)
  - [`snapped`](Web-CSS-Reference-At-rules--container--a7e66e5148.md)
  - [`stuck`](Web-CSS-Reference-At-rules--container--a7e66e5148.md)
  - [`width`](Web-CSS-Reference-At-rules--container--a7e66e5148.md)
- [@media](Web-CSS-Reference-At-rules--media--680d5f3b8d.md)
- [@supports](Web-CSS-Reference-At-rules--supports--839e2c398e.md)

The CSS conditional rules module also introduces the `@else` and `@when` at-rules. Currently, no browsers support these features.

### Functions

- [`anchored()`](Web-CSS-Reference-At-rules--container--a7e66e5148.md)
- [`style()`](Web-CSS-Reference-At-rules--container--a7e66e5148.md)
- [`font-tech()`](Web-CSS-Reference-At-rules--supports--839e2c398e.md)
- [`font-format()`](Web-CSS-Reference-At-rules--supports--839e2c398e.md)
- [`scroll-state()`](Web-CSS-Reference-At-rules--container--a7e66e5148.md)
- [`selector()`](Web-CSS-Reference-At-rules--supports--839e2c398e.md)
- [`supports()`](Web-CSS-Reference-At-rules--import--95293e565f.md)

The CSS conditional rules module also introduces a `media()` CSS function. Currently, no browsers support this feature.

### data types

- [`<container-name>`](Web-CSS-Reference-At-rules--container--a7e66e5148.md)
- [`<style-feature>`](Web-CSS-Reference-At-rules--container--a7e66e5148.md)
- [Container relative `<length>` units](Web-CSS-Reference-Values-length--3aea6e399e.md)
- [`<media-query>`](Web-CSS-Guides-Media_queries-Using--e3b7e64ac8.md)
- [`<supports-condition>`](Web-CSS-Reference-At-rules--import--95293e565f.md)
- `<supports-feature>` (see [`supports()`](Web-CSS-Reference-At-rules--import--95293e565f.md))

### Interfaces

- [CSSConditionRule](https://developer.mozilla.org/en-US/docs/Web/API/CSSConditionRule)
- [CSSMediaRule](https://developer.mozilla.org/en-US/docs/Web/API/CSSMediaRule)
- [CSSSupportsRule](https://developer.mozilla.org/en-US/docs/Web/API/CSSSupportsRule)
- [supports()](../web-api/Web-API-CSS-supports_static--8a10e3a39c.md) method

### Terms and glossary definitions

- [Media](https://developer.mozilla.org/en-US/docs/Glossary/media/CSS)
- Supports query (See [feature query](Web-CSS-Guides-Conditional_rules-Using_feature_queries--71600474ed.md))

## Guides

- [Using CSS feature queries](Web-CSS-Guides-Conditional_rules-Using_feature_queries--71600474ed.md)
  - : Selectively applying CSS rules after checking browser support for the specified properties and values via feature queries.

- [Using CSS media queries](Web-CSS-Guides-Media_queries-Using--e3b7e64ac8.md)
  - : Introduces media queries, their syntax, and the operators and media features that are used to construct media query expressions.

- [Supporting older browsers: feature queries](../learn_web_development/Learn_web_development-Core-CSS_layout-Supporting_Older_Browsers--366f88252e.md)
  - : How to use feature queries to target CSS based on the browser's level of support for web features.

- [Browser feature detection: CSS `@supports`](../learn_web_development/Learn_web_development-Extensions-Testing-Feature_detection--da6a160c6d.md)
  - : A look at JavaScript and CSS feature detection, including CSS `@supports`.

- [Using container scroll-state queries](Web-CSS-Guides-Conditional_rules-Container_scroll-state_queries--e7e62f5d54.md)
  - : Using container scroll-state queries, with an example of each type.

## Related concepts

- [CSS cascading and inheritance](Web-CSS-Guides-Cascade--6872787679.md) module
  - [@import](Web-CSS-Reference-At-rules--import--95293e565f.md) at-rule

- [CSS media queries](Web-CSS-Guides-Media_queries--5f79203313.md) module
  - [`<media-feature>`](Web-CSS-Reference-At-rules--media--680d5f3b8d.md)
  - [`<media-type>`](Web-CSS-Reference-At-rules--media--680d5f3b8d.md)
  - [`<media-condition>`](Web-CSS-Reference-At-rules--media--680d5f3b8d.md)
  - [`<media-query-list>`](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/media)
  - [CSS logical operators](Web-CSS-Reference-At-rules--media--680d5f3b8d.md) (`not`, `or`, and `and`)

- [CSSOM view](Web-CSS-Guides-CSSOM_view--bb376b7a69.md) module
  - [CSS](../web-api/Web-API-CSS--1356f1370b.md) API
  - [CSSGroupingRule](https://developer.mozilla.org/en-US/docs/Web/API/CSSGroupingRule) API
  - [MediaQueryList](../web-api/Web-API-MediaQueryList--fc68bb5536.md) API
  - [CSSRule](../web-api/Web-API-CSSRule--b0ce4dbfc0.md) API
  - [MediaList](../web-api/Web-API-MediaList--7e15f21003.md) interface
    - [MediaList.mediaText](https://developer.mozilla.org/en-US/docs/Web/API/MediaList/mediaText) property

- [CSS syntax](Web-CSS-Guides-Syntax--364bd38e93.md) module
  - [@charset](Web-CSS-Reference-At-rules--charset--0f36d83046.md) declaration
  - [at-rule](Web-CSS-Guides-Syntax-At-rules--2742f2b06e.md) term
  - [`invalid`](Web-CSS-Guides-Syntax-Error_handling--fdbab564ee.md) term
  - [parse](../glossary/Glossary-Parse--f9d910a246.md) term
  - [style rule](https://developer.mozilla.org/en-US/docs/Web/API/CSSStyleRule) term

- [CSS namespaces](Web-CSS-Guides-Namespaces--e14b4fa6cf.md) module
  - [@namespace](Web-CSS-Reference-At-rules--namespace--fe9df6c097.md) at-rule

- [CSS anchor positioning](Web-CSS-Guides-Anchor_positioning--91b2a2291b.md) module
  - [Using anchored container queries](Web-CSS-Guides-Anchor_positioning-Anchored_container_queries--5b0742fa9d.md)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Conditional_rules)

## See also

- [CSS container queries](Web-CSS-Guides-Containment-Container_queries--5b4eada970.md) module
- [CSS media queries](Web-CSS-Guides-Media_queries--5f79203313.md) module
- [CSS cascading and inheritance](Web-CSS-Guides-Cascade--6872787679.md) module
