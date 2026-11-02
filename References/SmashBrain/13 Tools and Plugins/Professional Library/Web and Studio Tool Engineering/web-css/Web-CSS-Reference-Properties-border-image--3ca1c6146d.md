---
title: MDN — `border-image` CSS property
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/border-image
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: dc7fc9e48c67564f928dc54a4899222aedad449edb09e9e70097d1d6c4c95598
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 604
---

# MDN — `border-image` CSS property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Perceivable](../web-accessibility/Web-Accessibility-Guides-Understanding_WCAG-Perceivable--7bc9c3c97e.md) · [CSS: Cascading Style Sheets](Web-CSS--2f6ea8623d.md) · [CSS property value processing](Web-CSS-Guides-Cascade-Property_value_processing--f9a4ec6dc3.md) · [Shorthand properties](Web-CSS-Guides-Cascade-Shorthand_properties--25222d9387.md) · [`background-image` CSS property](Web-CSS-Reference-Properties-background-image--c0ca0e4545.md) · [`border` CSS property](Web-CSS-Reference-Properties-border--0cf5caaf6b.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/border-image) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/border-image/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/border-image/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-shorthand-property`
- browser-compat: `css.properties.border-image`

## Reference text

The **`border-image`** [CSS](Web-CSS--2f6ea8623d.md) [shorthand](Web-CSS-Guides-Cascade-Shorthand_properties--25222d9387.md) property draws an image around a given element. It replaces the element's regular [border](Web-CSS-Reference-Properties-border--0cf5caaf6b.md).

> [!NOTE]
> You should specify a separate [border-style](Web-CSS-Reference-Properties-border-style--d125c3721e.md) in case the border image fails to load. Although the specification doesn't strictly require it, some browsers don't render the border image if [border-style](Web-CSS-Reference-Properties-border-style--d125c3721e.md) is `none` or [border-width](Web-CSS-Reference-Properties-border-width--de7e6a6114.md) is `0`.

[MDN InteractiveExample — CSS Demo: border-image](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/border-image)

```css interactive-example-choice
border-image: url("/shared-assets/images/examples/border-diamonds.png") 30;
```

```css interactive-example-choice
border-image: url("/shared-assets/images/examples/border-diamonds.png") 30 /
  19px round;
```

```css interactive-example-choice
border-image: url("/shared-assets/images/examples/border-diamonds.png") 30
  fill / 30px / 30px space;
```

```css interactive-example-choice
border-image: linear-gradient(#f6b73c, #4d9f0c) 30;
```

```css interactive-example-choice
border-image: repeating-linear-gradient(30deg, #4d9f0c, #9198e5, #4d9f0c 20px)
  60;
```

```html interactive-example
<section id="default-example">
  <div id="example-element">This is a box with a border around it.</div>
</section>
```

```css interactive-example
#example-element {
  width: 80%;
  height: 80%;
  display: flex;
  align-items: center;
  justify-content: center;
  padding: 50px;
  background: #fff3d4;
  color: black;
  border: 30px solid;
  border-image: url("/shared-assets/images/examples/border-diamonds.png") 30
    round;
  font-size: 1.2em;
}
```

## Constituent properties

This property is a shorthand for the following CSS properties:

- [border-image-outset](Web-CSS-Reference-Properties-border-image-outset--f90ba8993d.md)
- [border-image-repeat](Web-CSS-Reference-Properties-border-image-repeat--477e488f17.md)
- [border-image-slice](Web-CSS-Reference-Properties-border-image-slice--81ab40657b.md)
- [border-image-source](https://developer.mozilla.org/en-US/docs/Web/CSS/border-image-source)
- [border-image-width](Web-CSS-Reference-Properties-border-image-width--53b9629073.md)

This shorthand property is reset, with all the longhand properties set to their initial values, by the CSS [border](Web-CSS-Reference-Properties-border--0cf5caaf6b.md) shorthand property.

## Syntax

```css
/* source | slice */
border-image: linear-gradient(red, blue) 27;

/* source | slice | repeat */
border-image: url("/images/border.png") 27 space;

/* source | slice | width */
border-image: linear-gradient(red, blue) 27 / 35px;

/* source | slice | width | outset | repeat */
border-image: url("/images/border.png") 27 23 / 50px 30px / 1rem round space;

/* Global values */
border-image: inherit;
border-image: initial;
border-image: revert;
border-image: revert-layer;
border-image: unset;
```

The `border-image` property may be specified with anywhere from one to five of the values listed below.

> [!NOTE]
> If the [computed value](Web-CSS-Guides-Cascade-Property_value_processing--f9a4ec6dc3.md) of [border-image-source](https://developer.mozilla.org/en-US/docs/Web/CSS/border-image-source) is `none`, or if the image cannot be displayed, the [border-style](Web-CSS-Reference-Properties-border-style--d125c3721e.md) will be displayed instead.

### Values

- `<'border-image-source'>`
  - : The source image. See [border-image-source](https://developer.mozilla.org/en-US/docs/Web/CSS/border-image-source).
- `<'border-image-slice'>`
  - : The dimensions for slicing the source image into regions. Up to four values may be specified. See [border-image-slice](Web-CSS-Reference-Properties-border-image-slice--81ab40657b.md).
- `<'border-image-width'>`
  - : The width of the border image. Up to four values may be specified. See [border-image-width](Web-CSS-Reference-Properties-border-image-width--53b9629073.md).
- `<'border-image-outset'>`
  - : The distance of the border image from the element's outside edge. Up to four values may be specified. See [border-image-outset](Web-CSS-Reference-Properties-border-image-outset--f90ba8993d.md).
- `<'border-image-repeat'>`
  - : Defines how the edge regions of the source image are adjusted to fit the dimensions of the border image. Up to two values may be specified. See [border-image-repeat](Web-CSS-Reference-Properties-border-image-repeat--477e488f17.md).

## Accessibility

Assistive technology cannot parse border images. If the image contains information critical to understanding the page's overall purpose, it is better to describe it semantically in the document.

- [MDN Understanding WCAG, Guideline 1.1 explanations](../web-accessibility/Web-Accessibility-Guides-Understanding_WCAG-Perceivable--7bc9c3c97e.md)
- [Understanding Success Criterion 1.1.1 | Understanding WCAG 2.0](https://www.w3.org/TR/UNDERSTANDING-WCAG20/text-equiv-all.html)

## Formal definition

[MDN cssinfo](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/border-image)

## Formal syntax

[MDN csssyntax](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/border-image)

## Examples

### Bitmap

In this example, we will apply a diamond pattern to an element's borders. The source for the border image is a ".png" file of 81 by 81 pixels, with three diamonds going vertically and horizontally:

[Source image: Eight diamonds: four red diamonds, one in each corner, and four orange diamonds, one on each side. The middle is empty.](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/border-image/border.png)

#### HTML

```html
<div id="bitmap">
  This element is surrounded by a bitmap-based border image!
</div>
```

#### CSS

To match the size of a single diamond, we will use a value of 81 divided by 3, or `27`, for slicing the image into corner and edge regions. To center the border image on the edge of the element's background, we will make the outset values equal to half of the width values. Finally, a repeat value of `round` will make the border slices fit evenly, i.e., without clipping or gaps.

```css
#bitmap {
  width: 200px;
  background-color: #ffffaa;
  border: 36px solid orange;
  margin: 30px;
  padding: 10px;

  border-image: url("border.png") 27 / 36px 28px 18px 8px / 18px 14px 9px 4px
    round;
}
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/border-image)

### Gradient

#### HTML

```html
<div id="gradient">
  This element is surrounded by a gradient-based border image!
</div>
```

#### CSS

```css
#gradient {
  width: 200px;
  border: 30px solid;
  border-image: repeating-linear-gradient(45deg, #ff3333, #33bbff, #ff3333 30px)
    60;
  padding: 20px;
}
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/border-image)

### Rounded borders

[border-radius](Web-CSS-Reference-Properties-border-radius--c4dc916bf2.md) has no effect on the border image. This is because [border-image-outset](Web-CSS-Reference-Properties-border-image-outset--f90ba8993d.md) is able to place the image outside the border box, so it doesn't make sense for the border image to be clipped by the border area. To create rounded borders when using a border image, you should create the image itself with rounded corners, or, in the case of a gradient, draw it as the background instead. Below, we show one approach to do this, which is to use two [background-image](Web-CSS-Reference-Properties-background-image--c0ca0e4545.md)s: one that extends the border box, and another for the padding box.

#### HTML

```html
<div id="rounded">
  This element is surrounded by a border image with rounded corners!
</div>
```

#### CSS

```css
#rounded {
  width: 200px;
  /* Use transparent so the background image is visible */
  border: 10px solid transparent;
  padding: 20px;
  border-radius: 20px;
  background-image:
    linear-gradient(white, white), linear-gradient(to right, cyan, lime);
  background-origin: border-box;
  background-clip: padding-box, border-box;
}
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/border-image)

> [!NOTE]
> There is a new `{{cssxref("background-clip")}}: border-area` value [being proposed](https://github.com/w3c/csswg-drafts/issues/9456) to address this use case.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/border-image)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/border-image)

## See also

- [border](Web-CSS-Reference-Properties-border--0cf5caaf6b.md)
- [outline](Web-CSS-Reference-Properties-outline--293c0829fe.md)
- [box-shadow](Web-CSS-Reference-Properties-box-shadow--3671c335c8.md)
- [background-image](Web-CSS-Reference-Properties-background-image--c0ca0e4545.md)
- [&lt;url&gt;](Web-CSS-Reference-Values-url_value--400b4d5840.md) type
- Gradient functions: [conic-gradient()](Web-CSS-Reference-Values-gradient-conic-gradient--45c4b20f8d.md), [repeating-conic-gradient()](Web-CSS-Reference-Values-gradient-repeating-conic-gradient--2319197a75.md), [linear-gradient()](Web-CSS-Reference-Values-gradient-linear-gradient--2618c5cd59.md), [repeating-linear-gradient()](Web-CSS-Reference-Values-gradient-repeating-linear-gradient--de87d63bc7.md), [radial-gradient()](Web-CSS-Reference-Values-gradient-radial-gradient--a004b97013.md), [repeating-radial-gradient()](Web-CSS-Reference-Values-gradient-repeating-radial-gradient--fe54c7ab70.md)
- [Border images in CSS: A key focus area for Interop 2023](https://developer.mozilla.org/en-US/blog/border-images-interop-2023/) on MDN blog (2023)
