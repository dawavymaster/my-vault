---
title: MDN — RGB
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Glossary/RGB
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 5db8bbcaf0a51f38d398cbc0a7110c4bc9bb48f81a3a312ed0e2496629b09638
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 382
---

# MDN — RGB

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSS](Glossary-CSS--1deefa136a.md) · [Color space](Glossary-Color_space--ad2bcc55fd.md) · [Gamut](Glossary-Gamut--ad37250551.md) · [`color()` CSS function](../web-css/Web-CSS-Reference-Values-color_value-color--0937e8fd34.md) · [`hsl()` CSS function](../web-css/Web-CSS-Reference-Values-color_value-hsl--83fe495589.md) · [`hwb()` CSS function](../web-css/Web-CSS-Reference-Values-color_value-hwb--244577e662.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Glossary/RGB) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/glossary/rgb/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/glossary/rgb/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `glossary-definition`

## Reference text

_Red-Green-Blue_ (**RGB**) is a color model that represents colors as mixtures of three underlying components (or channels), namely: _red_, _green_, and _blue_. This model describes a color with a sequence of three numbers (typically between 0.0 and 1.0, or between 0 and 255). Each number represents the primary colors' different intensities (or contributions) in determining the final color.

An RGB value by itself has no meaning. It's the color model that defines how the three components interact within a [color space](https://developer.mozilla.org/en-US/docs/Glossary/color%20space) to define a color. Graphically, a point in a three-dimensional grid or cube represents a color. Each dimension (or axis) corresponds to a different channel. The RGB color model is then a _cubic_, or _Cartesian_, coordinate system of the underlying color space.

[Source image: The RGB color model as a cube with red, blue, and green axes](https://developer.mozilla.org/en-US/docs/Glossary/RGB/rgb_color_cube.png)

For the web, the underlying color space for an RGB value is _sRGB_ (Standard RGB), and each RGB component is a number between 0 and 1.

Note that `sRGB` is one of [several RGB color spaces](Glossary-Color_space--ad2bcc55fd.md). Other RGB color spaces, like the _Adobe RGB_ color space, can represent a wider [gamut](Glossary-Gamut--ad37250551.md) of color than the _sRGB_ color space. The coordinates in _sRGB_ and _Adobe RGB_ are different.

There are many ways to describe the RGB components of a color. In [CSS](Glossary-CSS--1deefa136a.md), they can be represented in various ways: in [hexadecimal](../web-css/Web-CSS-Reference-Values-hex-color--920ca3fa55.md) notation as a single 24-bit integer (for example, `#add8e6` is light blue) or in functional notation by using [color_value/rgb](../web-css/Web-CSS-Reference-Values-color_value-rgb--decfe8417b.md) with three percent values or numbers ranging from `0` to `255` (for example, `rgb(46 139 87)` is green). CSS also supports the `srgb`, `srgb-linear`, `a98-rgb`, and `prophoto-rgb` color spaces for the [color_value/color](../web-css/Web-CSS-Reference-Values-color_value-color--0937e8fd34.md) function.

RGB is not the only color model that can represent the `sRGB` [color space](https://developer.mozilla.org/en-US/docs/Glossary/color%20space). Cylindrical coordinate systems like the [`HSL`](../web-css/Web-CSS-Reference-Values-color_value-hsl--83fe495589.md) (_hue-saturation-lightness_) or [`HWB`](../web-css/Web-CSS-Reference-Values-color_value-hwb--244577e662.md) (_hue-whiteness-blackness_) color models are also used to represent an `sRGB` color on the web.

## See also

- [&lt;color&gt;](https://developer.mozilla.org/en-US/docs/Web/CSS/color) CSS data type
- [ColorAide: sRGB color space](https://facelessuser.github.io/coloraide/colors/srgb/)
- [RGB color model](https://en.wikipedia.org/wiki/RGB_color_model) on Wikipedia
- [sRGB color space](https://en.wikipedia.org/wiki/SRGB) on Wikipedia
- [Adobe RGB color space](https://en.wikipedia.org/wiki/Adobe_RGB_color_space) on Wikipedia
