---
title: MDN — `radial-gradient()` CSS function
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/gradient/radial-gradient
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: e8cd6b8a319f0ffe6c44c3931d21370da0f5cd66d44eb48ca70f7be0d286c77d
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 999
---

# MDN — `radial-gradient()` CSS function

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Color wheel](../glossary/Glossary-Color_wheel--2ceebbc750.md) · [CSS: Cascading Style Sheets](Web-CSS--2f6ea8623d.md) · [Using CSS gradients](Web-CSS-Guides-Images-Using_gradients--8aabec735f.md) · [`background-color` CSS property](Web-CSS-Reference-Properties-background-color--6a508a7d92.md) · [`background-position` CSS property](Web-CSS-Reference-Properties-background-position--996f99cb33.md) · [`position` CSS property](Web-CSS-Reference-Properties-position--eb23718820.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/gradient/radial-gradient) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/values/gradient/radial-gradient/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/values/gradient/radial-gradient/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-function`
- browser-compat: `css.types.gradient.radial-gradient`

## Reference text

The **`radial-gradient()`** [CSS](Web-CSS--2f6ea8623d.md) [function](Web-CSS-Reference-Values-Functions--3a99218b28.md) creates an image consisting of a progressive transition between two or more colors that radiate from an origin. Its shape may be a circle or an ellipse. The function's result is an object of the [gradient](Web-CSS-Reference-Values-gradient--e8134947df.md) data type, which is a special kind of [image](https://developer.mozilla.org/en-US/docs/Web/CSS/image).

[MDN InteractiveExample — CSS Demo: radial-gradient()](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/gradient/radial-gradient)

```css interactive-example-choice
background: radial-gradient(#e66465, #9198e5);
```

```css interactive-example-choice
background: radial-gradient(closest-side, #3f87a6, #ebf8e1, #f69d3c);
```

```css interactive-example-choice
background: radial-gradient(
  circle at 100%,
  #333333,
  #333333 50%,
  #eeeeee 75%,
  #333333 75%
);
```

```css interactive-example-choice
background:
  radial-gradient(ellipse at top, #e66465, transparent),
  radial-gradient(ellipse at bottom, #4d9f0c, transparent);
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
radial-gradient(red)

/* A gradient at the center of its container,
   starting red, changing to blue, and finishing green */
radial-gradient(circle at center, red 0, blue, green 100%)

/* hsl color space with longer hue interpolation */
radial-gradient(circle at center in hsl longer hue, red 0, blue, green 100%)
```

A radial gradient is specified by indicating the center of the gradient (where the 0% ellipse will be) and the size and shape of the _ending shape_ (the 100% ellipse).

### Values

- [&lt;position&gt;](Web-CSS-Reference-Properties-position--eb23718820.md)
  - : The position of the gradient, interpreted in the same way as [background-position](Web-CSS-Reference-Properties-background-position--996f99cb33.md) or [transform-origin](Web-CSS-Reference-Properties-transform-origin--61efa842a8.md). If unspecified, it defaults to `center`.
- `<ending-shape>`
  - : The gradient's ending-shape. The value can be `circle` (meaning that the gradient's shape is a circle with a constant radius) or `ellipse` (meaning that the shape is an axis-aligned ellipse). If unspecified, it defaults to `ellipse`.
- `<size>`
  - : Determines the size of the gradient's ending shape. If omitted it defaults to farthest-corner. It can be given explicitly or by keyword. For the purpose of the keyword definitions, consider the gradient box edges as extending infinitely in both directions, rather than being finite line segments.

    Both circle and ellipse gradients accept the following keywords for their `<size>`:

    | Keyword           | Description                                                                                                                                                                     |
    | ----------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
    | `closest-side`    | The gradient's ending shape meets the side of the box closest to its center (for circles) or meets both the vertical and horizontal sides closest to the center (for ellipses). |
    | `closest-corner`  | The gradient's ending shape is sized so that it exactly meets the closest corner of the box from its center.                                                                    |
    | `farthest-side`   | Similar to `closest-side`, except the ending shape is sized to meet the side of the box farthest from its center (or vertical and horizontal sides).                            |
    | `farthest-corner` | The default value, the gradient's ending shape is sized so that it exactly meets the farthest corner of the box from its center.                                                |

    If `<ending-shape>` is specified as `circle`, the size may be given explicitly as a [length](Web-CSS-Reference-Values-length--3aea6e399e.md), which provides an explicit circle radius. Negative values are invalid.

    If `<ending-shape>` is specified as `ellipse`, the size may be given as a [length-percentage](https://developer.mozilla.org/en-US/docs/Web/CSS/length-percentage) with two values to provide an explicit ellipse size. The first value represents the horizontal radius and the second is the vertical radius. Percentage values are relative to the corresponding dimension of the gradient box. Negative values are invalid.

    When the `<ending-shape>` keyword is omitted, the gradient shape is determined by the size given. One `<length>` value provides a circle, while two values in `<length-percentage>` units provide an ellipse. A single `<percentage>` value is not valid.

- `<linear-color-stop>`
  - : A color-stop's [&lt;color&gt;](https://developer.mozilla.org/en-US/docs/Web/CSS/color) value, followed by one or two optional stop positions (either a [&lt;percentage&gt;](Web-CSS-Reference-Values-percentage--0da59b43b6.md) or a [&lt;length&gt;](Web-CSS-Reference-Values-length--3aea6e399e.md) along the gradient's axis). A percentage of `0%`, or a length of `0`, represents the center of the gradient; the value `100%` represents the intersection of the ending shape with the virtual gradient ray. Percentage values in between are linearly positioned on the gradient ray. Including two stop positions is equivalent to declaring two color stops with the same color at the two positions.
- `<color-hint>`
  - : The color-hint is an interpolation hint defining how the gradient progresses between adjacent color stops. The length defines at which point between two color stops the gradient color should reach the midpoint of the color transition. If omitted, the midpoint of the color transition is the midpoint between two color stops.

## Description

As with any gradient, a radial gradient has [no intrinsic dimensions](Web-CSS-Reference-Values-image--3560b1b59b.md); i.e., it has no natural or preferred size, nor a preferred ratio. Its concrete size will match the size of the element it applies to.

To create a radial gradient that repeats so as to fill its container, use the [repeating-radial-gradient()](Web-CSS-Reference-Values-gradient-repeating-radial-gradient--fe54c7ab70.md) function instead.

Because `<gradient>`s belong to the `<image>` data type, they can only be used where `<image>`s can be used. For this reason, `radial-gradient()` won't work on [background-color](Web-CSS-Reference-Properties-background-color--6a508a7d92.md) and other properties that use the [&lt;color&gt;](https://developer.mozilla.org/en-US/docs/Web/CSS/color) data type.

### Composition of a radial gradient

[Source image: Graph explaining radial gradients: the virtual radiant ray is horizontal starting from the midpoint. The elliptical gradient, and therefore the ending shape, has the same aspect ratio as the box upon which it is declared.](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/gradient/radial-gradient/radial_gradient.png)

A radial gradient is defined by a _center point_, an _ending shape_, and two or more _color-stop points_.

To create a smooth gradient, the `radial-gradient()` function draws a series of concentric shapes radiating out from the center to the _ending shape_ (and potentially beyond). The ending shape may be either a circle or an ellipse.

Color-stop points are positioned on a _virtual gradient ray_ that extends horizontally from the center towards the right. Percentage-based color-stop positions are relative to the intersection between the ending shape and this gradient ray, which represents `100%`. Each shape is a single color determined by the color on the gradient ray it intersects.

## Formal syntax

[MDN csssyntax](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/gradient/radial-gradient)

## Examples

### Basic gradient

```html hidden
<div class="radial-gradient"></div>
```

```css hidden
.radial-gradient {
  width: 240px;
  height: 120px;
}
```

```css
.radial-gradient {
  background-image: radial-gradient(cyan 0%, transparent 20%, salmon 40%);
}
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/gradient/radial-gradient)

### Non-centered gradient

```html hidden
<div class="radial-gradient"></div>
```

```css hidden
.radial-gradient {
  width: 240px;
  height: 120px;
}
```

```css
.radial-gradient {
  background-image: radial-gradient(
    farthest-corner at 40px 40px,
    #ff3355 0%,
    #4433ee 100%
  );
}
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/gradient/radial-gradient)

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

In this example for interpolation, [hsl](Web-CSS-Reference-Values-color_value-hsl--83fe495589.md) color system is being used and [hue](Web-CSS-Reference-Values-hue--ef87b32ae2.md) is being interpolated.

```css
.shorter {
  background-image: radial-gradient(
    circle at center in hsl shorter hue,
    red,
    blue
  );
}

.longer {
  background-image: radial-gradient(
    circle at center in hsl longer hue,
    red,
    blue
  );
}
```

The box on the left uses [shorter interpolation](Web-CSS-Reference-Values-hue-interpolation-method--d83b1781e1.md), meaning the color goes straight from red to blue using the shorter arc on [color wheel](../glossary/Glossary-Color_wheel--2ceebbc750.md). The box on the right uses [longer interpolation](Web-CSS-Reference-Values-hue-interpolation-method--d83b1781e1.md), meaning the color goes from red to blue using the longer arc, traversing through greens, yellows, and oranges.

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/gradient/radial-gradient)

### More radial-gradient examples

Please see [Using CSS gradients](Web-CSS-Guides-Images-Using_gradients--8aabec735f.md) for more examples.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/gradient/radial-gradient)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/gradient/radial-gradient)

## See also

- [Using CSS gradients](Web-CSS-Guides-Images-Using_gradients--8aabec735f.md)
- Other gradient functions: [repeating-radial-gradient()](Web-CSS-Reference-Values-gradient-repeating-radial-gradient--fe54c7ab70.md), [linear-gradient()](Web-CSS-Reference-Values-gradient-linear-gradient--2618c5cd59.md), [repeating-linear-gradient()](Web-CSS-Reference-Values-gradient-repeating-linear-gradient--de87d63bc7.md), [conic-gradient()](Web-CSS-Reference-Values-gradient-conic-gradient--45c4b20f8d.md), [repeating-conic-gradient()](Web-CSS-Reference-Values-gradient-repeating-conic-gradient--2319197a75.md)
- [hue-interpolation-method](Web-CSS-Reference-Values-hue-interpolation-method--d83b1781e1.md)
- [color-interpolation-method](Web-CSS-Reference-Values-color-interpolation-method--09d4da12bb.md)
- [image](https://developer.mozilla.org/en-US/docs/Web/CSS/image)
- [image()](Web-CSS-Reference-Values-image-image--1ede4ac113.md)
- [element()](Web-CSS-Reference-Values-element--e256d932b9.md)
- [image-set()](Web-CSS-Reference-Values-image-image-set--14c423eecc.md)
- [cross-fade()](Web-CSS-Reference-Values-cross-fade--5da987d3ce.md)
