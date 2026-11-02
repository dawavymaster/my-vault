---
title: MDN — CSS containment
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Containment
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 84a197c2ca12ef967d3791fb73f642bf04c9a24f990cb3c904d852ef588b4c8a
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 439
---

# MDN — CSS containment

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSSContainerRule](../web-api/Web-API-CSSContainerRule--bde2b8342a.md) · [CSSContainerRule: containerName property](../web-api/Web-API-CSSContainerRule-containerName--4e941c0714.md) · [CSSContainerRule: containerQuery property](../web-api/Web-API-CSSContainerRule-containerQuery--91aade57e3.md) · [ContentVisibilityAutoStateChangeEvent](../web-api/Web-API-ContentVisibilityAutoStateChangeEvent--cc344dcdd9.md) · [Element: contentvisibilityautostatechange event](../web-api/Web-API-Element-contentvisibilityautostatechange_event--f092dccbe4.md) · [CSS box sizing](Web-CSS-Guides-Box_sizing--0696515fd8.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Containment) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/guides/containment/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/guides/containment/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-module`
- spec-urls: `['https://drafts.csswg.org/css-contain-2/', 'https://drafts.csswg.org/css-contain-3/']`

## Reference text

The **CSS containment** module defines containment and container queries.

Containment enables the isolation of page subtrees from the rest of the DOM. The browser can then improve performance by optimizing the rendering of these independent parts.

Container queries are similar to dimension [media queries](Web-CSS-Guides-Media_queries--5f79203313.md), except that the queries are based on the dimensions of a specific container element defined as a [containment context](Web-CSS-Guides-Containment-Container_queries--5b4eada970.md), rather than on the dimensions of the viewport. Container queries enable querying a container's size, properties, property values, or even just its assigned [container-name](Web-CSS-Reference-Properties-container-name--54c0932826.md) to conditionally apply CSS styles. When applying these conditional styles, you can use container query length units, which specify lengths relative to the dimensions of the query container. Additional properties are defined to enable establishing a specific element as a query container and giving it a specific name.

## Reference

### Properties

- [contain](Web-CSS-Reference-Properties-contain--d523e131ee.md)
- [content-visibility](Web-CSS-Reference-Properties-content-visibility--14e369d9af.md)

### Events

- [contentvisibilityautostatechange](../web-api/Web-API-Element-contentvisibilityautostatechange_event--f092dccbe4.md)

### Interfaces

- [ContentVisibilityAutoStateChangeEvent](../web-api/Web-API-ContentVisibilityAutoStateChangeEvent--cc344dcdd9.md)
  - [skipped](https://developer.mozilla.org/en-US/docs/Web/API/ContentVisibilityAutoStateChangeEvent/skipped) property
- [CSSContainerRule](../web-api/Web-API-CSSContainerRule--bde2b8342a.md)
  - [CSSContainerRule.containerName](../web-api/Web-API-CSSContainerRule-containerName--4e941c0714.md)
  - [CSSContainerRule.containerQuery](../web-api/Web-API-CSSContainerRule-containerQuery--91aade57e3.md)

## Guides

- [CSS container queries](Web-CSS-Guides-Containment-Container_queries--5b4eada970.md)
  - : A guide to using container queries with `@container`, including naming containment contexts.

- [Using CSS containment](Web-CSS-Guides-Containment-Using--8bc61fe8bf.md)
  - : Describes the basic aims of CSS containment and how to leverage `contain` and `content-visibility` for a better user experience.

- [Using container size and style queries](Web-CSS-Guides-Containment-Container_size_and_style_queries--6c0ebf8f25.md)
  - : A guide to writing container size and style queries with `@container`, including style queries for custom properties, query syntax and names, and nesting container queries.

## Related concepts

- [Layout and the containing block](Web-CSS-Guides-Display-Containing_block--db779886b9.md)
- [Block formatting context](Web-CSS-Guides-Display-Block_formatting_context--9311693afb.md)

- [CSS conditional rules](Web-CSS-Guides-Conditional_rules--99d1fddca4.md) module
  - [@container](Web-CSS-Reference-At-rules--container--a7e66e5148.md) at-rule
  - [container](Web-CSS-Reference-Properties-container--bc8d4ea37b.md) property
  - [container-name](Web-CSS-Reference-Properties-container-name--54c0932826.md) property
  - [container-type](Web-CSS-Reference-Properties-container-type--5900aa71a5.md) property

- [CSS media queries](Web-CSS-Guides-Media_queries--5f79203313.md) module
  - [@media](Web-CSS-Reference-At-rules--media--680d5f3b8d.md) at-rule
  - [CSS logical operators](Web-CSS-Reference-At-rules--media--680d5f3b8d.md) (`not`, `or`, and `and`)

- [CSS transitions](Web-CSS-Guides-Transitions--20447be368.md) module
  - [@starting-style](Web-CSS-Reference-At-rules--starting-style--09664ab03a.md) at-rule
  - [transition-behavior](Web-CSS-Reference-Properties-transition-behavior--9d63e930b9.md) property

- [CSS box sizing](Web-CSS-Guides-Box_sizing--0696515fd8.md) module
  - [aspect-ratio](https://developer.mozilla.org/en-US/docs/Web/CSS/aspect-ratio) property
  - [contain-intrinsic-size](Web-CSS-Reference-Properties-contain-intrinsic-size--9d91c5e652.md) shorthand property
  - [contain-intrinsic-inline-size](Web-CSS-Reference-Properties-contain-intrinsic-inline-size--85f23841c9.md) property
  - [contain-intrinsic-block-size](Web-CSS-Reference-Properties-contain-intrinsic-block-size--2f8e1d99cc.md) property
  - [contain-intrinsic-width](Web-CSS-Reference-Properties-contain-intrinsic-width--519cad7734.md) property
  - [contain-intrinsic-height](Web-CSS-Reference-Properties-contain-intrinsic-height--b254e13f49.md) property

- [CSS counter styles](Web-CSS-Guides-Counter_styles--14e515aa8a.md) module
  - [Using CSS counters](Web-CSS-Guides-Counter_styles-Using_counters--f761d1b90a.md) guide

- [CSS nesting](Web-CSS-Guides-Nesting--06bde183d7.md) module
  - [CSS nesting at-rules](Web-CSS-Guides-Nesting-At-rules--e9993ae506.md) guide

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Containment)

## See also

- [Using feature queries](Web-CSS-Guides-Conditional_rules-Using_feature_queries--71600474ed.md)
- [Using CSS media queries](Web-CSS-Guides-Media_queries-Using--e3b7e64ac8.md)
- [Understanding aspect ratios](Web-CSS-Guides-Box_sizing-Aspect_ratios--ca21c10485.md)
- [@supports](Web-CSS-Reference-At-rules--supports--839e2c398e.md) at-rule
