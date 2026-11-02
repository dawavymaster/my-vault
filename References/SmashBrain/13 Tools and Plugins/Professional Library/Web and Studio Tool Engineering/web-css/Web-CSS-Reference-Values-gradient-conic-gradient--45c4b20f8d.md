---
title: MDN — `conic-gradient()` CSS function
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/gradient/conic-gradient
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: c1d43b6b91971c1cac4feb50adbdf66fc3072be990e7a8696e7b9f99df8dd429
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 1440
---

# MDN — `conic-gradient()` CSS function

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Color wheel](../glossary/Glossary-Color_wheel--2ceebbc750.md) · [Interpolation](../glossary/Glossary-Interpolation--ea50b2bff0.md) · [Perceivable](../web-accessibility/Web-Accessibility-Guides-Understanding_WCAG-Perceivable--7bc9c3c97e.md) · [CSS: Cascading Style Sheets](Web-CSS--2f6ea8623d.md) · [Using CSS gradients](Web-CSS-Guides-Images-Using_gradients--8aabec735f.md) · [`background-color` CSS property](Web-CSS-Reference-Properties-background-color--6a508a7d92.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/gradient/conic-gradient) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/values/gradient/conic-gradient/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/values/gradient/conic-gradient/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-function`
- browser-compat: `css.types.gradient.conic-gradient`

## Reference text

The **`conic-gradient()`** [CSS](Web-CSS--2f6ea8623d.md) [function](Web-CSS-Reference-Values-Functions--3a99218b28.md) creates an image consisting of a gradient with color transitions rotated around a center point (rather than radiating from the center). Example conic gradients include pie charts and [color wheels](https://developer.mozilla.org/en-US/docs/Glossary/color%20wheel). The result of the `conic-gradient()` function is an object of the [gradient](Web-CSS-Reference-Values-gradient--e8134947df.md) data type, which is a special kind of [image](https://developer.mozilla.org/en-US/docs/Web/CSS/image).

[MDN InteractiveExample — CSS Demo: conic-gradient()](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/gradient/conic-gradient)

```css interactive-example-choice
background: conic-gradient(red, orange, yellow, green, blue);
```

```css interactive-example-choice
background: conic-gradient(
  from 0.25turn at 50% 30%,
  #f69d3c,
  10deg,
  #3f87a6,
  350deg,
  #ebf8e1
);
```

```css interactive-example-choice
background: conic-gradient(from 3.1416rad at 10% 50%, #e66465, #9198e5);
```

```css interactive-example-choice
background: conic-gradient(
  red 6deg,
  orange 6deg 18deg,
  yellow 18deg 45deg,
  green 45deg 110deg,
  blue 110deg 200deg,
  purple 200deg
);
```

```html interactive-example
<section class="display-block" id="default-example">
  <div id="example-element"></div>
</section>
```

```css interactive-example
#example-element {
  min-height: 100%;
}
```

## Syntax

```css
/* A gradient with a single color of red */
conic-gradient(red)

/* A conic gradient rotated 45 degrees,
   starting blue and finishing red */
conic-gradient(from 45deg, blue, red)

/* A bluish purple box: the gradient goes from blue to red,
   but only the bottom right quadrant is visible, as the
   center of the conic gradient is at the top left corner */
conic-gradient(from 90deg at 0 0, blue, red)

/* Interpolation in polar color space
  with longer hue interpolation method */
conic-gradient(in hsl longer hue, red, blue, green, red)
```

### Values

- [angle](Web-CSS-Reference-Values-angle--351b81e429.md)
  - : Preceded by the `from` keyterm, and taking an angle as its value, defines the gradient rotation in clockwise direction.
- `<position>`
  - : Using the same length, order, and keyterm values as the [background-position](Web-CSS-Reference-Properties-background-position--996f99cb33.md) property, the `position` value defines center of the gradient. If not specified, the value used for `position` by default is `center`, meaning the gradient will be centered.
- `<angular-color-stop>`
  - : A color-stop's [&lt;color&gt;](https://developer.mozilla.org/en-US/docs/Web/CSS/color) value, followed by one or two optional stop positions, (an [angle](Web-CSS-Reference-Values-angle--351b81e429.md) along the gradient's circumference axis).
- `<color-hint>`
  - : An [interpolation](../glossary/Glossary-Interpolation--ea50b2bff0.md) hint defining how the gradient progresses between adjacent color stops. The length defines at which point between two color stops the gradient color should reach the midpoint of the color transition. If omitted, the midpoint of the color transition is the midpoint between two color stops.

> [!NOTE]
> Rendering of color stops in conic gradients follows the same rules as [color stops in linear gradients](Web-CSS-Reference-Values-gradient-linear-gradient--2618c5cd59.md).

## Description

As with any gradient, a conic gradient has [no intrinsic dimensions](Web-CSS-Reference-Values-image--3560b1b59b.md); i.e., it has no natural or preferred size, nor a preferred ratio. Its concrete size will match the size of the element it applies to, or the size of the `<image>` if it is set to something other than the element size.

To create a conic gradient that repeats so as to fill a 360 degree rotation, use the [repeating-conic-gradient()](Web-CSS-Reference-Values-gradient-repeating-conic-gradient--2319197a75.md) function instead.

Because `<gradient>`s belong to the `<image>` data type, they can only be used where `<image>`s can be used. For this reason, `conic-gradient()` won't work on [background-color](Web-CSS-Reference-Properties-background-color--6a508a7d92.md) and other properties that use the [&lt;color&gt;](https://developer.mozilla.org/en-US/docs/Web/CSS/color) data type.

> [!NOTE]
> Why is it called a "conic" gradient? If the color stops are much lighter on one side than the other, it can look like a cone from above.

### Composition of a conic gradient

The conic-gradient syntax is similar to the radial-gradient syntax, but the color-stops are placed around a gradient arc, the circumference of a circle, rather than on the gradient line emerging from the center of the gradient. With conic gradients, the colors transition as if spun around the center of a circle, starting at the top and going clockwise. In a radial gradient, the colors transition from the center of an ellipse, outward, in all directions.

[Source image: color stops along the circumference of a conic gradient and the axis of a radial gradient.](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/gradient/conic-gradient/screenshot_2018-11-29_21.09.19.png)

A conic gradient is specified by indicating a rotation angle, the center of the gradient, and then specifying a list of color-stops. Unlike linear and radial gradients, whose color-stops are placed by specifying a [length](Web-CSS-Reference-Values-length--3aea6e399e.md), the color-stops of a conic gradient are specified with an [angle](Web-CSS-Reference-Values-angle--351b81e429.md). Units include `deg` for degrees, `grad` for gradians, `rad` for radians, and `turn` for turns. There are 360 degrees, 400 gradians, 2π radians, and 1 turn in a circle. Browsers supporting conic gradients also accept percent values, with 100% equaling 360 degrees, but this is not in the specification.

Similar to radial gradients, the conic gradient syntax provides for positioning the center of the gradient anywhere within, or even outside, the image. The values for the position are similar to the syntax for 2-value background-position.

The gradient arc is the circumference of the gradient. The _starting point_ of the gradient or arc is north, or 12:00pm. The gradient is then rotated by the _from_ angle. The colors of the gradient are determined by the angled color stops, their starting points, ending points, and, in between, and optional angled color-stop points. The transitions between colors can be altered with color hints between adjacent colors' color stops.

#### Customizing gradients

By adding more angled color-stop points on the gradient arc, you can create a highly customized transition between multiple colors. A color-stop's position can be explicitly defined by using an [angle](Web-CSS-Reference-Values-angle--351b81e429.md). If you don't specify the location of a color stop, it is placed halfway between the one that precedes it and the one that follows it. If you don't specify an angle for the first or last color stop, their values are 0deg and 360deg respectively. The following two gradients are equivalent:

```css
conic-gradient(red, orange, yellow, green, blue);
conic-gradient(red 0deg, orange 90deg, yellow 180deg, green 270deg, blue 360deg);
```

By default, colors transition smoothly from the color at one color stop to the color at the subsequent color stop, with the midpoint between the colors being the half way point between the color transition. You can move this color transition midpoint to any point between two color stops by adding a color hint, indicating where the middle of the color transition should be. The following is solid red from the start to the 10% mark, transitions from red to blue over 80% of the turn, with the final 10% being solid blue. The midpoint of the red to blue gradient change, however, is at the 20% mark rather than the 50% mark as would have happened without the 80grad, or 20%, color hint.

```css
conic-gradient(red 40grad, 80grad, blue 360grad);
```

If two or more color stops are at the same location, the transition will be a hard line between the first and last colors declared at that location. To use conic gradients to create pie charts — which is NOT the correct way to create pie charts as background images are not accessible — use hard color stops, where the color stop angles for two adjacent color stops are the same. The easiest way to do this is to use multiple position colors stops. The following two declarations are equivalent:

```css
conic-gradient(white 0.09turn, #bbbbbb 0.09turn, #bbbbbb 0.27turn, #666666 0.27turn, #666666 0.54turn, black 0.54turn);
conic-gradient(white 0turn 0.09turn, #bbbbbb 0.09turn 0.27turn, #666666 0.27turn 0.54turn, black 0.54turn 1turn);
```

Color stops should be listed in ascending order. Subsequent color stops of lower value will override the value of the previous color stop creating a hard transition. The following changes from red to yellow at the 30% mark, and then transitions from yellow to blue over 35% of the gradient:

```css
conic-gradient(red .8rad, yellow .6rad, blue 1.3rad);
```

There are other effects you can create with conic gradients. Oddly, a checkerboard is one of them. By creating quadrants with an upper left and lower right white quadrant and lower left and upper right black quadrants, then repeating the gradient 16 times (four times across and four times down) you can make a checkerboard.

```css
conic-gradient(white 90deg, black 0.25turn 0.5turn, white calc(pi * 1rad) calc(pi * 1.5rad), black 300grad);
background-size: 25% 25%;
```

And, yes, you can mix and match different angle units, but don't. The above is hard to read.

## Formal syntax

[MDN csssyntax](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/gradient/conic-gradient)

## Accessibility

Browsers do not provide any special information on background images to assistive technology. This is important primarily for screen readers, as a screen reader will not announce its presence and therefore convey nothing to its users. While it is possible to create pie charts, checkerboards, and other effects with conic gradients, CSS images provide no native way to assign alternative text, and therefore the image represented by the conic gradient will not be accessible to screen reader users. If the image contains information critical to understanding the page's overall purpose, it is better to describe it semantically in the document.

- [MDN Understanding WCAG, Guideline 1.1 explanations](../web-accessibility/Web-Accessibility-Guides-Understanding_WCAG-Perceivable--7bc9c3c97e.md)
- [Understanding Success Criterion 1.1.1 | W3C Understanding WCAG 2.0](https://www.w3.org/TR/UNDERSTANDING-WCAG20/text-equiv-all.html)

## Examples

### Gradient at 40-degrees

```css hidden
div {
  width: 100px;
  height: 100px;
}
```

```html hidden
<div></div>
```

```css
div {
  background-image: conic-gradient(from 40deg, white, black);
}
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/gradient/conic-gradient)

### Off-centered gradient

```css hidden
div {
  width: 100px;
  height: 100px;
}
```

```html hidden
<div></div>
```

```css
div {
  background: conic-gradient(from 0deg at 0% 25%, blue, green, yellow 180deg);
}
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/gradient/conic-gradient)

### Gradient pie-chart

This example uses multi-position color stops, with adjacent colors having the same color stop value, creating a striped effect.

```css hidden
div {
  width: 100px;
  height: 100px;
}
```

```html hidden
<div></div>
```

```css
div {
  background: conic-gradient(red 36deg, orange 36deg 170deg, yellow 170deg);
  border-radius: 50%;
}
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/gradient/conic-gradient)

### Checkerboard

```css hidden
div {
  width: 100px;
  height: 100px;
}
```

```html hidden
<div></div>
```

```css
div {
  background: conic-gradient(
      white 0.25turn,
      black 0.25turn 0.5turn,
      white 0.5turn 0.75turn,
      black 0.75turn
    )
    top left / 25% 25% repeat;
  border: 1px solid;
}
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/gradient/conic-gradient)

### Interpolating with hue

```html hidden
<div class="shorter"></div>
<div class="longer"></div>
```

```css hidden
div {
  display: inline-block;
  margin-top: 1rem;
  width: 45vw;
  height: 80vh;
}

.shorter::before {
  content: "shorter hue";
  display: block;
  margin-top: -1rem;
}

.longer::before {
  content: "longer hue";
  display: block;
  margin-top: -1rem;
}
```

In this example for interpolation [hsl](Web-CSS-Reference-Values-color_value-hsl--83fe495589.md) color system is being used and [hue](Web-CSS-Reference-Values-hue--ef87b32ae2.md) is being interpolated.

```css
.shorter {
  background-image: conic-gradient(in hsl shorter hue, red, blue);
}

.longer {
  background-image: conic-gradient(in hsl longer hue, red, blue);
}
```

The box on the left uses [shorter interpolation](Web-CSS-Reference-Values-hue-interpolation-method--d83b1781e1.md), meaning color goes straight from red to blue using the shorter arc on the [color wheel](../glossary/Glossary-Color_wheel--2ceebbc750.md). The box on the right uses [longer interpolation](Web-CSS-Reference-Values-hue-interpolation-method--d83b1781e1.md), meaning the color goes from red to blue using the longer arc, traversing through greens, yellows, and oranges.

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/gradient/conic-gradient)

### Color Wheel

```html hidden
<div></div>
```

```css hidden
div {
  width: 100px;
  height: 100px;
  border-radius: 50px;
}
```

```css
div {
  background-image: conic-gradient(
    in hsl longer hue,
    hsl(360 100% 50%),
    hsl(0 100% 50%)
  );
}
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/gradient/conic-gradient)

### More conic-gradient examples

Please see [Using CSS gradients](Web-CSS-Guides-Images-Using_gradients--8aabec735f.md) for more examples.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/gradient/conic-gradient)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/gradient/conic-gradient)

## See also

- [Using CSS gradients](Web-CSS-Guides-Images-Using_gradients--8aabec735f.md)
- Other gradient functions: [repeating-conic-gradient()](Web-CSS-Reference-Values-gradient-repeating-conic-gradient--2319197a75.md), [linear-gradient()](Web-CSS-Reference-Values-gradient-linear-gradient--2618c5cd59.md), [repeating-linear-gradient()](Web-CSS-Reference-Values-gradient-repeating-linear-gradient--de87d63bc7.md), [radial-gradient()](Web-CSS-Reference-Values-gradient-radial-gradient--a004b97013.md), [repeating-radial-gradient()](Web-CSS-Reference-Values-gradient-repeating-radial-gradient--fe54c7ab70.md)
- [hue-interpolation-method](Web-CSS-Reference-Values-hue-interpolation-method--d83b1781e1.md)
- [color-interpolation-method](Web-CSS-Reference-Values-color-interpolation-method--09d4da12bb.md)
- [image](https://developer.mozilla.org/en-US/docs/Web/CSS/image)
- [image()](Web-CSS-Reference-Values-image-image--1ede4ac113.md)
- [element()](Web-CSS-Reference-Values-element--e256d932b9.md)
- [image-set()](Web-CSS-Reference-Values-image-image-set--14c423eecc.md)
- [cross-fade()](Web-CSS-Reference-Values-cross-fade--5da987d3ce.md)
