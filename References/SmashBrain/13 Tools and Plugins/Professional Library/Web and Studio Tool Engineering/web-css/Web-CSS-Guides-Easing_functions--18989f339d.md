---
title: MDN — CSS easing functions
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Easing_functions
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 0c185281ab073936cf9b095050f1248e0aab5e0af65c9111a7d3d2fa8fc24994
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 268
---

# MDN — CSS easing functions

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Interpolation](../glossary/Glossary-Interpolation--ea50b2bff0.md) · [CSS animations](Web-CSS-Guides-Animations--e40e6db0ad.md) · [CSS transitions](Web-CSS-Guides-Transitions--20447be368.md) · [`animation` CSS property](Web-CSS-Reference-Properties-animation--7e44d06d6b.md) · [`animation-timing-function` CSS property](Web-CSS-Reference-Properties-animation-timing-function--1309c043c4.md) · [`transition` CSS property](Web-CSS-Reference-Properties-transition--5d723926a0.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Easing_functions) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/guides/easing_functions/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/guides/easing_functions/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-module`
- spec-urls: `https://drafts.csswg.org/css-easing-2`

## Reference text

The **CSS easing functions** module defines easing functions, which provide a means to control the transformation of values. The functions defined include linear, cubic bezier, and step easing functions. These easing functions can be applied to animations and transitions.

Gradually increasing the speed at which an element moves can give the element a sense of weight as it appears to gather momentum. Easing functions enable you to control the rate of change. Cubic bezier easing functions can be used to produce intuitive user interface elements or convincing cartoon props that behave like their physical counterparts.

Alternatively, you may want an animation to move forward in distinct steps, to create robot-like movement, or the effect of a segmented wheel that rotates such that the segments always appear in the same position. For this, step easing functions can be used.

## Reference

### Functions

- [cubic-bezier()](Web-CSS-Reference-Values-easing-function-cubic-bezier--51010b99ae.md)
- [linear()](Web-CSS-Reference-Values-easing-function-linear--c1cd9a6cda.md)
- [steps()](Web-CSS-Reference-Values-easing-function-steps--9f30dfb3d6.md)

### data types

- [easing-function](Web-CSS-Reference-Values-easing-function--5be8c3d93f.md)
- [`<linear-easing-function>`](Web-CSS-Reference-Values-easing-function--5be8c3d93f.md)
- [`<cubic-bezier-easing-function>`](Web-CSS-Reference-Values-easing-function--5be8c3d93f.md)
- [`<step-easing-function>`](Web-CSS-Reference-Values-easing-function--5be8c3d93f.md)

### Terms and glossary definitions

- [Bézier curve](https://developer.mozilla.org/en-US/docs/Glossary/Bezier%20curve)
- [Interpolation](../glossary/Glossary-Interpolation--ea50b2bff0.md)

## Guides

- [CSS value functions: easing functions](Web-CSS-Reference-Values-Functions--3a99218b28.md)
  - : The CSS statements that invoke special data processing or calculations to return a CSS value for a CSS property.

## Related concepts

- [CSS animations](Web-CSS-Guides-Animations--e40e6db0ad.md) module
  - [animation-timing-function](Web-CSS-Reference-Properties-animation-timing-function--1309c043c4.md)
  - [animation](Web-CSS-Reference-Properties-animation--7e44d06d6b.md) shorthand

- [CSS transitions](Web-CSS-Guides-Transitions--20447be368.md) module
  - [transition-timing-function](Web-CSS-Reference-Properties-transition-timing-function--6440f927ab.md)
  - [transition](Web-CSS-Reference-Properties-transition--5d723926a0.md) shorthand

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Easing_functions)

## See also

- [CSS value functions](Web-CSS-Reference-Values-Functions--3a99218b28.md)
- [will-change](Web-CSS-Reference-Properties-will-change--12f5db4229.md) CSS property
