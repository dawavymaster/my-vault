---
title: MDN — `background-size` CSS property
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/background-size
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: f0edabd54f882784eafa4a7ca2083371138dad9198326997dd54fe883f9c3463
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 946
---

# MDN — `background-size` CSS property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Viewport](../glossary/Glossary-Viewport--80a2af57d9.md) · [CSS: Cascading Style Sheets](Web-CSS--2f6ea8623d.md) · [Resizing background images with background-size](Web-CSS-Guides-Backgrounds_and_borders-Resizing_background_images--3f531fda47.md) · [Scaling SVG backgrounds](Web-CSS-Guides-Backgrounds_and_borders-Scaling_SVG_backgrounds--ad12362e5d.md) · [`background-attachment` CSS property](Web-CSS-Reference-Properties-background-attachment--16a2e6d152.md) · [`background-color` CSS property](Web-CSS-Reference-Properties-background-color--6a508a7d92.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/background-size) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/background-size/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/background-size/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-property`
- browser-compat: `css.properties.background-size`

## Reference text

The **`background-size`** [CSS](Web-CSS--2f6ea8623d.md) property sets the size of the element's background image.
The image can be left to its natural size, stretched, or constrained to fit the available space.

Spaces not covered by a background image are filled with the [background-color](Web-CSS-Reference-Properties-background-color--6a508a7d92.md) property, and the background color will be visible behind background images that have transparency/translucency.

[MDN InteractiveExample — CSS Demo: background-size](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/background-size)

```css interactive-example-choice
background-size: contain;
```

```css interactive-example-choice
background-size: contain;
background-repeat: no-repeat;
```

```css interactive-example-choice
background-size: cover;
```

```css interactive-example-choice
background-size: 30%;
```

```css interactive-example-choice
background-size: 200px 100px;
```

```html interactive-example
<section id="default-example">
  <div class="transition-all" id="example-element"></div>
</section>
```

```css interactive-example
#example-element {
  background-image: url("/shared-assets/images/examples/hand.jpg");
  min-width: 100%;
  min-height: 100%;
}
```

## Syntax

```css
/* Keyword values */
background-size: cover;
background-size: contain;

/* One-value syntax */
/* the width of the image (height becomes 'auto') */
background-size: 50%;
background-size: 3.2em;
background-size: 12px;
background-size: auto;

/* Two-value syntax */
/* first value: width of the image, second value: height */
background-size: 50% auto;
background-size: 3em 25%;
background-size: auto 6px;
background-size: auto auto;

/* Multiple backgrounds */
background-size: auto, auto; /* Not to be confused with `auto auto` */
background-size: 50%, 25%, 25%;
background-size: 6px, auto, contain;

/* Global values */
background-size: inherit;
background-size: initial;
background-size: revert;
background-size: revert-layer;
background-size: unset;
```

The `background-size` property is specified in one of the following ways:

- Using the keyword values `contain` or `cover`.
- Using a width value only, in which case the height defaults to `auto`.
- Using both a width and a height value, in which case the first sets the width and the second sets the height.
  Each value can be a [&lt;length&gt;](Web-CSS-Reference-Values-length--3aea6e399e.md), a [&lt;percentage&gt;](Web-CSS-Reference-Values-percentage--0da59b43b6.md), or `auto`.

To specify the size of multiple background images, separate the value for each one with a comma.

### Values

- `contain`
  - : Scales the image as large as possible within its container without cropping or stretching the image.
    If the container is larger than the image, this will result in image tiling, unless the [background-repeat](Web-CSS-Reference-Properties-background-repeat--fe9c35b2d1.md) property is set to `no-repeat`.
- `cover`
  - : Scales the image (while preserving its ratio) to the smallest possible size to fill the container (that is: both its height and width completely _cover_ the container), leaving no empty space.
    If the proportions of the background differ from the element, the image is cropped either vertically or horizontally.
- `auto`
  - : Scales the background image in the corresponding direction such that its intrinsic proportions are maintained.
- [&lt;length&gt;](Web-CSS-Reference-Values-length--3aea6e399e.md)
  - : Stretches the image in the corresponding dimension to the specified length. Negative values are not allowed.
- [&lt;percentage&gt;](Web-CSS-Reference-Values-percentage--0da59b43b6.md)
  - : Stretches the image in the corresponding dimension to the specified percentage of the _background positioning area_.
    The background positioning area is determined by the value of [background-origin](https://developer.mozilla.org/en-US/docs/Web/CSS/background-origin) (by default, the padding box).
    However, if the background's [background-attachment](Web-CSS-Reference-Properties-background-attachment--16a2e6d152.md) value is `fixed`, the positioning area is instead the entire [viewport](../glossary/Glossary-Viewport--80a2af57d9.md).
    Negative values are not allowed.

### Intrinsic dimensions and proportions

The computation of values depends on the image's intrinsic dimensions (width and height) and intrinsic proportions (width-to-height ratio).
These attributes are as follows:

- A bitmap image (such as JPG) always has intrinsic dimensions and proportions.
- A vector image (such as SVG) does not necessarily have intrinsic dimensions.
  If it has both horizontal and vertical intrinsic dimensions, it also has intrinsic proportions.
  If it has no dimensions or only one dimension, it may or may not have proportions.
- CSS [gradient](Web-CSS-Reference-Values-gradient--e8134947df.md)s have no intrinsic dimensions or intrinsic proportions.
- Background images created with the [element()](Web-CSS-Reference-Values-element--e256d932b9.md) function use the intrinsic dimensions and proportions of the generating element.

> [!NOTE]
> In Gecko, background images created using the [`element()`](Web-CSS-Reference-Values-element--e256d932b9.md) function are currently treated as images with the dimensions of the element, or of the background positioning area if the element is SVG, with the corresponding intrinsic proportion. This is non-standard behavior.

Based on the intrinsic dimensions and proportions, the rendered size of the background image is computed as follows:

- **If both components of `background-size` are specified and are not `auto`:** The background image is rendered at the specified size.
- **If the `background-size` is `contain` or `cover`:** While preserving its intrinsic proportions, the image is rendered at the largest size contained within, or covering, the background positioning area.
  If the image has no intrinsic proportions, then it's rendered at the size of the background positioning area.
- **If the `background-size` is `auto` or `auto auto`:**
  - If the image has both horizontal and vertical intrinsic dimensions, it's rendered at that size.
  - If the image has no intrinsic dimensions and has no intrinsic proportions, it's rendered at the size of the background positioning area.
  - If the image has no intrinsic dimensions but has intrinsic proportions, it's rendered as if `contain` had been specified instead.
  - If the image has only one intrinsic dimension and has intrinsic proportions, it's rendered at the size corresponding to that one dimension.
    The other dimension is computed using the specified dimension and the intrinsic proportions.
  - If the image has only one intrinsic dimension but has no intrinsic proportions, it's rendered using the specified dimension and the other dimension of the background positioning area.

  > [!NOTE]
  > SVG images have a [`preserveAspectRatio`](../web-svg/Web-SVG-Reference-Attribute-preserveAspectRatio--ca42327817.md) attribute that defaults to the equivalent of `contain`; an explicit `background-size` causes `preserveAspectRatio` to be ignored.

- **If the `background-size` has one `auto` component and one non-`auto` component:**
  - If the image has intrinsic proportions, it's stretched to the specified dimension.
    The unspecified dimension is computed using the specified dimension and the intrinsic proportions.
  - If the image has no intrinsic proportions, it's stretched to the specified dimension.
    The unspecified dimension is computed using the image's corresponding intrinsic dimension, if there is one.
    If there is no such intrinsic dimension, it becomes the corresponding dimension of the background positioning area.

> [!NOTE]
> Background sizing for vector images that lack intrinsic dimensions or proportions is not yet fully implemented in all browsers.
> Be careful about relying on the behavior described above, and test in multiple browsers to be sure the results are acceptable.

## Formal definition

[MDN cssinfo](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/background-size)

## Formal syntax

[MDN csssyntax](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/background-size)

## Examples

### Tiling a large image

Let's consider a large image, a 2982x2808 Firefox logo image. We want to tile four copies of this image into a 300x300-pixel element.
To do this, we can use a fixed `background-size` value of 150 pixels.

#### HTML

```html
<div class="tiledBackground"></div>
```

#### CSS

```css
.tiledBackground {
  background-image: url("https://www.mozilla.org/media/img/logos/firefox/logo-quantum.9c5e96634f92.png");
  background-size: 150px;
  width: 300px;
  height: 300px;
  border: 2px solid;
  color: pink;
}
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/background-size)

See [Resizing background images](Web-CSS-Guides-Backgrounds_and_borders-Resizing_background_images--3f531fda47.md) for more examples.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/background-size)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/background-size)

## See also

- [Resizing background images](Web-CSS-Guides-Backgrounds_and_borders-Resizing_background_images--3f531fda47.md)
- [Scaling SVG backgrounds](Web-CSS-Guides-Backgrounds_and_borders-Scaling_SVG_backgrounds--ad12362e5d.md)
- [object-fit](Web-CSS-Reference-Properties-object-fit--6391e771d4.md)
