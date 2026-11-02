---
title: MDN — Intrinsic size
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Glossary/Intrinsic_Size
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: da5b2bd45728e93a405a885c450cd07569553983f94035a76c7748fac43f8e7f
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 447
---

# MDN — Intrinsic size

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [The box model](../learn_web_development/Learn_web_development-Core-Styling_basics-Box_model--f73d62ca1a.md) · [CSS box sizing](../web-css/Web-CSS-Guides-Box_sizing--0696515fd8.md) · [`height` CSS property](../web-css/Web-CSS-Reference-Properties-height--40f535d07f.md) · [`interpolate-size` CSS property](../web-css/Web-CSS-Reference-Properties-interpolate-size--bb359bfec0.md) · [`margin-block` CSS property](../web-css/Web-CSS-Reference-Properties-margin-block--bd6c984f4c.md) · [`margin-inline` CSS property](../web-css/Web-CSS-Reference-Properties-margin-inline--6d3cac4b34.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Glossary/Intrinsic_Size) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/glossary/intrinsic_size/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/glossary/intrinsic_size/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `glossary-definition`

## Reference text

In CSS, the **intrinsic size** of an element is the size it would have based purely on its content, without taking into account the effects of the layout context it appears in. This is the opposite of an element's [extrinsic size](https://developer.mozilla.org/en-US/docs/Glossary/extrinsic%20size), which is determined by external constraints such as container size. An element's intrinsic sizes are represented by its [min-content](https://developer.mozilla.org/en-US/docs/Web/CSS/min-content) and [max-content](https://developer.mozilla.org/en-US/docs/Web/CSS/max-content) sizes.

Inline elements are sized intrinsically. CSS [box model](../learn_web_development/Learn_web_development-Core-Styling_basics-Box_model--f73d62ca1a.md) properties such as [height](../web-css/Web-CSS-Reference-Properties-height--40f535d07f.md), [width](../web-css/Web-CSS-Reference-Properties-width--b5ceaed3be.md), [block-size](https://developer.mozilla.org/en-US/docs/Web/CSS/block-size), [inline-size](https://developer.mozilla.org/en-US/docs/Web/CSS/inline-size), [padding-block](../web-css/Web-CSS-Reference-Properties-padding-block--74f249264c.md), and [margin-block](../web-css/Web-CSS-Reference-Properties-margin-block--bd6c984f4c.md) have no impact on their layout (though [margin-inline](../web-css/Web-CSS-Reference-Properties-margin-inline--6d3cac4b34.md) and [padding-inline](../web-css/Web-CSS-Reference-Properties-padding-inline--4d65b6e447.md) do affect spacing within a line).

For example, the minimum intrinsic size of the inline [span](../web-html/Web-HTML-Reference-Elements-span--e51ef2d8e2.md) element is the smallest size it would have if it were floated (with no other CSS box properties applied) in a container with `inline-size: 0`. The maximum intrinsic size is the opposite; it's the size the same `<span>` would have when placed in a container with an infinite `inline-size`.

Intrinsic size has the same meaning for images as for text — the size at which the images are displayed if no CSS is applied to change the rendering.

Pixel density and resolution affect intrinsic size. By default, images are assumed to have a "1x" pixel density (1 device pixel = 1 CSS pixel), in which case the intrinsic size is simply the pixel height and width. An image's intrinsic size and resolution can be explicitly specified in its [EXIF](https://developer.mozilla.org/en-US/docs/Glossary/EXIF) data. Image pixel density may also be set for images using the [`srcset`](../web-html/Web-HTML-Reference-Elements-img--54b84efd38.md) attribute. Note that if both mechanisms are used, the `srcset` value is applied "over" the EXIF value.

Intrinsic sizes and how they are calculated are defined in the [CSS box sizing](../web-css/Web-CSS-Guides-Box_sizing--0696515fd8.md) module.

## Minimum intrinsic size

To set an element according to its minimum intrinsic size, set the [inline-size](https://developer.mozilla.org/en-US/docs/Web/CSS/inline-size) (or [width](../web-css/Web-CSS-Reference-Properties-width--b5ceaed3be.md) in horizontal writing modes, like English and Hebrew) to [min-content](https://developer.mozilla.org/en-US/docs/Web/CSS/min-content). This sets the element to the size it would be if the text was wrapped as small as possible in the inline direction without causing an overflow, with as much soft-wrapping as possible. For a box containing a string of text, the minimum intrinsic size would be defined by the longest word.

```html hidden
<p>Text wraps, making the element only as wide as its longest word.</p>
```

```css
p {
  inline-size: min-content;
  background-color: palegoldenrod;
}
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Glossary/Intrinsic_Size)

## Maximum intrinsic size

The maximum intrinsic size is the opposite. It is the element's size if the container's inline size were infinite. Text content would display as wide as possible, with no soft-wrapping, even if it overflows its container. The keyword value [max-content](https://developer.mozilla.org/en-US/docs/Web/CSS/max-content) sets this behavior.

```html hidden
<p>Element grows as text doesn't wrap.</p>
<p>
  This paragraph may be wider than the width of the entire page and yet it won't
  wrap because <code>width: max-content</code> is set. It therefore may overflow
  its container.
</p>
```

```css
p {
  width: max-content;
  background-color: palegoldenrod;
}
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Glossary/Intrinsic_Size)

## See also

- Related glossary terms:
  - [Extrinsic size](https://developer.mozilla.org/en-US/docs/Glossary/Extrinsic%20size)
- CSS [min-content](https://developer.mozilla.org/en-US/docs/Web/CSS/min-content), [max-content](https://developer.mozilla.org/en-US/docs/Web/CSS/max-content), and [fit-content](../web-css/Web-CSS-Reference-Values-fit-content--7f44424aeb.md) sizing keywords
- [interpolate-size](../web-css/Web-CSS-Reference-Properties-interpolate-size--bb359bfec0.md)
- [aspect-ratio](https://developer.mozilla.org/en-US/docs/Web/CSS/aspect-ratio)
- [calc-size()](../web-css/Web-CSS-Reference-Values-calc-size--87d27cd3e2.md)
- [CSS box sizing](../web-css/Web-CSS-Guides-Box_sizing--0696515fd8.md) module
- [CSS Box Sizing Module Level 3](https://drafts.csswg.org/css-sizing-3/#intrinsic-sizes) specification
