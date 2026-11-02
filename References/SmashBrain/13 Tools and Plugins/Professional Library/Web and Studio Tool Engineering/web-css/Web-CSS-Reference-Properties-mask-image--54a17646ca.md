---
title: MDN — `mask-image` CSS property
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/mask-image
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: e947b94d097d0364f6dee8ed76c7ee0206a73a1e18a0921c73d1c4b53a92d60e
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 1230
---

# MDN — `mask-image` CSS property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CORS](../glossary/Glossary-CORS--da176def7b.md) · [CSS: Cascading Style Sheets](Web-CSS--2f6ea8623d.md) · [CSS masking](Web-CSS-Guides-Masking--230fb34606.md) · [Introduction to CSS masking](Web-CSS-Guides-Masking-Introduction--96d8c23d7a.md) · [CSS mask properties](Web-CSS-Guides-Masking-Mask_properties--979795049f.md) · [Declaring multiple masks](Web-CSS-Guides-Masking-Multiple_masks--d3ff8b80ea.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/mask-image) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/mask-image/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/mask-image/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-property`
- browser-compat: `css.properties.mask-image`

## Reference text

The **`mask-image`** [CSS](Web-CSS--2f6ea8623d.md) property sets the image that is used as the mask layer for an element, hiding sections of the element on which the masking image is set based on the alpha channel of the mask image and, depending on the [mask-mode](Web-CSS-Reference-Properties-mask-mode--ff5fb97ab3.md) property value, the luminance of the mask image's colors.

## Syntax

```css
/* Keyword value */
mask-image: none;

/* <mask-source> value */
mask-image: url("masks.svg#mask1");

/* <image> values */
mask-image: linear-gradient(black, transparent);
mask-image: image(url("mask.png"), skyblue);

/* Multiple values */
mask-image: url("mask.png"), linear-gradient(black 25%, transparent 35%);

/* Global values */
mask-image: inherit;
mask-image: initial;
mask-image: revert;
mask-image: revert-layer;
mask-image: unset;
```

### Values

- `none`
  - : This keyword is interpreted as a transparent black image layer.

- `<mask-source>`
  - : A [&lt;url&gt;](Web-CSS-Reference-Values-url_value--400b4d5840.md) reference to a [mask](../web-svg/Web-SVG-Reference-Element-mask--c937f72503.md) or to a CSS image.

- [image](https://developer.mozilla.org/en-US/docs/Web/CSS/image)
  - : An image value used as a mask image layer.

## Description

The `mask-image` property provides a mask that hides part of the element to which it is applied. The value is a comma-separated list of mask references. Each mask reference is an `<image>`, a `<mask-source>`, or the keyword `none`.

An `<image>` can be any type of image, including generated images such as [CSS gradients](Web-CSS-Reference-Values-gradient--e8134947df.md).

If only one value is specified in the `mask-image` property value, and that value is `none`, no masking effect will be apparent. If multiple values are specified, a `none` value included in the list may have no direct effect, however, other `mask-*` values in the same list position will apply to a transparent black mask layer and have no visual effect.

Only image sources served over HTTP and HTTPS protocols are accepted as `<image>` values due to the [CORS](../glossary/Glossary-CORS--da176def7b.md) policy. Images served locally, including relative or absolute `file://` protocols, are not accepted, and will render as transparent black. To test URL image sources locally, [set up a local server](../web-progressive_web_apps/Web-Progressive_web_apps-Tutorials-CycleTracker-Secure_connection--bc3efec790.md).

A mask will be counted as a transparent black image layer, not revealing anything, in the following cases:

- The mask image is empty (zero width or zero height).
- The mask image fails to download.
- The browser does not support the mask image format.
- The mask image doesn't exist.
- The mask value doesn't point to a mask image.

The default value of the [mask-mode](Web-CSS-Reference-Properties-mask-mode--ff5fb97ab3.md) property is `match-source`, which means the mode is defined by the mode of the mask image itself. The mask image's mode is generally `alpha` except when the mask source is an SVG [mask](../web-svg/Web-SVG-Reference-Element-mask--c937f72503.md) element, in which case the mode is `luminance` unless the mode is changed to `alpha` via the CSS [mask-type](Web-CSS-Reference-Properties-mask-type--4e6627b665.md) property or SVG [mask-type](../web-svg/Web-SVG-Reference-Attribute-mask-type--4f2882a437.md) attribute.

The `mask-mode` value is significant, because it determines whether the masking effect depends on the image source's alpha channel values alone or a combination of those and the mask's luminance (the lightness/darkness of the colors that make up the `mask-image`):

- In all cases, the alpha transparency of the mask matters; element areas masked by opaque sections of the `mask-image` will be rendered, while areas masked by transparent image sections are hidden.
- When the `mask-mode` value is set or resolves to `alpha`, only the alpha-channel of the colors matter; the hue, lightness, etc., don't matter.
- If the `mask-mode` property is set or defaults to `luminance`, the masking value is the luminance value of each color multiplied by its alpha value. The `mask-mode` will resolve to `luminance` if explicitly set to that value, or if the property is set to `match-source` and the `mask-image` source is an SVG [mask](../web-svg/Web-SVG-Reference-Element-mask--c937f72503.md) that does not have its [mask-type](Web-CSS-Reference-Properties-mask-type--4e6627b665.md) property or [mask-type](../web-svg/Web-SVG-Reference-Attribute-mask-type--4f2882a437.md) attribute explicitly set to `alpha`.

## Formal definition

[MDN cssinfo](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/mask-image)

## Formal syntax

[MDN csssyntax](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/mask-image)

## Examples

### Gradient as a mask image

In this example, we use an `<image>` value as a mask, defining a CSS [radial gradient](Web-CSS-Reference-Values-gradient-radial-gradient--a004b97013.md) as our mask image to create a round image with a soft edge.

#### HTML

We include an HTML [img](../web-html/Web-HTML-Reference-Elements-img--54b84efd38.md) element, which will also be used in all other examples.

```html live-sample___example-image live-sample___first-example
<img
  src="https://mdn.github.io/shared-assets/images/examples/progress-pride-flag.jpg"
  alt="Pride flag" />
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/mask-image)

#### CSS

We use the CSS [gradient/radial-gradient](Web-CSS-Reference-Values-gradient-radial-gradient--a004b97013.md) function to create a mask that has a black circle with a radius that is half the width of the mask, before transitioning to being transparent over 10%.

```css live-sample___first-example
img {
  mask-image: radial-gradient(black 50%, transparent 60%);
}
```

#### Results

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/mask-image)

The part of the original element that is masked by the black circle is fully opaque, fading to transparent as the mask fades to transparent.

### Image resource as a mask image

In this example, the `<mask-source>` used as our mask image is an external SVG.

#### HTML

We include the same image as the previous example. We've also included the image we will be using as the mask; a star whose [fill-opacity](Web-CSS-Reference-Properties-fill-opacity--33ffc6d0a6.md) is `0.5`, or 50% opaque.

```html
<img
  src="https://mdn.github.io/shared-assets/images/examples/progress-pride-flag.jpg"
  alt="Pride flag" />

<img
  src="https://mdn.github.io/shared-assets/images/examples/mask-star.svg"
  alt="A star" />
```

#### CSS

We use `mask-star.svg` as a mask image on our first image:

```css
img:first-of-type {
  mask-image: url("https://mdn.github.io/shared-assets/images/examples/mask-star.svg");
}
```

#### Results

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/mask-image)

The mask is semi-opaque, which is why the colors are not as vibrant as the previous example. The part of the image that is visible is 50% opaque; the opacity of the mask applied.
The mask is smaller than the image, so repeats by default. We could have used [mask-repeat](Web-CSS-Reference-Properties-mask-repeat--9e8fb47f1f.md) to control the repeating or [mask-size](Web-CSS-Reference-Properties-mask-size--2dd52d52ed.md) to change the size of the mask, which we do in the next example.

### Multiple masks

This example demonstrates applying multiple masks.

```html hidden
<img
  src="https://mdn.github.io/shared-assets/images/examples/progress-pride-flag.jpg"
  alt="Pride flag" />
```

#### CSS

We apply two masks — the same semi-transparent SVG as in the previous example, and a [gradient/repeating-radial-gradient](Web-CSS-Reference-Values-gradient-repeating-radial-gradient--fe54c7ab70.md). We control the size of the masks using the [mask-size](Web-CSS-Reference-Properties-mask-size--2dd52d52ed.md) property. Because our first mask is not sized at 100%, we make sure our masks are centered and don't repeat with the [mask-position](Web-CSS-Reference-Properties-mask-position--95ae8a9aee.md) and [mask-repeat](Web-CSS-Reference-Properties-mask-repeat--9e8fb47f1f.md) properties, respectively.

```css
img {
  mask-size: 95%, 100%;
  mask-position: center;
  mask-repeat: no-repeat;
  mask-image:
    url("https://mdn.github.io/shared-assets/images/examples/mask-star.svg"),
    repeating-radial-gradient(transparent 0 5px, black 5px 10px);
}
```

#### Results

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/mask-image)

### Masking with SVG `<mask>`

This example demonstrates using SVG [mask](../web-svg/Web-SVG-Reference-Element-mask--c937f72503.md) elements as masks. In this case, the color of the mask matters as the [mask-type](Web-CSS-Reference-Properties-mask-type--4e6627b665.md) value for SVG masks defaults to `luminance`, which means white opaque areas (100% luminance) will be masked and visible, transparent and black areas (0% luminance) will be clipped, and anything in between will be partially masked.

#### HTML

We've included an `id` for each of our four images, and an SVG that contains an equal number of `<mask>` elements.

```html
<img
  id="green"
  src="https://mdn.github.io/shared-assets/images/examples/progress-pride-flag.jpg"
  alt="Pride flag" />
<img
  id="stroke"
  src="https://mdn.github.io/shared-assets/images/examples/progress-pride-flag.jpg"
  alt="Pride flag" />
<img
  id="both"
  src="https://mdn.github.io/shared-assets/images/examples/progress-pride-flag.jpg"
  alt="Pride flag" />
<img
  id="alphaMode"
  src="https://mdn.github.io/shared-assets/images/examples/progress-pride-flag.jpg"
  alt="Pride flag" />

<svg height="0" width="0">
  <mask id="greenMask">
    <path
      d="M20,70 A40,40,0,0,1,100,70 A40,40,0,0,1,180,70 Q180,130,100,190 Q20,130,20,70 Z"
      fill="green" />
  </mask>
  <mask id="strokeMask">
    <path
      d="M20,70 A40,40,0,0,1,100,70 A40,40,0,0,1,180,70 Q180,130,100,190 Q20,130,20,70 Z"
      fill="none"
      stroke="white"
      stroke-width="20" />
  </mask>
  <mask id="bothMask">
    <path
      d="M20,70 A40,40,0,0,1,100,70 A40,40,0,0,1,180,70 Q180,130,100,190 Q20,130,20,70 Z"
      fill="green"
      stroke="white"
      stroke-width="20" />
  </mask>
  <mask id="black">
    <path
      d="M20,70 A40,40,0,0,1,100,70 A40,40,0,0,1,180,70 Q180,130,100,190 Q20,130,20,70 Z"
      fill="black" />
  </mask>
</svg>
```

```html hidden
<p>
  <label>
    <input type="checkbox" />
    Set the <code>mask-mode</code> to <code>alpha</code>.
  </label>
</p>
```

#### CSS

We apply a different `<mask>` to each `<img>`. No part of the last image, with the `black` fill, will be visible by default. In this case, while all colors used in this example are fully opaque, the `mask-mode` defaults to `match-type`, which resolves to `luminance` in this case.

```css
#green {
  mask-image: url("#greenMask");
}
#stroke {
  mask-image: url("#strokeMask");
}
#both {
  mask-image: url("#bothMask");
}
#alphaMode {
  mask-image: url("#black");
}

body:has(:checked) img {
  mask-mode: alpha;
}
```

The luminance values of `black`, `white`, and `green` are `0`, `100`, and [`46.228`](https://www.colorhexa.com/008000), respectively. This means the areas where the mask is white will be visible, whereas areas where the mask is black or fully transparent will be clipped (not visible). Areas where the mask is green will be visible but lighter, equivalent to having a white mask that is 46.228% opaque.

#### Results

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/mask-image)

Toggle the checkbox to toggle the value of the `mask-mode` between `alpha` (checked) and the initial value, which resolves to `luminance` (unchecked). When `alpha` is used, the color of the mask doesn't matter; all that matters is the alpha-transparency. When the value resolves to `luminance`, `white` areas are visible, `black` areas are not, and `green` areas are visible but at an opacity that matches the luminance of the color `green`. When `mask-mode` is set to `alpha`, the colors are equivalent as they are all fully opaque.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/mask-image)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/mask-image)

## See also

- [mask](Web-CSS-Reference-Properties-mask--77707bece2.md) shorthand
- [mask-origin](Web-CSS-Reference-Properties-mask-origin--590c140d46.md)
- [mask-position](Web-CSS-Reference-Properties-mask-position--95ae8a9aee.md)
- [mask-repeat](Web-CSS-Reference-Properties-mask-repeat--9e8fb47f1f.md)
- [mask-size](Web-CSS-Reference-Properties-mask-size--2dd52d52ed.md)
- [mask-border](Web-CSS-Reference-Properties-mask-border--db2ced127e.md)
- [clip-path](Web-CSS-Reference-Properties-clip-path--9a10446fa0.md)
- [background-image](Web-CSS-Reference-Properties-background-image--c0ca0e4545.md)
- [Introduction to CSS masking](Web-CSS-Guides-Masking-Introduction--96d8c23d7a.md)
- [CSS `mask` properties](Web-CSS-Guides-Masking-Mask_properties--979795049f.md)
- [Declaring multiple masks](Web-CSS-Guides-Masking-Multiple_masks--d3ff8b80ea.md)
- [CSS masking](Web-CSS-Guides-Masking--230fb34606.md) module
