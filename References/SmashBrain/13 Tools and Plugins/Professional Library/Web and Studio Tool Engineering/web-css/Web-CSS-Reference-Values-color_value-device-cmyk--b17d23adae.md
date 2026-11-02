---
title: MDN — `device-cmyk()` CSS function
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/color_value/device-cmyk
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: b7690a6a7c690eec99cd7935bf2585a9970caf2355cbca5f1e13499b2c58f418
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 217
---

# MDN — `device-cmyk()` CSS function

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSS colors](Web-CSS-Guides-Colors--d0bd84cf09.md) · [`@color-profile` CSS at-rule](Web-CSS-Reference-At-rules--color-profile--0090a14d5c.md) · [`@page` CSS at-rule](Web-CSS-Reference-At-rules--page--b685b777e3.md) · [`<alpha-value>` CSS type](Web-CSS-Reference-Values-alpha-value--18d41c1f1b.md) · [`<color>` CSS type](Web-CSS-Reference-Values-color_value--d48afe8bad.md) · [`<number>` CSS type](Web-CSS-Reference-Values-number--b3ba697ee0.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/color_value/device-cmyk) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/values/color_value/device-cmyk/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/values/color_value/device-cmyk/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-function`
- spec-urls: `https://drafts.csswg.org/css-color-5/#device-cmyk`

## Reference text

The **`device-cmyk()`** functional notation is used to express CMYK colors in a device dependent way, specifying the cyan, magenta, yellow, and black components.

This approach to color is useful when creating material to be output to a particular printer, when the output for particular ink combinations is known. CSS processors may attempt to approximate the color for other media; however, the end result is likely to be different from the printed result without knowing the precise output colorimetry. A [@color-profile](Web-CSS-Reference-At-rules--color-profile--0090a14d5c.md) declaration for `device-cmyk` can specify the exact color profile for conversion.

## Syntax

```css
device-cmyk(0 81% 81% 30%);
device-cmyk(none 0.81 0.81 0.3);
device-cmyk(0 81% 81% 30% / .5);
```

### Values

Functional notation: `device-cmyk(C M Y K[ / A])`

- `C`, `M`, `Y`, `K`
  - : Each a [number](Web-CSS-Reference-Values-number--b3ba697ee0.md) between `0` and `1`, a [percentage](Web-CSS-Reference-Values-percentage--0da59b43b6.md) between `0%` and `100%`, or the keyword `none` providing the cyan, magenta, yellow, and black components of CMYK color.
    > [!NOTE]
    > See [Missing color components](Web-CSS-Reference-Values-color_value--d48afe8bad.md) for more information on the effect of `none`.

- `A` *[optional]*
  - : An [&lt;alpha-value&gt;](Web-CSS-Reference-Values-alpha-value--18d41c1f1b.md) representing the alpha channel value of the color, where the number `0` corresponds to `0%` (fully transparent) and `1` corresponds to `100%` (fully opaque). Additionally, the keyword `none` can be used to explicitly specify no alpha channel.

## Formal syntax

[MDN CSSSyntax](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/color_value/device-cmyk)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/color_value/device-cmyk)

## Browser compatibility

Currently, no browsers support this feature.

## See also

- [CSS colors](Web-CSS-Guides-Colors--d0bd84cf09.md) module
- [@page](Web-CSS-Reference-At-rules--page--b685b777e3.md)
