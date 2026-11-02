---
title: MDN — `<resolution>` CSS type
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/resolution
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: d99298d4af9c417d6005b7c24009fdc62c50a68aab374d367780868912a5b04c
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 286
---

# MDN — `<resolution>` CSS type

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSS: Cascading Style Sheets](Web-CSS--2f6ea8623d.md) · [CSS media queries](Web-CSS-Guides-Media_queries--5f79203313.md) · [Using media queries](Web-CSS-Guides-Media_queries-Using--e3b7e64ac8.md) · [`image-resolution` CSS property](Web-CSS-Reference-Properties-image-resolution--54d6d2ccd5.md) · [CSS data types](Web-CSS-Reference-Values-Data_types--2bc94b08f9.md) · [`<length>` CSS type](Web-CSS-Reference-Values-length--3aea6e399e.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/resolution) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/values/resolution/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/values/resolution/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-type`
- browser-compat: `css.types.resolution`

## Reference text

The **`<resolution>`** [CSS](Web-CSS--2f6ea8623d.md) [data type](Web-CSS-Reference-Values-Data_types--2bc94b08f9.md), used for describing [resolutions](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@media/resolution) in [media queries](Web-CSS-Guides-Media_queries--5f79203313.md), denotes the pixel density of an output device, i.e., its resolution.

On screens, the units are related to _CSS_ inches, centimeters, or pixels, not physical values.

## Syntax

The `<resolution>` data type consists of a strictly positive [&lt;number&gt;](Web-CSS-Reference-Values-number--b3ba697ee0.md) followed by one of the units listed below. As with all CSS dimensions, there is no space between the unit literal and the number.

### Units

- `dpi`
  - : Represents the number of [dots per inch](https://en.wikipedia.org/wiki/Dots_per_inch). Screens typically contains 72 or 96 dots per inch, but the dpi for printed documents is usually much greater. As 1 inch is 2.54 cm, `1dpi ≈ 0.39dpcm`.
- `dpcm`
  - : Represents the number of [dots per centimeter](https://en.wikipedia.org/wiki/Dots_per_inch). As 1 inch is 2.54 cm, `1dpcm ≈ 2.54dpi`.
- `dppx`
  - : Represents the number of dots per [`px`](Web-CSS-Reference-Values-length--3aea6e399e.md) unit. Due to the 1:96 fixed ratio of CSS `in` to CSS `px`, `1dppx` is equivalent to `96dpi`, which corresponds to the default resolution of images displayed in CSS as defined by [image-resolution](Web-CSS-Reference-Properties-image-resolution--54d6d2ccd5.md).
- `x`
  - : Alias for `dppx`.

> [!NOTE]
> Although the number `0` is always the same regardless of unit, the unit may not be omitted. In other words, `0` is invalid and does not represent `0dpi`, `0dpcm`, or `0dppx`.

## Examples

### Use in a media query

```css
@media print and (resolution >= 300dpi) {
  /* … */
}

@media (resolution: 120dpcm) {
  /* … */
}

@media (resolution >= 2dppx) {
  /* … */
}

@media (resolution: 1x) {
  /* … */
}
```

### Valid resolutions

```plain example-good
96dpi
50.82dpcm
3dppx
```

### Invalid resolutions

```plain example-bad
72 dpi     Spaces are not allowed between the number and the unit.
ten dpi    The number must use digits only.
0          The unit is required.
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/resolution)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/resolution)

## See also

- [resolution](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@media/resolution) media feature
- The [image-resolution](Web-CSS-Reference-Properties-image-resolution--54d6d2ccd5.md) property
- [Using @media queries](Web-CSS-Guides-Media_queries-Using--e3b7e64ac8.md)
