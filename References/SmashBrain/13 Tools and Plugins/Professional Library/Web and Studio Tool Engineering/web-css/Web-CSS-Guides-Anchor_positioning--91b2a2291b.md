---
title: MDN — CSS anchor positioning
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Anchor_positioning
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: c6719c850a2a127ffcbfaa5d3372f47ead3831b81f00f71a9cd97caa683aea6f
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 461
---

# MDN — CSS anchor positioning

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Inset properties](../glossary/Glossary-Inset_properties--f13a06a25a.md) · [Positioning](../learn_web_development/Learn_web_development-Core-CSS_layout-Positioning--51167f76bb.md) · [Sizing items in CSS](../learn_web_development/Learn_web_development-Core-Styling_basics-Sizing--f19d1d79b9.md) · [CSSPositionTryDescriptors](../web-api/Web-API-CSSPositionTryDescriptors--e950dd3ddf.md) · [Using anchored container queries](Web-CSS-Guides-Anchor_positioning-Anchored_container_queries--5b0742fa9d.md) · [Fallback options and conditional hiding for overflow](Web-CSS-Guides-Anchor_positioning-Try_options_hiding--b1c1b27caa.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Anchor_positioning) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/guides/anchor_positioning/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/guides/anchor_positioning/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-module`
- spec-urls: `['https://drafts.csswg.org/css-anchor-position-1/', 'https://drafts.csswg.org/css-anchor-position-2/']`

## Reference text

The **CSS anchor positioning** module defines features that allow you to tether elements together. Certain elements are defined as **anchor elements**; **anchor-positioned elements** can then have their size and position set based on the size and location of the anchor elements to which they are bound.

In addition, the specification provides CSS-only mechanisms to:

- Specify a set of alternative positions for an anchored element; when the default rendering position causes it to overflow its containing block and/or be rendered offscreen, the browser will try rendering the anchored element in the alternative positions instead.
- Declare conditions under which anchor-positioned elements should be hidden, in situations where it is not appropriate to tether them to anchor elements.

## Reference

### Properties

- [anchor-scope](Web-CSS-Reference-Properties-anchor-scope--94aec51262.md)
- [anchor-name](Web-CSS-Reference-Properties-anchor-name--195dfaa3b3.md)
- [position-anchor](Web-CSS-Reference-Properties-position-anchor--89b7aaeb70.md)
- [position-area](Web-CSS-Reference-Properties-position-area--7fb5a4269b.md)
- [position-try-fallbacks](Web-CSS-Reference-Properties-position-try-fallbacks--82a7eb6445.md)
- [position-try-order](Web-CSS-Reference-Properties-position-try-order--e2800e30f2.md)
- [position-try](Web-CSS-Reference-Properties-position-try--c4693cbf03.md) shorthand
- [position-visibility](Web-CSS-Reference-Properties-position-visibility--537d6dd3f8.md)

### At-rules and descriptors

- [@position-try](Web-CSS-Reference-At-rules--position-try--4aac1a3468.md)

### Functions

- [`anchor()`](Web-CSS-Reference-Values-anchor--2ea48a8528.md)
- [`anchor-size()`](Web-CSS-Reference-Values-anchor-size--f8d37e872b.md)

### Data types and values

- [`anchor-center`](Web-CSS-Guides-Anchor_positioning-Using--5e0a46bf4a.md)
- [`<anchor-side>`](Web-CSS-Reference-Values-anchor--2ea48a8528.md)
- [`<anchor-size>`](Web-CSS-Reference-Values-anchor-size--f8d37e872b.md)
- [`<position-area>`](Web-CSS-Reference-Values-position-area_value--82c26edf35.md)
- [`<try-size>`](Web-CSS-Reference-Properties-position-try-order--e2800e30f2.md)
- [`<try-tactic>`](Web-CSS-Reference-Properties-position-try-fallbacks--82a7eb6445.md)

### HTML attributes

- [`anchor`](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Global_attributes/anchor) [Upstream template: non-standard_inline]

### Interfaces

- [CSSPositionTryDescriptors](../web-api/Web-API-CSSPositionTryDescriptors--e950dd3ddf.md)
- [CSSPositionTryRule](https://developer.mozilla.org/en-US/docs/Web/API/CSSPositionTryRule)
- [HTMLElement.anchorElement](https://developer.mozilla.org/en-US/docs/Web/API/HTMLElement/anchorElement) [Upstream template: non-standard_inline]

## Guides

- [Using CSS anchor positioning](Web-CSS-Guides-Anchor_positioning-Using--5e0a46bf4a.md)
  - : An introductory guide to fundamental anchor positioning concepts, including associating, positioning, and sizing elements relative to their anchor.

- [Fallback options and conditional hiding for overflow](Web-CSS-Guides-Anchor_positioning-Try_options_hiding--b1c1b27caa.md)
  - : A guide to the mechanisms CSS anchor positioning provides to prevent anchor-positioned elements from overflowing their containing elements or the viewport, including position try fallback options and conditionally hiding elements.

- [Using anchored container queries](Web-CSS-Guides-Anchor_positioning-Anchored_container_queries--5b0742fa9d.md)
  - : Explains how to use anchored container queries to conditionally apply styles to anchor-positioned elements depending on what position try fallback options are active on them.

## Related concepts

- [CSS logical properties and values](Web-CSS-Guides-Logical_properties_and_values--77b9f3c020.md) module:
  - [inset-block-start](https://developer.mozilla.org/en-US/docs/Web/CSS/inset-block-start)
  - [inset-block-end](https://developer.mozilla.org/en-US/docs/Web/CSS/inset-block-end)
  - [inset-inline-start](https://developer.mozilla.org/en-US/docs/Web/CSS/inset-inline-start)
  - [inset-inline-end](https://developer.mozilla.org/en-US/docs/Web/CSS/inset-inline-end)
  - [inset-block](https://developer.mozilla.org/en-US/docs/Web/CSS/inset-block)
  - [inset-inline](https://developer.mozilla.org/en-US/docs/Web/CSS/inset-inline)
  - [inset](Web-CSS-Reference-Values-basic-shape-inset--9318927819.md) shorthand
  - [inline-size](https://developer.mozilla.org/en-US/docs/Web/CSS/inline-size)
  - [min-block-size](https://developer.mozilla.org/en-US/docs/Web/CSS/min-block-size)
  - [min-inline-size](https://developer.mozilla.org/en-US/docs/Web/CSS/min-inline-size)
  - [block-size](https://developer.mozilla.org/en-US/docs/Web/CSS/block-size)
  - [max-block-size](Web-CSS-Reference-Properties-max-block-size--9789fa415f.md)
  - [max-inline-size](https://developer.mozilla.org/en-US/docs/Web/CSS/max-inline-size)
  - [margin-block](Web-CSS-Reference-Properties-margin-block--bd6c984f4c.md)
  - [margin-block-end](https://developer.mozilla.org/en-US/docs/Web/CSS/margin-block-end)
  - [margin-block-start](https://developer.mozilla.org/en-US/docs/Web/CSS/margin-block-start)
  - [margin-inline](Web-CSS-Reference-Properties-margin-inline--6d3cac4b34.md)
  - [margin-inline-end](https://developer.mozilla.org/en-US/docs/Web/CSS/margin-inline-end)
  - [margin-inline-start](https://developer.mozilla.org/en-US/docs/Web/CSS/margin-inline-start)
  - [Inset properties](../glossary/Glossary-Inset_properties--f13a06a25a.md) glossary term
- [CSS positioned layout](Web-CSS-Guides-Positioned_layout--463ace1036.md) module:
  - [top](Web-CSS-Reference-Properties-top--7c0d87a01f.md)
  - [left](Web-CSS-Reference-Properties-left--07d3f9e195.md)
  - [bottom](Web-CSS-Reference-Properties-bottom--d7c0dcdd85.md)
  - [right](Web-CSS-Reference-Properties-right--3a0610df33.md)
- [CSS box model](Web-CSS-Guides-Box_model--e33c7bade5.md) module:
  - [width](Web-CSS-Reference-Properties-width--b5ceaed3be.md)
  - [height](Web-CSS-Reference-Properties-height--40f535d07f.md)
  - [min-width](Web-CSS-Reference-Properties-min-width--d983542a20.md)
  - [min-height](Web-CSS-Reference-Properties-min-height--6cda6dc6cf.md)
  - [max-width](Web-CSS-Reference-Properties-max-width--b49537626f.md)
  - [max-height](Web-CSS-Reference-Properties-max-height--465bc59496.md)
  - [margin](Web-CSS-Reference-Properties-margin--6cbf8101cb.md)
  - [margin-bottom](Web-CSS-Reference-Properties-margin-bottom--ea3476c239.md)
  - [margin-left](Web-CSS-Reference-Properties-margin-left--7f340a3fd2.md)
  - [margin-right](Web-CSS-Reference-Properties-margin-right--2a01f93b03.md)
  - [margin-top](Web-CSS-Reference-Properties-margin-top--3d98887bd5.md)
- [CSS box alignment](Web-CSS-Guides-Box_alignment--002ccb327f.md) module:
  - [align-items](Web-CSS-Reference-Properties-align-items--a05351cdc5.md)
  - [align-self](Web-CSS-Reference-Properties-align-self--da11feb303.md)
  - [justify-items](Web-CSS-Reference-Properties-justify-items--8fca263948.md)
  - [justify-self](Web-CSS-Reference-Properties-justify-self--7e5fa3a1f8.md)
  - [place-items](Web-CSS-Reference-Properties-place-items--619692e255.md)
  - [place-self](Web-CSS-Reference-Properties-place-self--9d3a18c4c8.md)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Anchor_positioning)

## See also

- [CSS scroll anchoring](Web-CSS-Guides-Scroll_anchoring--dd77b62b61.md) module
- [Learn: CSS positioning](../learn_web_development/Learn_web_development-Core-CSS_layout-Positioning--51167f76bb.md)
- [CSS logical properties and values](Web-CSS-Guides-Logical_properties_and_values--77b9f3c020.md) module
- [Learn: Sizing items in CSS](../learn_web_development/Learn_web_development-Core-Styling_basics-Sizing--f19d1d79b9.md)
