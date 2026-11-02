---
title: MDN — `<transform-function>` CSS type
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/transform-function
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 005ecefe323884ddaafb2cb95b8d0d249fd154d85f06ce2c1fb2417c8f740673
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 1454
---

# MDN — `<transform-function>` CSS type

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSS: Cascading Style Sheets](Web-CSS--2f6ea8623d.md) · [`transform` CSS property](Web-CSS-Reference-Properties-transform--5b65cb0acf.md) · [CSS data types](Web-CSS-Reference-Values-Data_types--2bc94b08f9.md) · [CSS value functions](Web-CSS-Reference-Values-Functions--3a99218b28.md) · [`matrix()` CSS function](Web-CSS-Reference-Values-transform-function-matrix--409eee6451.md) · [`matrix3d()` CSS function](Web-CSS-Reference-Values-transform-function-matrix3d--0b1c0f21dc.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/transform-function) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/values/transform-function/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/values/transform-function/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-type`
- browser-compat: `css.types.transform-function`

## Reference text

The **`<transform-function>`** [CSS](Web-CSS--2f6ea8623d.md) [data type](Web-CSS-Reference-Values-Data_types--2bc94b08f9.md) represents a transformation that affects an element's appearance. Transformation [functions](Web-CSS-Reference-Values-Functions--3a99218b28.md) can rotate, resize, distort, or move an element in 2D or 3D space. It is used in the [transform](Web-CSS-Reference-Properties-transform--5b65cb0acf.md) property.

## Syntax

The `<transform-function>` data type is specified using one of the transformation functions listed below. Each function applies a geometric operation in either 2D or 3D.

### Matrix transformation

- [`matrix()`](Web-CSS-Reference-Values-transform-function-matrix--409eee6451.md)
  - : Describes a homogeneous 2D transformation matrix.
- [`matrix3d()`](Web-CSS-Reference-Values-transform-function-matrix3d--0b1c0f21dc.md)
  - : Describes a 3D transformation as a 4×4 homogeneous matrix.

### Perspective

- [`perspective()`](Web-CSS-Reference-Values-transform-function-perspective--ade523d515.md)
  - : Sets the distance between the user and the z=0 plane.

### Rotation

- [`rotate()`](Web-CSS-Reference-Values-transform-function-rotate--537bed9523.md)
  - : Rotates an element around a fixed point on the 2D plane.
- [`rotate3d()`](Web-CSS-Reference-Values-transform-function-rotate3d--3c0ff6a364.md)
  - : Rotates an element around a fixed axis in 3D space.
- [`rotateX()`](Web-CSS-Reference-Values-transform-function-rotateX--8374959fdb.md)
  - : Rotates an element around the horizontal axis.
- [`rotateY()`](Web-CSS-Reference-Values-transform-function-rotateY--f1f9195136.md)
  - : Rotates an element around the vertical axis.
- [`rotateZ()`](Web-CSS-Reference-Values-transform-function-rotateZ--0f49641629.md)
  - : Rotates an element around the z-axis.

### Scaling (resizing)

- [`scale()`](Web-CSS-Reference-Values-transform-function-scale--4bcdc86f93.md)
  - : Scales an element up or down on the 2D plane.
- [`scale3d()`](Web-CSS-Reference-Values-transform-function-scale3d--ad74c56687.md)
  - : Scales an element up or down in 3D space.
- [`scaleX()`](Web-CSS-Reference-Values-transform-function-scaleX--51d609cb50.md)
  - : Scales an element up or down horizontally.
- [`scaleY()`](Web-CSS-Reference-Values-transform-function-scaleY--d3f26224da.md)
  - : Scales an element up or down vertically.
- [`scaleZ()`](Web-CSS-Reference-Values-transform-function-scaleZ--42dcf087cc.md)
  - : Scales an element up or down along the z-axis.

### Skewing (distortion)

- [`skew()`](Web-CSS-Reference-Values-transform-function-skew--e4159a09bc.md)
  - : Skews an element on the 2D plane.
- [`skewX()`](Web-CSS-Reference-Values-transform-function-skewX--9fc678f952.md)
  - : Skews an element in the horizontal direction.
- [`skewY()`](Web-CSS-Reference-Values-transform-function-skewY--a5794f490a.md)
  - : Skews an element in the vertical direction.

### Translation (moving)

- [`translate()`](Web-CSS-Reference-Values-transform-function-translate--ba863e3d34.md)
  - : Translates an element on the 2D plane.
- [`translate3d()`](Web-CSS-Reference-Values-transform-function-translate3d--2a24876425.md)
  - : Translates an element in 3D space.
- [`translateX()`](Web-CSS-Reference-Values-transform-function-translateX--f30ac336ad.md)
  - : Translates an element horizontally.
- [`translateY()`](Web-CSS-Reference-Values-transform-function-translateY--6f12d0bda1.md)
  - : Translates an element vertically.
- [`translateZ()`](Web-CSS-Reference-Values-transform-function-translateZ--7a334474ec.md)
  - : Translates an element along the z-axis.

## Description

Various coordinate models can be used to describe an HTML element's size and shape, as well as any transformations applied to it. The most common is the [Cartesian coordinate system](https://en.wikipedia.org/wiki/Cartesian_coordinate_system), although [homogeneous coordinates](https://en.wikipedia.org/wiki/Homogeneous_coordinates) are also sometimes used.

### Cartesian coordinates

In the Cartesian coordinate system, a two-dimensional point is described using two values: an x coordinate (abscissa) and a y coordinate (ordinate). This is represented by the vector notation `(x, y)`.

[Source image: A cartesian plane showing the negative Y and positive X axis starting from origin with three points P1, P2 and P3 with corresponding X and Y values](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/transform-function/coord_in_r2.png)

In CSS (and most computer graphics), the origin `(0, 0)` represents the _top-left_ corner of any element. Positive coordinates are down and to the right of the origin, while negative ones are up and to the left. Thus, a point that's 2 units to the right and 5 units down would be `(2, 5)`, while a point 3 units to the left and 12 units up would be `(-3, -12)`.

### Transformation functions

Transformation functions alter the appearance of an element by manipulating the values of its coordinates. A linear transformation function is described using a 2×2 matrix, like this:

<!-- prettier-ignore-start -->
<math display="block">
  <semantics><mrow><mo>(</mo><mtable><mtr><mtd><mi>a</mi></mtd><mtd><mi>c</mi></mtd></mtr><mtr><mtd><mi>b</mi></mtd><mtd><mi>d</mi></mtd></mtr></mtable><mo>)</mo></mrow><annotation encoding="TeX">\begin{pmatrix} a & c \\ b & d \end{pmatrix}</annotation></semantics>
</math>
<!-- prettier-ignore-end -->

The function is applied to an element by using matrix multiplication. Thus, each coordinate changes based on the values in the matrix:

<!-- prettier-ignore-start -->
<math display="block">
  <semantics><mrow><mrow><mo>(</mo><mtable><mtr><mtd><mi>a</mi></mtd><mtd><mi>c</mi></mtd></mtr><mtr><mtd><mi>b</mi></mtd><mtd><mi>d</mi></mtd></mtr></mtable><mo>)</mo></mrow><mrow><mo>(</mo><mtable><mtr><mtd><mi>x</mi></mtd></mtr><mtr><mtd><mi>y</mi></mtd></mtr></mtable><mo>)</mo></mrow><mo>=</mo><mrow><mo>(</mo><mtable><mtr><mtd><mi>a</mi><mi>x</mi><mo>+</mo><mi>c</mi><mi>y</mi></mtd></mtr><mtr><mtd><mi>b</mi><mi>x</mi><mo>+</mo><mi>d</mi><mi>y</mi></mtd></mtr></mtable><mo>)</mo></mrow></mrow><annotation encoding="TeX">\left( \begin{array}{cc} a & c \\ b & d \end{array} \right) \left( \begin{array}{c} x \\ y \end{array} \right) = \left( \begin{array}{c} ax + cy \\ bx + dy \end{array} \right)</annotation>
</semantics>
</math>
<!-- prettier-ignore-end -->

It is even possible to apply several transformations in a row:

<!-- prettier-ignore-start -->
<math display="block">
  <semantics><mrow><mrow><mo>(</mo><mtable><mtr><mtd><msub><mi>a</mi><mn>1</mn></msub></mtd><mtd><msub><mi>c</mi><mn>1</mn></msub></mtd></mtr><mtr><mtd><msub><mi>b</mi><mn>1</mn></msub></mtd><mtd><msub><mi>d</mi><mn>1</mn></msub></mtd></mtr></mtable><mo>)</mo></mrow><mrow><mo>(</mo><mtable><mtr><mtd><msub><mi>a</mi><mn>2</mn></msub></mtd><mtd><msub><mi>c</mi><mn>2</mn></msub></mtd></mtr><mtr><mtd><msub><mi>b</mi><mn>2</mn></msub></mtd><mtd><msub><mi>d</mi><mn>2</mn></msub></mtd></mtr></mtable><mo>)</mo></mrow><mo>=</mo><mrow><mo>(</mo><mtable><mtr><mtd><msub><mi>a</mi><mn>1</mn></msub><msub><mi>a</mi><mn>2</mn></msub><mo>+</mo><msub><mi>c</mi><mn>1</mn></msub><msub><mi>b</mi><mn>2</mn></msub></mtd><mtd><msub><mi>a</mi><mn>1</mn></msub><msub><mi>c</mi><mn>2</mn></msub><mo>+</mo><msub><mi>c</mi><mn>1</mn></msub><msub><mi>d</mi><mn>2</mn></msub></mtd></mtr><mtr><mtd><msub><mi>b</mi><mn>1</mn></msub><msub><mi>a</mi><mn>2</mn></msub><mo>+</mo><msub><mi>d</mi><mn>1</mn></msub><msub><mi>b</mi><mn>2</mn></msub></mtd><mtd><msub><mi>b</mi><mn>1</mn></msub><msub><mi>c</mi><mn>2</mn></msub><mo>+</mo><msub><mi>d</mi><mn>1</mn></msub><msub><mi>d</mi><mn>2</mn></msub></mtd></mtr></mtable><mo>)</mo></mrow></mrow><annotation encoding="TeX">\left( \begin{array}{cc} a_1 & c_1 \\ b_1 & d_1 \end{array} \right) \left( \begin{array}{cc} a_2 & c_2 \\ b_2 & d_2 \end{array} \right) = \left( \begin{array}{cc} a_1a_2 + c_1b_2 & a_1c_2 + c_1d_2 \\ b_1a_2 + d_1b_2 & b_1c_2 + d_1d_2 \end{array} \right)</annotation></semantics>
</math>
<!-- prettier-ignore-end -->

With this notation, it is possible to describe, and therefore compose, most common transformations: rotations, scaling, or skewing. (In fact, all transformations that are linear functions can be described.) Composite transformations are effectively applied in order from right to left.

However, one major transformation is not linear, and therefore must be special-cased when using this notation: translation. The translation vector `(tx, ty)` must be expressed separately, as two additional parameters.

> [!NOTE]
> Though trickier than Cartesian coordinates, [homogeneous coordinates](https://en.wikipedia.org/wiki/Homogeneous_coordinates) in [projective geometry](https://en.wikipedia.org/wiki/Projective_geometry) lead to 3×3 transformation matrices, and can express translations as linear functions.

> [!NOTE]
> Transform functions are used with the `transform` property but not with individual transform properties-[translate](https://developer.mozilla.org/en-US/docs/Web/CSS/translate), [scale](https://developer.mozilla.org/en-US/docs/Web/CSS/scale), and [rotate](https://developer.mozilla.org/en-US/docs/Web/CSS/rotate).

## Examples

### Transform function comparison

The following example provides a 3D cube created from DOM elements and transforms, and a select menu allowing you to choose different transform functions to transform the cube with, so you can compare the effects of the different types.

Choose one, and the transform is applied to the cube; after 2 seconds, the cube reverts to its starting state. The cube's starting state is slightly rotated using `transform3d()`, to allow you to see the effect of all the transforms.

#### HTML

```html
<main>
  <section id="example-element">
    <div class="face front">1</div>
    <div class="face back">2</div>
    <div class="face right">3</div>
    <div class="face left">4</div>
    <div class="face top">5</div>
    <div class="face bottom">6</div>
  </section>

  <div class="select-form">
    <label for="transfunction">Select a transform function</label>
    <select id="transfunction">
      <option selected>Choose a function</option>
      <option>rotate(360deg)</option>
      <option>rotateX(360deg)</option>
      <option>rotateY(360deg)</option>
      <option>rotateZ(360deg)</option>
      <option>rotate3d(1, 1, 1, 90deg)</option>
      <option>scale(1.5)</option>
      <option>scaleX(1.5)</option>
      <option>scaleY(1.5)</option>
      <option>scaleZ(1.5)</option>
      <option>scale3d(1, 1.5, 1.5)</option>
      <option>skew(17deg, 13deg)</option>
      <option>skewX(17deg)</option>
      <option>skewY(17deg)</option>
      <option>translate(100px, 100px)</option>
      <option>translateX(100px)</option>
      <option>translateY(100px)</option>
      <option>translateZ(100px)</option>
      <option>translate3d(50px, 50px, 50px)</option>
      <option>perspective(200px)</option>
      <option>matrix(1, 2, -1, 1, 80, 80)</option>
      <option>matrix3d(1,0,0,0,0,1,3,0,0,0,1,0,50,100,0,1.1)</option>
    </select>
  </div>
</main>
```

#### CSS

```css
main {
  width: 400px;
  height: 200px;
  padding: 50px;
  background-image: linear-gradient(135deg, white, cyan, white);
}

#example-element {
  width: 100px;
  height: 100px;
  transform-style: preserve-3d;
  transition: transform 1.5s;
  transform: rotate3d(1, 1, 1, 30deg);
}

.face {
  display: flex;
  align-items: center;
  justify-content: center;
  width: 100%;
  height: 100%;
  position: absolute;
  backface-visibility: inherit;
  font-size: 60px;
  color: white;
}

.front {
  background: rgb(90 90 90 / 70%);
  transform: translateZ(50px);
}

.back {
  background: rgb(0 210 0 / 70%);
  transform: rotateY(180deg) translateZ(50px);
}

.right {
  background: rgb(210 0 0 / 70%);
  transform: rotateY(90deg) translateZ(50px);
}

.left {
  background: rgb(0 0 210 / 70%);
  transform: rotateY(-90deg) translateZ(50px);
}

.top {
  background: rgb(210 210 0 / 70%);
  transform: rotateX(90deg) translateZ(50px);
}

.bottom {
  background: rgb(210 0 210 / 70%);
  transform: rotateX(-90deg) translateZ(50px);
}

.select-form {
  margin-top: 50px;
}
```

#### JavaScript

```js
const selectElem = document.querySelector("select");
const example = document.querySelector("#example-element");

selectElem.addEventListener("change", () => {
  if (selectElem.value === "Choose a function") {
    return;
  }
  example.style.transform = `rotate3d(1, 1, 1, 30deg) ${selectElem.value}`;
  setTimeout(() => {
    example.style.transform = "rotate3d(1, 1, 1, 30deg)";
  }, 2000);
});
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/transform-function)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/transform-function)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/transform-function)

## See also

- CSS [transform](Web-CSS-Reference-Properties-transform--5b65cb0acf.md) property
- Individual transform properties:
  - [translate](https://developer.mozilla.org/en-US/docs/Web/CSS/translate)
  - [scale](https://developer.mozilla.org/en-US/docs/Web/CSS/scale)
  - [rotate](https://developer.mozilla.org/en-US/docs/Web/CSS/rotate)
