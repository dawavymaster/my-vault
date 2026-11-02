---
title: MDN — CSS media queries
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Media_queries
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 2dd81017ea9aaccee73cb67c2572efbf399f8131ff1478e2d131720f916168cb
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 785
---

# MDN — CSS media queries

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Media query](../glossary/Glossary-Media_query--ef6cdc5f79.md) · [Viewport](../glossary/Glossary-Viewport--80a2af57d9.md) · [Media query fundamentals](../learn_web_development/Learn_web_development-Core-CSS_layout-Media_queries--e5ae2dec11.md) · [Responsive web design](../learn_web_development/Learn_web_development-Core-CSS_layout-Responsive_Design--2133b888e0.md) · [CSS Object Model (CSSOM)](../web-api/Web-API-CSS_Object_Model--bfdc281145.md) · [Device Posture API](../web-api/Web-API-Device_Posture_API--aad80d5b5a.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Media_queries) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/guides/media_queries/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/guides/media_queries/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-module`
- spec-urls: `['https://drafts.csswg.org/mediaqueries-3/', 'https://drafts.csswg.org/mediaqueries/', 'https://drafts.csswg.org/mediaqueries-5/']`

## Reference text

The **CSS media queries** module enables testing and querying of viewport values and browser or device features, to conditionally apply CSS styles based on the current user environment. Media queries are used in the CSS `@media` rule and other contexts and languages such as HTML and JavaScript.

Media queries are a key component of [responsive design](../learn_web_development/Learn_web_development-Core-CSS_layout-Responsive_Design--2133b888e0.md). They enable conditional setting of CSS styles depending on the presence or value of device characteristics. It's common to use a media query based on [viewport](../glossary/Glossary-Viewport--80a2af57d9.md) size to set appropriate layouts on devices with different screen sizes — for example three columns on a wide screen or a single column on a narrow screen.

Other common examples include increasing the font size and hiding navigation menus when printing a page, adjusting the padding between paragraphs when a page is viewed in portrait or landscape mode, or increasing the size of buttons to provide a larger hit area on touchscreens.

In [CSS](Web-CSS--2f6ea8623d.md), use the [@media](Web-CSS-Reference-At-rules--media--680d5f3b8d.md) [at-rule](Web-CSS-Guides-Syntax-At-rules--2742f2b06e.md) to conditionally apply part of a style sheet based on the result of a media query. To conditionally apply an entire style sheet, use [@import](Web-CSS-Reference-At-rules--import--95293e565f.md).

When designing reusable HTML components, you may also use [container queries](Web-CSS-Guides-Containment-Container_queries--5b4eada970.md), which allow you to apply styles based on the size of a containing element rather than the viewport or other device characteristics.

## Reference

### At-rules and descriptors

- [@import](Web-CSS-Reference-At-rules--import--95293e565f.md)
- [@custom-media](Web-CSS-Reference-At-rules--custom-media--0113dc7e25.md)
- [@media](Web-CSS-Reference-At-rules--media--680d5f3b8d.md)
  - [any-hover](https://developer.mozilla.org/en-US/docs/Web/CSS/@media/any-hover)
  - [any-pointer](Web-CSS-Reference-At-rules--media-any-pointer--9499db09d9.md)
  - [aspect-ratio](Web-CSS-Reference-At-rules--media-aspect-ratio--606cf88f3f.md)
  - [color](Web-CSS-Reference-At-rules--media-color--9cadd6e8bb.md)
  - [color-gamut](Web-CSS-Reference-At-rules--media-color-gamut--972912bf42.md)
  - [color-index](Web-CSS-Reference-At-rules--media-color-index--61e95faf56.md)
  - [device-aspect-ratio](https://developer.mozilla.org/en-US/docs/Web/CSS/@media/device-aspect-ratio)
  - [device-height](https://developer.mozilla.org/en-US/docs/Web/CSS/@media/device-height)
  - [device-width](https://developer.mozilla.org/en-US/docs/Web/CSS/@media/device-width)
  - [display-mode](Web-CSS-Reference-At-rules--media-display-mode--afb195e286.md)
  - [dynamic-range](Web-CSS-Reference-At-rules--media-dynamic-range--8f0d35e0d8.md)
  - [forced-colors](Web-CSS-Reference-At-rules--media-forced-colors--0e19fdfa30.md)
  - [grid](https://developer.mozilla.org/en-US/docs/Web/CSS/@media/grid)
  - [height](https://developer.mozilla.org/en-US/docs/Web/CSS/@media/height)
  - [horizontal-viewport-segments](Web-CSS-Reference-At-rules--media-horizontal-viewport-segments--75d36d9dbf.md)
  - [hover](https://developer.mozilla.org/en-US/docs/Web/CSS/@media/hover)
  - [inverted-colors](Web-CSS-Reference-At-rules--media-inverted-colors--6dd40ac834.md)
  - [monochrome](https://developer.mozilla.org/en-US/docs/Web/CSS/@media/monochrome)
  - [orientation](Web-CSS-Reference-At-rules--media-orientation--ef8f98c5d3.md)
  - [overflow-block](Web-CSS-Reference-At-rules--media-overflow-block--9ce29573f7.md)
  - [overflow-inline](https://developer.mozilla.org/en-US/docs/Web/CSS/@media/overflow-inline)
  - [pointer](Web-CSS-Reference-At-rules--media-pointer--99f0be2da5.md)
  - [prefers-color-scheme](Web-CSS-Reference-At-rules--media-prefers-color-scheme--340f672b7d.md)
  - [prefers-contrast](Web-CSS-Reference-At-rules--media-prefers-contrast--990d02a04a.md)
  - [prefers-reduced-data](Web-CSS-Reference-At-rules--media-prefers-reduced-data--7c45c2b70e.md)
  - [prefers-reduced-motion](Web-CSS-Reference-At-rules--media-prefers-reduced-motion--ced208205c.md)
  - [prefers-reduced-transparency](Web-CSS-Reference-At-rules--media-prefers-reduced-transparency--99fda0a3b4.md)
  - [resolution](https://developer.mozilla.org/en-US/docs/Web/CSS/@media/resolution)
  - [scan](Web-CSS-Reference-At-rules--media-scan--8dc4531d13.md)
  - [scripting](https://developer.mozilla.org/en-US/docs/Web/CSS/@media/scripting)
  - [update](Web-CSS-Reference-At-rules--media-update--05457716f2.md)
  - [vertical-viewport-segments](Web-CSS-Reference-At-rules--media-vertical-viewport-segments--b91bdc521f.md)
  - [video-dynamic-range](Web-CSS-Reference-At-rules--media-video-dynamic-range--e5b8f5f5e1.md)
  - [width](https://developer.mozilla.org/en-US/docs/Web/CSS/@media/width)

The CSS media queries level 5 module also introduces the `environment-blending`, `nav-controls`, and `video-color-gamut` `@media` descriptors. Currently, no browsers support these features.

> [!NOTE]
> CSS media queries level 4 deprecated three `@media` descriptors: [device-aspect-ratio](https://developer.mozilla.org/en-US/docs/Web/CSS/@media/device-aspect-ratio), [device-height](https://developer.mozilla.org/en-US/docs/Web/CSS/@media/device-height), and [device-width](https://developer.mozilla.org/en-US/docs/Web/CSS/@media/device-width).

### Data types and operators

- [`<media-types>`](Web-CSS-Reference-At-rules--media--680d5f3b8d.md)
- [`<media-features>`](Web-CSS-Reference-At-rules--media--680d5f3b8d.md)
- [resolution](Web-CSS-Reference-Values-resolution--7a1bd99706.md)
- [Logical operators](Web-CSS-Reference-At-rules--media--680d5f3b8d.md)

### Glossary terms

- [media](https://developer.mozilla.org/en-US/docs/Glossary/Media/CSS)
- [media query](../glossary/Glossary-Media_query--ef6cdc5f79.md)

## Guides

- [Using media queries](Web-CSS-Guides-Media_queries-Using--e3b7e64ac8.md)
  - : Introduces media queries, their syntax, and the operators and media features used to construct media query expressions.

- [Learn: Media query fundamentals](../learn_web_development/Learn_web_development-Core-CSS_layout-Media_queries--e5ae2dec11.md)
  - : Introduction to media queries and approaches for using them to create responsive designs.

- [Testing media queries](Web-CSS-Guides-Media_queries-Testing--1ee51b51fd.md)
  - : Describes how to use media queries in your JavaScript code to determine the state of a device, and to set up listeners that notify your code when the results of media queries change (such as when the user rotates the screen or resizes the browser).

- [Using media queries for accessibility](Web-CSS-Guides-Media_queries-Using_for_accessibility--a77ebd9156.md)
  - : Learn how media queries can help users understand your website better.

- [Printing](Web-CSS-Guides-Media_queries-Printing--ac6a582800.md)
  - : Tips and techniques for helping improve web content printer output.

- [Responsive images](../web-html/Web-HTML-Guides-Responsive_images--7a568dc8f4.md)
  - : Learn how to use media queries with `sizes` to implement responsive image solutions on websites.

## Related concepts

- [CSS containment](Web-CSS-Guides-Containment--7e7f415270.md) module
  - [@container](Web-CSS-Reference-At-rules--container--a7e66e5148.md) at-rule
  - [Using container queries](Web-CSS-Guides-Containment-Container_queries--5b4eada970.md)
  - [Using size and style container queries](Web-CSS-Guides-Containment-Container_size_and_style_queries--6c0ebf8f25.md)
- [CSS conditional rules](Web-CSS-Guides-Conditional_rules--99d1fddca4.md) module
  - [@supports](Web-CSS-Reference-At-rules--supports--839e2c398e.md) at-rule
  - [Using feature queries](Web-CSS-Guides-Conditional_rules-Using_feature_queries--71600474ed.md)
- [CSS environment variables](Web-CSS-Guides-Environment_variables--552a595ac8.md)
  - [env()](Web-CSS-Reference-Values-env--659414c4d2.md) function
- [CSS paged media](Web-CSS-Guides-Paged_media--7933629505.md) module
  - [@page](Web-CSS-Reference-At-rules--page--b685b777e3.md) at-rule
- [CSS object model](../web-api/Web-API-CSS_Object_Model--bfdc281145.md) module
  - [MediaQueryList](../web-api/Web-API-MediaQueryList--fc68bb5536.md) interface
    - [matches](https://developer.mozilla.org/en-US/docs/Web/API/MediaQueryList/matches) property
    - [media](https://developer.mozilla.org/en-US/docs/Web/API/MediaQueryList/media) property
    - [change](https://developer.mozilla.org/en-US/docs/Web/API/MediaQueryList/change_event) event
  - [MediaList](../web-api/Web-API-MediaList--7e15f21003.md) interface
    - [mediaText](https://developer.mozilla.org/en-US/docs/Web/API/MediaList/mediaText) property
  - [MediaQueryListEvent](https://developer.mozilla.org/en-US/docs/Web/API/MediaQueryListEvent) object
- [Device Posture API](../web-api/Web-API-Device_Posture_API--aad80d5b5a.md)
  - [device-posture](Web-CSS-Reference-At-rules--media-device-posture--1f66c924ed.md) descriptor
- HTML
  - `sizes` attribute for [`<img>`](../web-html/Web-HTML-Reference-Elements-img--54b84efd38.md), [`<link>`](../web-html/Web-HTML-Reference-Elements-link--3d96bb0983.md), and [`<source>`](../web-html/Web-HTML-Reference-Elements-source--7bd7eb7f37.md) for [picture](../web-html/Web-HTML-Reference-Elements-picture--c421fc8c64.md)
  - `media` attribute for [`<link>`](../web-html/Web-HTML-Reference-Elements-link--3d96bb0983.md), [`<source>`](../web-html/Web-HTML-Reference-Elements-source--7bd7eb7f37.md), and [`<style>`](../web-html/Web-HTML-Reference-Elements-style--95c6887f65.md) [HTML](../web-html/Web-HTML--861c0fcac6.md)
  - [`<meta name="viewport">`](../web-html/Web-HTML-Reference-Elements-meta-name-viewport--2d351790ea.md)
- SVG [`media`](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/media) attribute

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Media_queries)

## See also

- [Container queries](Web-CSS-Guides-Containment-Container_queries--5b4eada970.md)
- [Using the `srcset` and `sizes` attributes](../web-html/Web-HTML-Reference-Elements-img--54b84efd38.md)
- [CSS paged media](Web-CSS-Guides-Paged_media--7933629505.md)
- Use [@supports](Web-CSS-Reference-At-rules--supports--839e2c398e.md) to apply styles that depend on browser support for various CSS technologies.
