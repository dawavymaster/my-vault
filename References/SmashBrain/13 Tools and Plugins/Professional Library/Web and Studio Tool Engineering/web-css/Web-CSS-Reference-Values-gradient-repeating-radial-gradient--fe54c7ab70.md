---
title: MDN — `repeating-radial-gradient()` CSS function
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/gradient/repeating-radial-gradient
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: ed6f03be3db007769a4148d94bfcb501ea10e8aca4b26968802c425230c4b1ed
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 739
---

# MDN — `repeating-radial-gradient()` CSS function

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Color wheel](../glossary/Glossary-Color_wheel--2ceebbc750.md) · [CSS: Cascading Style Sheets](Web-CSS--2f6ea8623d.md) · [Using CSS gradients](Web-CSS-Guides-Images-Using_gradients--8aabec735f.md) · [`background-color` CSS property](Web-CSS-Reference-Properties-background-color--6a508a7d92.md) · [`background-position` CSS property](Web-CSS-Reference-Properties-background-position--996f99cb33.md) · [`position` CSS property](Web-CSS-Reference-Properties-position--eb23718820.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/gradient/repeating-radial-gradient) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/values/gradient/repeating-radial-gradient/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/values/gradient/repeating-radial-gradient/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-function`
- browser-compat: `css.types.gradient.repeating-radial-gradient`

## Reference text

The **`repeating-radial-gradient()`** [CSS](Web-CSS--2f6ea8623d.md) [function](Web-CSS-Reference-Values-Functions--3a99218b28.md) creates an image consisting of repeating gradients that radiate from an origin. It is similar to [radial-gradient()](Web-CSS-Reference-Values-gradient-radial-gradient--a004b97013.md) and takes the same arguments, but it repeats the color stops infinitely in all directions so as to cover its entire container, similar to [repeating-linear-gradient()](Web-CSS-Reference-Values-gradient-repeating-linear-gradient--de87d63bc7.md). The function's result is an object of the [gradient](Web-CSS-Reference-Values-gradient--e8134947df.md) data type, which is a special kind of [image](https://developer.mozilla.org/en-US/docs/Web/CSS/image).

[MDN InteractiveExample — CSS Demo: repeating-radial-gradient()](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/gradient/repeating-radial-gradient)

```css interactive-example-choice
background: repeating-radial-gradient(#e66465, #9198e5 20%);
```

```css interactive-example-choice
background: repeating-radial-gradient(closest-side, #3f87a6, #ebf8e1, #f69d3c);
```

```css interactive-example-choice
background: repeating-radial-gradient(
  circle at 100%,
  #333333,
  #333333 10px,
  #eeeeee 10px,
  #eeeeee 20px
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

With each repetition, the positions of the color stops are shifted by a multiple of the dimensions of the basic radial gradient (the distance between the last color stop and the first). Thus, the position of each ending color stop coincides with a starting color stop; if the color values are different, this will result in a sharp visual transition, which can be mitigated by repeating the first color as the last color.

As with any gradient, a repeating radial gradient has [no intrinsic dimensions](Web-CSS-Reference-Values-image--3560b1b59b.md); i.e., it has no natural or preferred size, nor a preferred ratio. Its concrete size will match the size of the element it applies to.

Because `<gradient>`s belong to the `<image>` data type, they can only be used where `<image>`s can be used. For this reason, `repeating-radial-gradient()` won't work on [background-color](Web-CSS-Reference-Properties-background-color--6a508a7d92.md) and other properties that use the [&lt;color&gt;](https://developer.mozilla.org/en-US/docs/Web/CSS/color) data type.

## Syntax

```css
/* A gradient at the center of its container,
   starting red, changing to blue, and finishing green,
   with the colors repeating every 30px */
repeating-radial-gradient(circle at center, red 0, blue, green 30px)

/* An elliptical gradient near the top left of its container,
   starting red, changing to green and back again,
   repeating five times between the center and the bottom right corner,
   and only once between the center and the top left corner */
repeating-radial-gradient(farthest-corner at 20% 20%, red 0, green, red 20%)
```

### Values

- [&lt;position&gt;](Web-CSS-Reference-Properties-position--eb23718820.md)
  - : The position of the gradient, interpreted in the same way as [background-position](Web-CSS-Reference-Properties-background-position--996f99cb33.md) or [transform-origin](Web-CSS-Reference-Properties-transform-origin--61efa842a8.md). If unspecified, it defaults to `center`.
- `<shape>`
  - : The gradient's shape. The value can be `circle` (meaning that the gradient's shape is a circle with constant radius) or `ellipse` (meaning that the shape is an axis-aligned ellipse). If unspecified, it defaults to `ellipse`.
- `<extent-keyword>`
  - : A keyword describing how big the ending shape must be. The possible values are:

    | Keyword           | Description                                                                                                                                                                     |
    | ----------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
    | `closest-side`    | The gradient's ending shape meets the side of the box closest to its center (for circles) or meets both the vertical and horizontal sides closest to the center (for ellipses). |
    | `closest-corner`  | The gradient's ending shape is sized so that it exactly meets the closest corner of the box from its center.                                                                    |
    | `farthest-side`   | Similar to `closest-side`, except the ending shape is sized to meet the side of the box farthest from its center (or vertical and horizontal sides).                            |
    | `farthest-corner` | The gradient's ending shape is sized so that it exactly meets the farthest corner of the box from its center.                                                                   |

    > [!NOTE]
    > Early implementations of this function included other keywords (`cover` and `contain`) as synonyms of the standard `farthest-corner` and `closest-side`, respectively. Use the standard keywords only, as some implementations have already dropped those older variants.

- `<color-stop>`
  - : A color-stop's [&lt;color&gt;](https://developer.mozilla.org/en-US/docs/Web/CSS/color) value, followed by an optional stop position (either a [&lt;percentage&gt;](Web-CSS-Reference-Values-percentage--0da59b43b6.md) or a [&lt;length&gt;](Web-CSS-Reference-Values-length--3aea6e399e.md) along the gradient's axis). A percentage of `0%`, or a length of `0`, represents the center of the gradient; the value `100%` represents the intersection of the ending shape with the virtual gradient ray. Percentage values in between are linearly positioned on the virtual gradient ray.

## Formal syntax

[MDN CSSSyntax](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/gradient/repeating-radial-gradient)

## Examples

### Black and white gradient

```html hidden
<div class="radial-gradient"></div>
```

```css hidden
.radial-gradient {
  width: 120px;
  height: 120px;
}
```

```css
.radial-gradient {
  background: repeating-radial-gradient(
    black,
    black 5px,
    white 5px,
    white 10px
  );
}
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/gradient/repeating-radial-gradient)

### Farthest-corner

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
  background: repeating-radial-gradient(
    ellipse farthest-corner at 20% 20%,
    red,
    black 5%,
    blue 5%,
    green 10%
  );
  background: repeating-radial-gradient(
    ellipse farthest-corner at 20% 20%,
    red 0 5%,
    green 5% 10%
  );
}
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/gradient/repeating-radial-gradient)

The elliptical gradient will be centered 20% from the top left, and will repeat 10 times between the center and the farthest corner (the bottom right corner). Browsers supporting multi position color stops will display a red and green striped ellipse. Browsers not supporting the syntax yet will see a gradient that goes from red to black and then from blue to green.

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
  background-image: repeating-radial-gradient(
    circle at center in hsl shorter hue,
    red 30px,
    blue 60px
  );
}

.longer {
  background-image: repeating-radial-gradient(
    circle at center in hsl longer hue,
    red 30px,
    blue 60px
  );
}
```

The box on the left uses [shorter interpolation](Web-CSS-Reference-Values-hue-interpolation-method--d83b1781e1.md), meaning the color goes from red to blue using the shorter arc on [color wheel](../glossary/Glossary-Color_wheel--2ceebbc750.md). The box on the right uses [longer interpolation](Web-CSS-Reference-Values-hue-interpolation-method--d83b1781e1.md), meaning the color goes from red to blue using the longer arc, traversing through greens, yellows, and oranges.

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/gradient/repeating-radial-gradient)

> [!NOTE]
> Please see [Using CSS gradients](Web-CSS-Guides-Images-Using_gradients--8aabec735f.md) for more examples.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/gradient/repeating-radial-gradient)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/gradient/repeating-radial-gradient)

## See also

- [Using CSS gradients](Web-CSS-Guides-Images-Using_gradients--8aabec735f.md)
- Other gradient functions: [radial-gradient()](Web-CSS-Reference-Values-gradient-radial-gradient--a004b97013.md), [linear-gradient()](Web-CSS-Reference-Values-gradient-linear-gradient--2618c5cd59.md), [repeating-linear-gradient()](Web-CSS-Reference-Values-gradient-repeating-linear-gradient--de87d63bc7.md), [conic-gradient()](Web-CSS-Reference-Values-gradient-conic-gradient--45c4b20f8d.md), [repeating-conic-gradient()](Web-CSS-Reference-Values-gradient-repeating-conic-gradient--2319197a75.md)
- [hue-interpolation-method](Web-CSS-Reference-Values-hue-interpolation-method--d83b1781e1.md)
- [color-interpolation-method](Web-CSS-Reference-Values-color-interpolation-method--09d4da12bb.md)
- [image](https://developer.mozilla.org/en-US/docs/Web/CSS/image)
- [image()](Web-CSS-Reference-Values-image-image--1ede4ac113.md)
- [element()](Web-CSS-Reference-Values-element--e256d932b9.md)
- [image-set()](Web-CSS-Reference-Values-image-image-set--14c423eecc.md)
- [cross-fade()](Web-CSS-Reference-Values-cross-fade--5da987d3ce.md)
