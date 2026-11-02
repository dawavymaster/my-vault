---
title: MDN — `<axis>` CSS type
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/axis
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: ef5633cf14add1468086eb624088895b8e2cc67186fd2a7597d77b7635451b80
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 194
---

# MDN — `<axis>` CSS type

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Enumerated](../glossary/Glossary-Enumerated--ef6dcec200.md) · [CSS scroll-driven animations](Web-CSS-Guides-Scroll-driven_animations--64b7aa6ef6.md) · [Scroll-driven animation timelines](Web-CSS-Guides-Scroll-driven_animations-Timelines--109d7050bd.md) · [`animation-timeline` CSS property](Web-CSS-Reference-Properties-animation-timeline--ea949c4e6a.md) · [`scroll()` CSS function](Web-CSS-Reference-Properties-animation-timeline-scroll--98f34a3a3f.md) · [`view()` CSS function](Web-CSS-Reference-Properties-animation-timeline-view--2c1c8584fc.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/axis) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/values/axis/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/values/axis/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-type`
- browser-compat: `css.types.axis`
- spec-urls: `https://drafts.csswg.org/scroll-animations/#typedef-axis`

## Reference text

The **`<axis>`** [enumerated](../glossary/Glossary-Enumerated--ef6dcec200.md) data type specifies the scrolling direction of the [scroll container](https://developer.mozilla.org/en-US/docs/Glossary/scroll%20container) controlling a [scroll timeline](Web-CSS-Guides-Scroll-driven_animations-Timelines--109d7050bd.md).

The `<axis>` keyword values are used in the following [CSS functions](Web-CSS-Reference-Values-Functions--3a99218b28.md) and properties:

- [scroll-timeline-axis](Web-CSS-Reference-Properties-scroll-timeline-axis--00f7f7c392.md)
- [scroll-timeline](Web-CSS-Reference-Properties-scroll-timeline--0919e717cb.md) shorthand
- [scroll()](Web-CSS-Reference-Properties-animation-timeline-scroll--98f34a3a3f.md)
- [view-timeline-axis](Web-CSS-Reference-Properties-view-timeline-axis--b41e8b938b.md)
- [view-timeline](Web-CSS-Reference-Properties-view-timeline--5a332c60f7.md) shorthand
- [view()](Web-CSS-Reference-Properties-animation-timeline-view--2c1c8584fc.md)

## Syntax

Valid `<axis>` values:

- `block`
  - : The block axis of the scroller element, which is the axis in the direction perpendicular to the flow of text within a line. For horizontal writing modes, such as standard English, this is the same as `y`, while for vertical writing modes, it is the same as `x`.
- `inline`
  - : The inline axis of the scroller element, which is the axis in the direction parallel to the flow of text in a line. For horizontal writing modes, this is the same as `x`, while for vertical writing modes, this is the same as `y`.
- `x`
  - : The horizontal axis of the scroller element.
- `y`
  - : The vertical axis of the scroller element.

## Formal syntax

[MDN CSSSyntaxRaw](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/axis)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/axis)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/axis)

## See also

- [animation-timeline](Web-CSS-Reference-Properties-animation-timeline--ea949c4e6a.md)
- [Scroll-driven animation timelines](Web-CSS-Guides-Scroll-driven_animations-Timelines--109d7050bd.md) guide
- [CSS scroll-driven animations](Web-CSS-Guides-Scroll-driven_animations--64b7aa6ef6.md) module
