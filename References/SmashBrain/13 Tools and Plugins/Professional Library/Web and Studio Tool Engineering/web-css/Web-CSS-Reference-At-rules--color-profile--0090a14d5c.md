---
title: MDN — `@color-profile` CSS at-rule
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@color-profile
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: b06a20578279b495c602c025833a08dec2f977def61a36fa614cb4c34d895d6b
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 373
---

# MDN — `@color-profile` CSS at-rule

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Gamut](../glossary/Glossary-Gamut--ad37250551.md) · [CSS: Cascading Style Sheets](Web-CSS--2f6ea8623d.md) · [CSS colors](Web-CSS-Guides-Colors--d0bd84cf09.md) · [At-rules](Web-CSS-Guides-Syntax-At-rules--2742f2b06e.md) · [`color()` CSS function](Web-CSS-Reference-Values-color_value-color--0937e8fd34.md) · [`<dashed-ident>` CSS type](Web-CSS-Reference-Values-dashed-ident--2392119925.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@color-profile) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/at-rules/@color-profile/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/at-rules/@color-profile/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-at-rule`
- spec-urls: `https://www.w3.org/TR/css-color-5/#at-profile`

## Reference text

The **`@color-profile`** [CSS](Web-CSS--2f6ea8623d.md) [at-rule](Web-CSS-Guides-Syntax-At-rules--2742f2b06e.md) defines and names a color profile which can later be used in the [color()](Web-CSS-Reference-Values-color_value-color--0937e8fd34.md) function to specify a color.

## Syntax

```css
@color-profile --swop5c {
  src: url("https://example.org/SWOP2006_Coated5v2.icc");
}
```

### Parameters

- profile name
  - : Either a [&lt;dashed-ident&gt;](Web-CSS-Reference-Values-dashed-ident--2392119925.md) or the identifier `device-cmyk`.

### Descriptors

- `src`
  - : Specifies the URL to retrieve the color-profile information from.
- `rendering-intent`
  - : If the color profile contains more than one rendering intent, this descriptor allows one to be selected as the one to use to define how to map the color to smaller [gamut](../glossary/Glossary-Gamut--ad37250551.md)s than this profile is defined over.

    If used, it must be one of the following keywords:
    - `relative-colorimetric`
      - : Media-relative colorimetric is required to leave source colors that fall inside the destination medium [gamut](../glossary/Glossary-Gamut--ad37250551.md) unchanged relative to the respective media white points. Source colors that are out of the destination medium gamut are mapped to colors on the gamut boundary using a variety of different methods.
    - `absolute-colorimetric`
      - : ICC-absolute colorimetric is required to leave source colors that fall inside the destination medium [gamut](../glossary/Glossary-Gamut--ad37250551.md) unchanged relative to the adopted white (a perfect reflecting diffuser). Source colors that are out of the destination medium gamut are mapped to colors on the gamut boundary using a variety of different methods.
    - `perceptual`
      - : This method is often the preferred choice for images, especially when there are substantial differences between the source and destination (such as a screen display image reproduced on a reflection print). It takes the colors of the source image and re-optimizes the appearance for the destination medium using proprietary methods.
    - `saturation`
      - : This option was created to preserve the relative saturation (chroma) of the original, and to keep solid colors pure. However, it experienced interoperability problems like the perceptual intent.

## Formal syntax

[MDN csssyntax](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@color-profile)

## Examples

This example demonstrates using offset printing to ISO 12647-2:2004 using the CGATS/SWOP TR005 2007 characterization data on grade 5 paper with an ink limit of 300% Total Area Coverage, and medium gray component replacement (GCR). This example is from the specification.

The `src` descriptor specifies the URL to retrieve the color-profile information from.

```css
@color-profile --swop5c {
  src: url("https://example.org/SWOP2006_Coated5v2.icc");
}
.header {
  background-color: color(--swop5c 0% 70% 20% 0%);
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@color-profile)

## Browser compatibility

Currently, no browsers support this feature.

## See also

- [CSS colors](Web-CSS-Guides-Colors--d0bd84cf09.md) module
