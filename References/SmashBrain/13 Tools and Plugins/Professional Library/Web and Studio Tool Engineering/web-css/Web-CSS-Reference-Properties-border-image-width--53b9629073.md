---
title: MDN — `border-image-width` CSS property
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/border-image-width
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 5c9e94a2866a6e92b5ef0752eb0da69ffe7a1a350d3a1fca42fa9fa2371d65c8
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 374
---

# MDN — `border-image-width` CSS property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Backgrounds and borders](../learn_web_development/Learn_web_development-Core-Styling_basics-Backgrounds_and_borders--44e76ae51d.md) · [CSS: Cascading Style Sheets](Web-CSS--2f6ea8623d.md) · [CSS backgrounds and borders](Web-CSS-Guides-Backgrounds_and_borders--4e4f6dd022.md) · [`border-image` CSS property](Web-CSS-Reference-Properties-border-image--3ca1c6146d.md) · [`border-image-slice` CSS property](Web-CSS-Reference-Properties-border-image-slice--81ab40657b.md) · [`border-width` CSS property](Web-CSS-Reference-Properties-border-width--de7e6a6114.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/border-image-width) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/border-image-width/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/border-image-width/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-property`
- browser-compat: `css.properties.border-image-width`

## Reference text

The **`border-image-width`** [CSS](Web-CSS--2f6ea8623d.md) property sets the width of an element's [border image](Web-CSS-Reference-Properties-border-image--3ca1c6146d.md).

If this property's value is greater than the element's [border-width](Web-CSS-Reference-Properties-border-width--de7e6a6114.md), the border image will extend beyond the padding (and/or content) edge.

[MDN InteractiveExample — CSS Demo: border-image-width](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/border-image-width)

```css interactive-example-choice
border-image-width: 30px;
```

```css interactive-example-choice
border-image-width: 15px 40px;
```

```css interactive-example-choice
border-image-width: 2.6rem;
```

```css interactive-example-choice
border-image-width: 20% 8%;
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

## Syntax

```css
/* Keyword value */
border-image-width: auto;

/* <length> value */
border-image-width: 1rem;

/* <percentage> value */
border-image-width: 25%;

/* <number> value */
border-image-width: 3;

/* top and bottom | left and right */
border-image-width: 2em 3em;

/* top | left and right | bottom */
border-image-width: 5% 15% 10%;

/* top | right | bottom | left */
border-image-width: 5% 2em 10% auto;

/* Global values */
border-image-width: inherit;
border-image-width: initial;
border-image-width: revert;
border-image-width: revert-layer;
border-image-width: unset;
```

The `border-image-width` property may be specified using one, two, three, or four values chosen from the list of values below.

- When **one** value is specified, it applies the same width to **all four sides**.
- When **two** values are specified, the first width applies to the **top and bottom**, the second to the **left and right**.
- When **three** values are specified, the first width applies to the **top**, the second to the **left and right**, the third to the **bottom**.
- When **four** values are specified, the widths apply to the **top**, **right**, **bottom**, and **left** in that order (clockwise).

### Values

- `<length-percentage>`
  - : The width of the border, specified as a [&lt;length&gt;](Web-CSS-Reference-Values-length--3aea6e399e.md) or a [&lt;percentage&gt;](Web-CSS-Reference-Values-percentage--0da59b43b6.md). Percentages are relative to the _width_ of the border image area for horizontal offsets and the _height_ of the border image area for vertical offsets. Must not be negative.
- `<number>`
  - : The width of the border, specified as a multiple of the corresponding [border-width](Web-CSS-Reference-Properties-border-width--de7e6a6114.md). Must not be negative.
- `auto`
  - : The width of the border is made equal to the intrinsic width or height (whichever is applicable) of the corresponding [border-image-slice](Web-CSS-Reference-Properties-border-image-slice--81ab40657b.md). If the image does not have the required intrinsic dimension, the corresponding `border-width` is used instead.

## Formal definition

[MDN CSSInfo](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/border-image-width)

## Formal syntax

[MDN csssyntax](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/border-image-width)

## Examples

### Tiling a border image

This example creates a border image using the following ".png" file, which is 90 by 90 pixels:

[Source image: Square image containing eight circles. The circles in each corner are light purple. The four side circles are blue. The area in the middle, where a ninth circle could fit, is blank.](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/border-image-width/border.png)

Thus, each circle in the source image is 30 by 30 pixels.

#### HTML

```html
<p>
  Lorem ipsum dolor sit amet, consetetur sadipscing elitr, sed diam nonumy
  eirmod tempor invidunt ut labore et dolore magna aliquyam erat, sed diam
  voluptua. At vero eos et accusam et justo duo dolores et ea rebum. Stet clita
  kasd gubergren, no sea takimata sanctus est Lorem ipsum dolor sit amet.
</p>
```

#### CSS

```css
p {
  border: 20px solid;
  border-image: url("border.png") 30 round;
  border-image-width: 16px;
  padding: 40px;
}
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/border-image-width)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/border-image-width)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/border-image-width)

## See also

- [Backgrounds and borders](Web-CSS-Guides-Backgrounds_and_borders--4e4f6dd022.md)
- [Learn CSS: Backgrounds and borders](../learn_web_development/Learn_web_development-Core-Styling_basics-Backgrounds_and_borders--44e76ae51d.md)
- [Border images in CSS: A key focus area for Interop 2023](https://developer.mozilla.org/en-US/blog/border-images-interop-2023/) on MDN blog (2023)
