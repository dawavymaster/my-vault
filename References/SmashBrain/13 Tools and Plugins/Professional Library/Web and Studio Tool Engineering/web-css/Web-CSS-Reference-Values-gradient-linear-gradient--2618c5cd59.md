---
title: MDN — `linear-gradient()` CSS function
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/gradient/linear-gradient
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: b8fa5d7b860dded44652f93154f8074564ab6935eb373ad53f4d6684f03be278
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 1135
---

# MDN — `linear-gradient()` CSS function

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Color wheel](../glossary/Glossary-Color_wheel--2ceebbc750.md) · [Interpolation](../glossary/Glossary-Interpolation--ea50b2bff0.md) · [CSS: Cascading Style Sheets](Web-CSS--2f6ea8623d.md) · [CSS images](Web-CSS-Guides-Images--ab59b643d3.md) · [Using CSS gradients](Web-CSS-Guides-Images-Using_gradients--8aabec735f.md) · [`background-color` CSS property](Web-CSS-Reference-Properties-background-color--6a508a7d92.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/gradient/linear-gradient) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/values/gradient/linear-gradient/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/values/gradient/linear-gradient/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-function`
- browser-compat: `css.types.gradient.linear-gradient`

## Reference text

The **`linear-gradient()`** [CSS](Web-CSS--2f6ea8623d.md) [function](Web-CSS-Reference-Values-Functions--3a99218b28.md) creates an image consisting of a progressive transition between two or more colors along a straight line. Its result is an object of the [gradient](Web-CSS-Reference-Values-gradient--e8134947df.md) data type, which is a special kind of [image](https://developer.mozilla.org/en-US/docs/Web/CSS/image).

[MDN InteractiveExample — CSS Demo: linear-gradient()](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/gradient/linear-gradient)

```css interactive-example-choice
background: linear-gradient(#e66465, #9198e5);
```

```css interactive-example-choice
background: linear-gradient(0.25turn, #3f87a6, #ebf8e1, #f69d3c);
```

```css interactive-example-choice
background: linear-gradient(
  to left,
  #333333,
  #333333 50%,
  #eeeeee 75%,
  #333333 75%
);
```

```css interactive-example-choice
background:
  linear-gradient(217deg, rgb(255 0 0 / 0.8), transparent 70.71%),
  linear-gradient(127deg, rgb(0 255 0 / 0.8), transparent 70.71%),
  linear-gradient(336deg, rgb(0 0 255 / 0.8), transparent 70.71%);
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
linear-gradient(red)

/* A gradient tilted 45 degrees,
   starting blue and finishing red */
linear-gradient(45deg, blue, red)

/* A gradient going from the bottom right to the top left corner,
   starting blue and finishing red */
linear-gradient(to left top, blue, red)

/* Interpolation in rectangular color space */
linear-gradient(in oklab, blue, red)

/* Interpolation in polar color space */
linear-gradient(in hsl, blue, red)

/* Interpolation in polar color space
  with longer hue interpolation method */
linear-gradient(in hsl longer hue, blue, red)

/* Color stop: A gradient going from the bottom to top,
   starting blue, turning green at 40% of its length,
   and finishing red */
linear-gradient(0deg, blue, green 40%, red)

/* Color hint: A gradient going from the left to right,
   starting red, getting to the midpoint color
   10% of the way across the length of the gradient,
   taking the rest of the 90% of the length to change to blue */
linear-gradient(.25turn, red, 10%, blue)

/* Multi-position color stop: A gradient tilted 45 degrees,
   with a red bottom-left half and a blue top-right half,
   with a hard line where the gradient changes from red to blue */
linear-gradient(45deg, red 0 50%, blue 50% 100%)
```

### Values

- `<side-or-corner>`
  - : The position of the gradient line's starting point. If specified, it consists of the word `to` and up to two keywords: one indicates the horizontal side (`left` or `right`), and the other the vertical side (`top` or `bottom`). The order of the side keywords does not matter. If unspecified, it defaults to `to bottom`.

    The values `to top`, `to bottom`, `to left`, and `to right` are equivalent to the angles `0deg`, `180deg`, `270deg`, and `90deg`, respectively. The other values are translated into an angle.

- [angle](Web-CSS-Reference-Values-angle--351b81e429.md)
  - : The gradient line's angle of direction. A value of `0deg` is equivalent to `to top`; increasing values rotate clockwise from there.
- `<linear-color-stop>`
  - : A color-stop's [&lt;color&gt;](https://developer.mozilla.org/en-US/docs/Web/CSS/color) value, followed by one or two optional stop positions, (each being either a [&lt;percentage&gt;](Web-CSS-Reference-Values-percentage--0da59b43b6.md) or a [&lt;length&gt;](Web-CSS-Reference-Values-length--3aea6e399e.md) along the gradient's axis).
- `<color-hint>`
  - : An [interpolation](../glossary/Glossary-Interpolation--ea50b2bff0.md) hint defining how the gradient progresses between adjacent color stops. The length defines at which point between two color stops the gradient color should reach the midpoint of the color transition. If omitted, the midpoint of the color transition is the midpoint between two color stops.

> [!NOTE]
> Rendering of [color stops in CSS gradients](#composition_of_a_linear_gradient) follows the same rules as color stops in [SVG gradients](../web-svg/Web-SVG-Tutorials-SVG_from_scratch-Gradients--81b0b06e9d.md).

## Description

As with any gradient, a linear gradient has [no intrinsic dimensions](Web-CSS-Reference-Values-image--3560b1b59b.md); i.e., it has no natural or preferred size, nor a preferred ratio. Its concrete size will match the size of the element it applies to.

To create a linear gradient that repeats to fill its container, use the [repeating-linear-gradient()](Web-CSS-Reference-Values-gradient-repeating-linear-gradient--de87d63bc7.md) function instead.

Because `<gradient>`s belong to the `<image>` data type, they can only be used where [image](https://developer.mozilla.org/en-US/docs/Web/CSS/image)s can be used. For this reason, `linear-gradient()` won't work on [background-color](Web-CSS-Reference-Properties-background-color--6a508a7d92.md) and other properties that use the [&lt;color&gt;](https://developer.mozilla.org/en-US/docs/Web/CSS/color) data type.

### Composition of a linear gradient

A linear gradient is defined by an axis—the _gradient line_—and two or more _color-stop points_. Each point on the axis is a distinct color; to create a smooth gradient, the `linear-gradient()` function draws a series of colored lines perpendicular to the gradient line, each one matching the color of the point where it intersects the gradient line.

[Source image: linear-gradient.png](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/gradient/linear-gradient/linear-gradient.png)

The gradient line is defined by the center of the box containing the gradient image and by an angle. The colors of the gradient are determined by two or more points: the starting point, the ending point, and, in between, optional color-stop points.

The _starting point_ is the location on the gradient line where the first color begins. The _ending point_ is the point where the last color ends. Each of these two points is defined by the intersection of the gradient line with a perpendicular line passing from the box corner which is in the same quadrant. The ending point can be understood as the symmetrical point of the starting point. These somewhat complex definitions lead to an interesting effect sometimes called _magic corners_: the corners nearest to the starting and ending points have the same color as their respective starting or ending points.

#### Customizing Gradients

By adding more color-stop points on the gradient line, you can create a highly customized transition between multiple colors. A color-stop's position can be explicitly defined by using a [&lt;length&gt;](Web-CSS-Reference-Values-length--3aea6e399e.md) or a [&lt;percentage&gt;](Web-CSS-Reference-Values-percentage--0da59b43b6.md). If you don't specify the location of a color, it is placed halfway between the one that precedes it and the one that follows it. The following two gradients are equivalent.

```css
linear-gradient(red, orange, yellow, green, blue);
linear-gradient(red 0%, orange 25%, yellow 50%, green 75%, blue 100%);
```

By default, colors transition smoothly from the color at one color-stop to the color at the subsequent color-stop, with the midpoint between the colors being the halfway point between the color transition. You can move this midpoint to any position between two color-stops by adding an unlabeled % color hint between the two colors to indicate where the middle of the color transition should be. The following example is solid red from the start to the 10% mark and solid blue from 90% to the end. Between 10% and 90% the color transitions from red to blue, however, the midpoint of the transition is at the 30% mark rather than 50% as would have happened without the 30% color hint.

```css
linear-gradient(red 10%, 30%, blue 90%);
```

If two or more color-stops are at the same location, the transition will be a hard line between the first and last colors declared at that location.

Color-stops should be listed in ascending order. Subsequent color-stops of lower value will override the value of the previous color-stop creating a hard transition. The following changes from red to yellow at the 40% mark, and then transitions from yellow to blue over 25% of the gradient:

```css
linear-gradient(red 40%, yellow 30%, blue 65%);
```

Multi-position color-stops are allowed. A color can be declared as two adjacent color-stops by including both positions in the CSS declaration. The following three gradients are equivalent:

```css
linear-gradient(red 0%, orange 10%, orange 30%, yellow 50%, yellow 70%, green 90%, green 100%);
linear-gradient(red, orange 10% 30%, yellow 50% 70%, green 90%);
linear-gradient(red 0%, orange 10% 30%, yellow 50% 70%, green 90% 100%);
```

By default, if there is no color with a `0%` stop, the first color declared will be at that point. Similarly, the last color will continue to the `100%` mark, or be at the `100%` mark if no length has been declared on that last stop.

## Formal syntax

[MDN csssyntax](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/gradient/linear-gradient)

## Examples

### Gradient at a 45-degree angle

```css hidden
body {
  width: 100vw;
  height: 100vh;
}
```

```css
body {
  background: linear-gradient(45deg, red, blue);
}
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/gradient/linear-gradient)

### Gradient that starts at 60% of the gradient line

```css hidden
body {
  width: 100vw;
  height: 100vh;
}
```

```css
body {
  background: linear-gradient(135deg, orange 60%, cyan);
}
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/gradient/linear-gradient)

### Interpolation in rectangular color space

```css hidden
body {
  width: 100vw;
  height: 100vh;
}
```

```css
body {
  background: linear-gradient(90deg in oklab, blue, red);
}
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/gradient/linear-gradient)

### Interpolating with hue

```html hidden
<div class="shorter">shorter hue</div>
<div class="longer">longer hue</div>
```

```css hidden
div {
  height: 50vh;
  color: white;
  font-weight: bolder;
}
```

In this example for interpolation, [hsl](Web-CSS-Reference-Values-color_value-hsl--83fe495589.md) color system is being used and [hue](Web-CSS-Reference-Values-hue--ef87b32ae2.md) is being interpolated.

```css
.shorter {
  background: linear-gradient(90deg in hsl shorter hue, red, blue);
}

.longer {
  background: linear-gradient(90deg in hsl longer hue, red, blue);
}
```

The box on the top uses [shorter interpolation](Web-CSS-Reference-Values-hue-interpolation-method--d83b1781e1.md), meaning color goes straight from red to blue using the shorter arc on [color wheel](../glossary/Glossary-Color_wheel--2ceebbc750.md). The box on the bottom uses [longer interpolation](Web-CSS-Reference-Values-hue-interpolation-method--d83b1781e1.md), meaning the color goes from red to blue using the longer arc, traversing through greens, yellows, and oranges.

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/gradient/linear-gradient)

### Gradient with multi-position color-stops

This example uses multi-position color-stops, with adjacent colors having the same color-stop value, creating a striped effect.

```css hidden
body {
  width: 100vw;
  height: 100vh;
}
```

```css
body {
  background: linear-gradient(
    to right,
    red 20%,
    orange 20% 40%,
    yellow 40% 60%,
    green 60% 80%,
    blue 80%
  );
}
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/gradient/linear-gradient)

### More linear-gradient examples

Please see [using CSS gradients](Web-CSS-Guides-Images-Using_gradients--8aabec735f.md) for more examples.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/gradient/linear-gradient)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/gradient/linear-gradient)

## See also

- [Using CSS gradients](Web-CSS-Guides-Images-Using_gradients--8aabec735f.md)
- Other gradient functions: [repeating-linear-gradient()](Web-CSS-Reference-Values-gradient-repeating-linear-gradient--de87d63bc7.md), [radial-gradient()](Web-CSS-Reference-Values-gradient-radial-gradient--a004b97013.md), [repeating-radial-gradient()](Web-CSS-Reference-Values-gradient-repeating-radial-gradient--fe54c7ab70.md), [conic-gradient()](Web-CSS-Reference-Values-gradient-conic-gradient--45c4b20f8d.md), [repeating-conic-gradient()](Web-CSS-Reference-Values-gradient-repeating-conic-gradient--2319197a75.md)
- [hue-interpolation-method](Web-CSS-Reference-Values-hue-interpolation-method--d83b1781e1.md)
- [color-interpolation-method](Web-CSS-Reference-Values-color-interpolation-method--09d4da12bb.md)
- [image](https://developer.mozilla.org/en-US/docs/Web/CSS/image)
- [CSS images module](Web-CSS-Guides-Images--ab59b643d3.md)
