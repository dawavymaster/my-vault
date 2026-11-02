---
title: MDN — `scale()` CSS function
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/transform-function/scale
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 1ac3699d423c29ce45e489f86b13683200105366143996469a45595c65410c04
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 800
---

# MDN — `scale()` CSS function

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Operable](../web-accessibility/Web-Accessibility-Guides-Understanding_WCAG-Operable--458c657409.md) · [CSS: Cascading Style Sheets](Web-CSS--2f6ea8623d.md) · [CSS media queries](Web-CSS-Guides-Media_queries--5f79203313.md) · [`prefers-reduced-motion` CSS media feature](Web-CSS-Reference-At-rules--media-prefers-reduced-motion--ced208205c.md) · [`transform` CSS property](Web-CSS-Reference-Properties-transform--5b65cb0acf.md) · [`zoom` CSS property](Web-CSS-Reference-Properties-zoom--59ec54421b.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/transform-function/scale) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/values/transform-function/scale/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/values/transform-function/scale/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-function`
- browser-compat: `css.types.transform-function.scale`

## Reference text

The **`scale()`** [CSS](Web-CSS--2f6ea8623d.md) [function](Web-CSS-Reference-Values-Functions--3a99218b28.md) defines a transformation that resizes an element on the 2D
plane. Because the amount of scaling is defined by a vector [sx, sy], it can resize the horizontal and vertical dimensions at
different scales. Its result is a [&lt;transform-function&gt;](Web-CSS-Reference-Values-transform-function--b633cc70ef.md) data type.

[MDN InteractiveExample — CSS Demo: scale()](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/transform-function/scale)

```css interactive-example-choice
transform: scale(1);
```

```css interactive-example-choice
transform: scale(0.7);
```

```css interactive-example-choice
transform: scale(1.3, 0.4);
```

```css interactive-example-choice
transform: scale(-0.5, 1);
```

```html interactive-example
<section id="default-example">
  <img
    class="transition-all"
    id="example-element"
    src="/shared-assets/images/examples/firefox-logo.svg"
    width="200" />
</section>
```

This scaling transformation is characterized by a two-dimensional vector. Its coordinates define how much scaling is
done in each direction. If both coordinates are equal, the scaling is uniform (_isotropic_) and the aspect
ratio of the element is preserved (this is a [homothetic transformation](https://en.wikipedia.org/wiki/Homothetic_transformation)).

When a coordinate value is outside the \[-1, 1] range, the element grows along that dimension; when inside, it
shrinks. A negative value results in a [point reflection](https://en.wikipedia.org/wiki/Point_reflection)
in that dimension. The value `1` has no effect.

> [!NOTE]
> The `scale()` function only scales in 2D. To scale in 3D, use
> [`scale3d()`](Web-CSS-Reference-Values-transform-function-scale3d--ad74c56687.md) instead.

## Syntax

```css
scale(sx)

scale(sx, sy)
```

### Values

- `sx`
  - : A [&lt;number&gt;](Web-CSS-Reference-Values-number--b3ba697ee0.md) or [&lt;percentage&gt;](Web-CSS-Reference-Values-percentage--0da59b43b6.md) representing the abscissa (horizontal, x-component) of the scaling vector.
- `sy` *[optional]*
  - : A [&lt;number&gt;](Web-CSS-Reference-Values-number--b3ba697ee0.md) or [&lt;percentage&gt;](Web-CSS-Reference-Values-percentage--0da59b43b6.md) representing the ordinate (vertical, y-component) of the scaling vector.
    If not defined, its default value is `sx`, resulting in a uniform scaling that preserves the element's [aspect ratio](https://developer.mozilla.org/en-US/docs/Glossary/aspect%20ratio).

<table class="standard-table">
  <thead>
    <tr>
      <th scope="col"><a href="Web-CSS-Reference-Values-transform-function--b633cc70ef.md">Cartesian coordinates</a> on <a href="https://en.wikipedia.org/wiki/Real_coordinate_space">ℝ^2</a></th>
      <th scope="col"><a href="https://en.wikipedia.org/wiki/Homogeneous_coordinates">Homogeneous coordinates</a> on <a href="https://en.wikipedia.org/wiki/Real_projective_plane">ℝℙ^2</a></th>
      <th scope="col">Cartesian coordinates on <a href="https://en.wikipedia.org/wiki/Real_coordinate_space">ℝ^3</a></th>
      <th scope="col">Homogeneous coordinates on <a href="https://en.wikipedia.org/wiki/Real_projective_space">ℝℙ^3</a></th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td rowspan="2">
        <math display="block">
          <semantics><mrow><mo>(</mo><mtable><mtr><mtd><mi>sx</mi></mtd><mtd><mn>0</mn></mtd></mtr><mtr><mtd><mn>0</mn></mtd><mtd><mi>sy</mi></mtd></mtr></mtable><mo>)</mo></mrow><annotation encoding="TeX">\left( \begin{array}{cc} sx & 0 \\ 0 & sy \end{array} \right)</annotation></semantics>
        </math>
      </td>
      <td>
        <math display="block">
          <semantics><mrow><mo>(</mo><mtable><mtr><mtd><mi>sx</mi></mtd><mtd><mn>0</mn></mtd><mtd><mn>0</mn></mtd></mtr><mtr><mtd><mn>0</mn></mtd><mtd><mi>sy</mi></mtd><mtd><mn>0</mn></mtd></mtr><mtr><mtd><mn>0</mn></mtd><mtd><mn>0</mn></mtd><mtd><mn>1</mn></mtd></mtr></mtable><mo>)</mo></mrow><annotation encoding="TeX">\left( \begin{array}{ccc} sx & 0 & 0 \\ 0 & sy & 0 \\ 0 & 0 & 1 \end{array} \right)</annotation></semantics>
        </math>
      </td>
      <td rowspan="2">
        <math display="block">
          <semantics><mrow><mo>(</mo><mtable><mtr><mtd><mi>sx</mi></mtd><mtd><mn>0</mn></mtd><mtd><mn>0</mn></mtd></mtr><mtr><mtd><mn>0</mn></mtd><mtd><mi>sy</mi></mtd><mtd><mn>0</mn></mtd></mtr><mtr><mtd><mn>0</mn></mtd><mtd><mn>0</mn></mtd><mtd><mn>1</mn></mtd></mtr></mtable><mo>)</mo></mrow><annotation encoding="TeX">\left( \begin{array}{ccc} sx & 0 & 0 \\ 0 & sy & 0 \\ 0 & 0 & 1 \end{array} \right)</annotation></semantics>
        </math>
      </td>
      <td rowspan="2">
        <math display="block">
          <semantics><mrow><mo>(</mo><mtable><mtr><mtd><mi>sx</mi></mtd><mtd><mn>0</mn></mtd><mtd><mn>0</mn></mtd><mtd><mn>0</mn></mtd></mtr><mtr><mtd><mn>0</mn></mtd><mtd><mi>sy</mi></mtd><mtd><mn>0</mn></mtd><mtd><mn>0</mn></mtd></mtr><mtr><mtd><mn>0</mn></mtd><mtd><mn>0</mn></mtd><mtd><mn>1</mn></mtd><mtd><mn>0</mn></mtd></mtr><mtr><mtd><mn>0</mn></mtd><mtd><mn>0</mn></mtd><mtd><mn>0</mn></mtd><mtd><mn>1</mn></mtd></mtr></mtable><mo>)</mo></mrow><annotation encoding="TeX">\left( \begin{array}{cccc} sx & 0 & 0 & 0 \\ 0 & sy & 0 & 0 \\ 0 & 0 & 1 & 0 \\ 0 & 0 & 0 & 1 \end{array} \right)</annotation></semantics>
        </math>
      </td>
    </tr>
    <tr>
      <td><code>[sx 0 0 sy 0 0]</code></td>
    </tr>
  </tbody>
</table>

## Formal syntax

[MDN CSSSyntax](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/transform-function/scale)

## Accessibility

Scaling/zooming animations are problematic for accessibility, as they are a common trigger for certain types of
migraine. If you need to include such animations on your website, you should provide a control to allow users to turn
off animations, preferably site-wide.

Also, consider making use of the [prefers-reduced-motion](Web-CSS-Reference-At-rules--media-prefers-reduced-motion--ced208205c.md) media feature
— use it to write a [media query](Web-CSS-Guides-Media_queries--5f79203313.md) that will turn off animations if the
user has reduced animation specified in their system preferences.

Find out more:

- [MDN Understanding WCAG, Guideline 2.3 explanations](../web-accessibility/Web-Accessibility-Guides-Understanding_WCAG-Operable--458c657409.md)
- [Understanding Success Criterion 2.3.3 | W3C Understanding WCAG 2.1](https://www.w3.org/WAI/WCAG21/Understanding/animation-from-interactions)

## Examples

### Scaling the X and Y dimensions together

#### HTML

```html
<div>Normal</div>
<div class="scaled">Scaled</div>
```

#### CSS

```css
div {
  width: 80px;
  height: 80px;
  background-color: skyblue;
}

.scaled {
  transform: scale(0.7); /* Equal to scaleX(0.7) scaleY(0.7) */
  background-color: pink;
}
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/transform-function/scale)

### Scaling X and Y dimensions separately, and translating the origin

#### HTML

```html
<div>Normal</div>
<div class="scaled">Scaled</div>
```

#### CSS

```css
div {
  width: 80px;
  height: 80px;
  background-color: skyblue;
}

.scaled {
  transform: scale(2, 0.5); /* Equal to scaleX(2) scaleY(0.5) */
  transform-origin: left;
  background-color: pink;
}
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/transform-function/scale)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/transform-function/scale)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/transform-function/scale)

## See also

- [transform](Web-CSS-Reference-Properties-transform--5b65cb0acf.md)
- [scale](https://developer.mozilla.org/en-US/docs/Web/CSS/scale)
- [zoom](Web-CSS-Reference-Properties-zoom--59ec54421b.md)
- [&lt;transform-function&gt;](Web-CSS-Reference-Values-transform-function--b633cc70ef.md)
- [scale3d()](Web-CSS-Reference-Values-transform-function-scale3d--ad74c56687.md)
- Other individual transform properties [translate](https://developer.mozilla.org/en-US/docs/Web/CSS/translate) and [rotate](https://developer.mozilla.org/en-US/docs/Web/CSS/rotate)
