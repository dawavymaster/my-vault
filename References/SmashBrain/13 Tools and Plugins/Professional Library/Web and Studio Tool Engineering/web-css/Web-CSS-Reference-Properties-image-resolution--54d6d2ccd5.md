---
title: MDN — `image-resolution` CSS property
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/image-resolution
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: b7387bfe5e335c02d807dff532c8986d9c2224327cfbfc9d61ea35b056df9eeb
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 287
upstream_status:
- experimental
---

# MDN — `image-resolution` CSS property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSS: Cascading Style Sheets](Web-CSS--2f6ea8623d.md) · [`image-orientation` CSS property](Web-CSS-Reference-Properties-image-orientation--d1074aa62d.md) · [`image-rendering` CSS property](Web-CSS-Reference-Properties-image-rendering--8d1481c0b7.md) · [`object-fit` CSS property](Web-CSS-Reference-Properties-object-fit--6391e771d4.md) · [`object-position` CSS property](Web-CSS-Reference-Properties-object-position--befd35a627.md) · [`<resolution>` CSS type](Web-CSS-Reference-Values-resolution--7a1bd99706.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/image-resolution) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/image-resolution/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/image-resolution/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-property`
- spec-urls: `https://drafts.csswg.org/css-images-4/#the-image-resolution`

## Reference text

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/image-resolution)

The **`image-resolution`** [CSS](Web-CSS--2f6ea8623d.md) property specifies the intrinsic resolution of all raster images used in or on the element. It affects content images such as replaced elements and generated content, and decorative images such as `background-image` images.

The image resolution is defined as the number of image pixels per unit length, e.g., pixels per inch. By default, CSS assumes a resolution of one image pixel per CSS px unit; however, the `image-resolution` property allows a different resolution to be specified.

## Syntax

```css
image-resolution: from-image;
image-resolution: 300dpi;
image-resolution: from-image 300dpi;
image-resolution: 300dpi snap;

/* Global values */
image-resolution: inherit;
image-resolution: initial;
image-resolution: revert;
image-resolution: revert-layer;
image-resolution: unset;
```

### Values

This property is specified as one or more space-separated values from the following list:

- [resolution](Web-CSS-Reference-Values-resolution--7a1bd99706.md)
  - : Specifies the intrinsic resolution explicitly.
- `from-image`
  - : Uses the intrinsic resolution as specified by the image format. If the image does not specify its own resolution, the explicitly specified resolution is used (if given), else it defaults to `1dppx` (1 image pixel per CSS px unit).
- `snap`
  - : If the `snap` keyword is provided, the computed resolution is the specified resolution rounded to the nearest value that would map one image pixel to an integer number of [device pixels](https://developer.mozilla.org/en-US/docs/Glossary/device%20pixel). If the resolution is taken from the image, then the used intrinsic resolution is the image's native resolution similarly adjusted.

> [!NOTE]
> As vector formats such as SVG do not have an intrinsic resolution, this property has no effect on vector images.

## Formal definition

[MDN cssinfo](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/image-resolution)

## Formal syntax

[MDN csssyntax](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/image-resolution)

## Examples

### Setting a high dpi for print

When printing the document, use a higher resolution.

```css
@media print {
  .my-image {
    image-resolution: 300dpi;
  }
}
```

### Use image resolution with fallback

Uses the resolution from the image. If the image does not have a resolution, use 300dpi rather than the default 1dppx.

```css
.my-image {
  image-resolution: from-image 300dpi;
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/image-resolution)

## Browser compatibility

Currently, no browsers support this feature.

## See also

- Other image-related CSS properties: [object-fit](Web-CSS-Reference-Properties-object-fit--6391e771d4.md), [object-position](Web-CSS-Reference-Properties-object-position--befd35a627.md), [image-orientation](Web-CSS-Reference-Properties-image-orientation--d1074aa62d.md), [image-rendering](Web-CSS-Reference-Properties-image-rendering--8d1481c0b7.md).
- [Chromium bug: 1086473](https://crbug.com/1086473).
