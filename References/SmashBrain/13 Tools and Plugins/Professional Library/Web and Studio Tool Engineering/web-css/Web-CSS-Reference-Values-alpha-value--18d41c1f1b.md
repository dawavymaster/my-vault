---
title: MDN — `<alpha-value>` CSS type
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/alpha-value
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: a49605081a509c0bad9eb9041a3d0a6c364db6275d2b9fd8747495d279f58381
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 278
---

# MDN — `<alpha-value>` CSS type

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Alpha (alpha channel)](../glossary/Glossary-Alpha--44c42a1f35.md) · [Interpolation](../glossary/Glossary-Interpolation--ea50b2bff0.md) · [Fundamental text and font styling](../learn_web_development/Learn_web_development-Core-Text_styling-Fundamentals--008db71af3.md) · [CSS: Cascading Style Sheets](Web-CSS--2f6ea8623d.md) · [CSS colors](Web-CSS-Guides-Colors--d0bd84cf09.md) · [CSS data types](Web-CSS-Reference-Values-Data_types--2bc94b08f9.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/alpha-value) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/values/alpha-value/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/values/alpha-value/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-type`
- spec-urls: `https://drafts.csswg.org/css-color/#typedef-color-alpha-value`

## Reference text

The **`<alpha-value>`** [CSS](Web-CSS--2f6ea8623d.md) [data type](Web-CSS-Reference-Values-Data_types--2bc94b08f9.md) represents a value that can be either a [&lt;number&gt;](Web-CSS-Reference-Values-number--b3ba697ee0.md) or a [&lt;percentage&gt;](Web-CSS-Reference-Values-percentage--0da59b43b6.md), specifying the **[alpha channel](../glossary/Glossary-Alpha--44c42a1f35.md)** or **transparency** of a color.

## Syntax

The value of an `<alpha-value>` is given as either a [number](Web-CSS-Reference-Values-number--b3ba697ee0.md) or a [percentage](Web-CSS-Reference-Values-percentage--0da59b43b6.md).

If given as a number, the useful range is 0 (fully transparent) to 1.0 (fully opaque), with decimal values in between; that is, 0.5 indicates that half of the foreground color is used and half of the background color is used. Values outside the range of 0 to 1 are permitted, but are [clamped](https://en.wikipedia.org/wiki/Clamping_(graphics)) to lie within the range 0 to 1.

If the alpha value is given as a percentage, 0% corresponds to fully transparent while 100% indicates fully opaque.

## Formal syntax

[MDN csssyntax](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/alpha-value)

## Interpolation

When animated, values of the `<alpha-value>` CSS data type are [interpolated](../glossary/Glossary-Interpolation--ea50b2bff0.md) as real, floating-point numbers. The speed of the interpolation is determined by the [easing function](Web-CSS-Reference-Values-easing-function--5be8c3d93f.md) associated with the animation.

## Examples

### Setting text color opacity

The [`rgb()`](Web-CSS-Reference-Values-color_value-rgb--decfe8417b.md) function accepts a fourth optional value to specify an alpha value.
The following example shows how to apply a color with 60% opacity using the alpha value:

```css
/* <rgb()> */
color: rgb(34 12 64 / 60%);
```

### Setting shape image threshold

Here an alpha value is used to determine which parts of an image are considered part of a shape:

```css
/* shape-image-threshold */
shape-image-threshold: 70%;
shape-image-threshold: 0.7;
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/alpha-value)

## See also

- [Learn: Fundamental text and font styling](../learn_web_development/Learn_web_development-Core-Text_styling-Fundamentals--008db71af3.md)
- [CSS data types](Web-CSS-Reference-Values-Data_types--2bc94b08f9.md)
- [CSS Color](Web-CSS-Guides-Colors--d0bd84cf09.md)
- [&lt;color&gt;](https://developer.mozilla.org/en-US/docs/Web/CSS/color)
