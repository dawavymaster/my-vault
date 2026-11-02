---
title: MDN — Interpolation
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Glossary/Interpolation
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 00b480a32c50ea7dcb2d6bad6bb9d0e370e7d0d1884431c6352cb1a5722b1ff9
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 183
---

# MDN — Interpolation

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [`color-interpolation` CSS property](../web-css/Web-CSS-Reference-Properties-color-interpolation--fdbf06d2b7.md) · [`<color-interpolation-method>` CSS type](../web-css/Web-CSS-Reference-Values-color-interpolation-method--09d4da12bb.md) · [`<color>` CSS type](../web-css/Web-CSS-Reference-Values-color_value--d48afe8bad.md) · [`color-mix()` CSS function](../web-css/Web-CSS-Reference-Values-color_value-color-mix--6943b50432.md) · [`<easing-function>` CSS type](../web-css/Web-CSS-Reference-Values-easing-function--5be8c3d93f.md) · [`<hue-interpolation-method>` CSS type](../web-css/Web-CSS-Reference-Values-hue-interpolation-method--d83b1781e1.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Glossary/Interpolation) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/glossary/interpolation/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/glossary/interpolation/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `glossary-definition`

## Reference text

Interpolation is a method for estimating new data points based on a set of known data points.

Interpolation calculates intermediate values in animations that change HTML properties such as height, width, etc.
Color interpolation defines intermediate values of colors in color mixing, gradients, compositing, filters, transitions, animations, and color functions.

Interpolations aren't necessarily linear. Most interpolated values are real, floating-point numbers; however, when there is no mid-point between two values, such as values that accept only integers, the [interpolation is discrete](../web-css/Web-CSS-Reference-Values-integer--909c18c811.md). The progression of interpolation also depends on [easing functions](../web-css/Web-CSS-Reference-Values-easing-function--5be8c3d93f.md) in animations and color stops, and [color](../web-css/Web-CSS-Reference-Values-color-interpolation-method--09d4da12bb.md) and [hue](../web-css/Web-CSS-Reference-Values-hue-interpolation-method--d83b1781e1.md) interpolation methods in gradients.

In JavaScript, the term "[interpolation](../web-javascript/Web-JavaScript-Reference-Template_literals--6996f824dc.md)" is used as a description of the substitution of strings in the template literals.

## See also

- [color-interpolation](../web-svg/Web-SVG-Reference-Attribute-color-interpolation--b1030d961d.md) SVG attribute
- [color-interpolation](../web-css/Web-CSS-Reference-Properties-color-interpolation--fdbf06d2b7.md) CSS property
- [color-interpolation-method](../web-css/Web-CSS-Reference-Values-color-interpolation-method--09d4da12bb.md) CSS data type
- [hue-interpolation-method](../web-css/Web-CSS-Reference-Values-hue-interpolation-method--d83b1781e1.md) CSS data type
- [color-mix()](../web-css/Web-CSS-Reference-Values-color_value-color-mix--6943b50432.md) CSS function
- [Interpolating colors in CSS](../web-css/Web-CSS-Reference-Values-color_value--d48afe8bad.md)
- [Interpolation](https://en.wikipedia.org/wiki/Interpolation) on Wikipedia
- [String interpolation](https://en.wikipedia.org/wiki/String_interpolation) on Wikipedia
