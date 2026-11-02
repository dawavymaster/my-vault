---
title: MDN — `color-gamut` CSS media feature
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@media/color-gamut
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 1f705cc82b8267378eb61a9fde8107ea574d028ae14b2dd6fc466333f26e0967
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 239
---

# MDN — `color-gamut` CSS media feature

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Color space](../glossary/Glossary-Color_space--ad2bcc55fd.md) · [Gamut](../glossary/Glossary-Gamut--ad37250551.md) · [CSS: Cascading Style Sheets](Web-CSS--2f6ea8623d.md) · [CSS colors](Web-CSS-Guides-Colors--d0bd84cf09.md) · [CSS media queries](Web-CSS-Guides-Media_queries--5f79203313.md) · [Using media queries](Web-CSS-Guides-Media_queries-Using--e3b7e64ac8.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@media/color-gamut) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/at-rules/@media/color-gamut/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/at-rules/@media/color-gamut/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-media-feature`
- browser-compat: `css.at-rules.media.color-gamut`

## Reference text

The **`color-gamut`** [CSS](Web-CSS--2f6ea8623d.md) [media feature](Web-CSS-Reference-At-rules--media--680d5f3b8d.md) is used to apply CSS styles based on the approximate range of color [gamut](../glossary/Glossary-Gamut--ad37250551.md) supported by the [user agent](https://developer.mozilla.org/en-US/docs/Glossary/user%20agent) and the output device.

## Syntax

The `color-gamut` feature is specified as one of the following [color spaces](https://developer.mozilla.org/en-US/docs/Glossary/color%20space) as keyword values:

- `srgb`
  - : The user agent and the output device can support approximately the [sRGB](../glossary/Glossary-Color_space--ad2bcc55fd.md) gamut or more. This includes the vast majority of color displays.
- `p3`
  - : The user agent and the output device can support approximately the gamut specified by the [Display P3](https://registry.color.org/rgb-registry/displayp3) color space or more. The P3 gamut is larger than and includes the sRGB gamut.
- `rec2020`
  - : The user agent and the output device can support approximately the gamut specified by the [ITU-R Recommendation BT.2020](https://en.wikipedia.org/wiki/Rec._2020) color space or more. The REC. 2020 gamut is larger than and includes the P3 gamut.

## Examples

### HTML

```html
<p>This is a test.</p>
```

### CSS

```css
p {
  padding: 10px;
  border: solid;
}

@media (color-gamut: srgb) {
  p {
    background: #f4ae8a;
  }
}
```

### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@media/color-gamut)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@media/color-gamut)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@media/color-gamut)

## See also

- [`color()`](Web-CSS-Reference-Values-color_value-color--0937e8fd34.md) function to specify colors in a defined colorspace.
- [CSS colors](Web-CSS-Guides-Colors--d0bd84cf09.md) module
- [@media](Web-CSS-Reference-At-rules--media--680d5f3b8d.md) at-rule that is used to specify the color-gamut expression.
- [Using media queries](Web-CSS-Guides-Media_queries-Using--e3b7e64ac8.md) to understand when and how to use a media query.
- [CSS media queries](Web-CSS-Guides-Media_queries--5f79203313.md) module
- [sRGB](https://en.wikipedia.org/wiki/SRGB) on Wikipedia
