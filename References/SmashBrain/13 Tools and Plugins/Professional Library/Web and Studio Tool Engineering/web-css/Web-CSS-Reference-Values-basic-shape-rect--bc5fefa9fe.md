---
title: MDN — `rect()` CSS function
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/basic-shape/rect
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: fbcca66a6beaba499cf4fb034267bb37efac50a38d944b13ffb5354eb1f5a5de
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 631
---

# MDN — `rect()` CSS function

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSS: Cascading Style Sheets](Web-CSS--2f6ea8623d.md) · [CSS shapes](Web-CSS-Guides-Shapes--b96986f24d.md) · [Basic shapes with shape-outside](Web-CSS-Guides-Shapes-Using_shape-outside--3bd630745f.md) · [`border-radius` CSS property](Web-CSS-Reference-Properties-border-radius--c4dc916bf2.md) · [`border-shape` CSS property](Web-CSS-Reference-Properties-border-shape--3d7523f978.md) · [`clip-path` CSS property](Web-CSS-Reference-Properties-clip-path--9a10446fa0.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/basic-shape/rect) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/values/basic-shape/rect/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/values/basic-shape/rect/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-function`
- browser-compat: `css.types.basic-shape.rect`

## Reference text

The **`rect()`** [CSS](Web-CSS--2f6ea8623d.md) function creates a rectangle at the specified distance from the top and left edges of the containing block. It is a basic shape function of the [basic-shape](Web-CSS-Reference-Values-basic-shape--66ab761de4.md) [data type](Web-CSS-Reference-Values-Data_types--2bc94b08f9.md). You can use the `rect()` function in CSS properties such as [offset-path](Web-CSS-Reference-Properties-offset-path--b984c67869.md) to create the rectangular path along which an element moves, in [clip-path](Web-CSS-Reference-Properties-clip-path--9a10446fa0.md) to define the shape of the clipping region, and in [border-shape](Web-CSS-Reference-Properties-border-shape--3d7523f978.md) to define the shape of an element's border.

## Syntax

```css
offset-path: rect(0 1% auto 3% round 0 1px);
clip-path: rect(50px 70px 80% 20%);
border-shape: rect(10px 500px 130px 20px round 20px);
```

### Values

The inset rectangle is defined by specifying four offset values, starting with the top edge offset and going clockwise, and an optional `round` keyword with the `border-radius` parameter to add rounded corners to the rectangle. Each offset value can be either a `<length>`, a `<percentage>`, or the keyword `auto`.

- `<length-percentage>`
  - : Specifies the [&lt;length-percentage&gt;](https://developer.mozilla.org/en-US/docs/Web/CSS/length-percentage) value of the distance of the top, right, bottom, or left edge of the rectangle from the top or left edge of the containing block. The first (top) and third (bottom) values are distances from the top edge of the containing block, and the second (right) and fourth (left) values are distances from the left edge of the containing block. The second (right) and third (bottom) values are clamped by the fourth (left) and first (top) values, respectively, to prevent the bottom edge from crossing over the top edge and right edge from crossing over the left edge. For example, `rect(10px 0 0 20px)` is clamped to `rect(10px 20px 10px 20px)`.

- `auto`
  - : Makes the edge for which this value is used to coincide with the corresponding edge of the containing block. If `auto` is used for the first (top) or fourth (left) value, the value of `auto` is `0`, and if used for the second (right) or third (bottom) value, the value of `auto` is `100%`.

- `round <'border-radius'>`
  - : Specifies the radius of the rounded corners of the rectangle using the same syntax as the CSS [border-radius](Web-CSS-Reference-Properties-border-radius--c4dc916bf2.md) shorthand property. This parameter is optional.

## Formal syntax

[MDN CSSSyntax](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/basic-shape/rect)

## Examples

### Creating offset-path using rect()

In this example, the [offset-path](Web-CSS-Reference-Properties-offset-path--b984c67869.md) property uses the `rect()` function to define the shape of the path on which the element, a red box in this case, moves. Three different scenarios are shown, each using different values for the `rect()` function. The arrow inside the boxes points to the right edge of the box.

```html
<div class="container">
  Rectangular path 1
  <div class="path rect-path-1">→</div>
</div>
<div class="container">
  Rectangular path 2
  <div class="path rect-path-2">→</div>
</div>
<div class="container">
  Rectangular path 3
  <div class="path rect-path-3">→</div>
</div>
```

```css
.container {
  position: relative;
  display: inline-block;
  width: 200px;
  height: 200px;
  border: 1px solid black;
  margin: 15px;
  text-align: center;
}

.path {
  width: 40px;
  height: 40px;
  background-color: red;
  position: absolute;
  animation: move 10s linear infinite;
}

.rect-path-1 {
  offset-path: rect(50px 150px 200px 50px round 20%);
}

.rect-path-2 {
  offset-path: rect(50px auto 200px 50px round 20%);
}

.rect-path-3 {
  offset-path: rect(50px auto 200px auto);
}

@keyframes move {
  0% {
    offset-distance: 0%;
  }
  100% {
    offset-distance: 100%;
  }
}
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/basic-shape/rect)

- The path 1 rectangle specifies the distances of the four edges (top, right, bottom, and left) from the containing block. The top and bottom values are distances from the top edge of the containing block. The right and left values are distances from the left edge of the containing block. In addition, the corner of the rectangle is rounded at `20%`, making the red box element follow the rounded corners as it moves along this path. Notice how the arrow inside the box follows curve at the rectangular path corners.
- The path 2 rectangle is similar to the path 1 rectangle, except that the right value is `auto`, which is equal to the value `100%`. This causes the right edge of the rectangle to match the right edge of the containing block, creating a wider rectangle than path 1.
- The path 3 rectangle specifies both the left and right edge parameters as `auto` and omits the `round <'border-radius'>` parameter. This creates a rectangle that has the width of the containing block and rectangular corners instead of rounded corners like in path 1 and path 2 rectangles. Notice the movement of the arrow inside this box at the corners.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/basic-shape/rect)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/basic-shape/rect)

## See also

- [inset()](Web-CSS-Reference-Values-basic-shape-inset--9318927819.md) function
- [xywh()](Web-CSS-Reference-Values-basic-shape-xywh--91a48a1255.md) function
- [border-shape](Web-CSS-Reference-Properties-border-shape--3d7523f978.md) property
- [clip-path](Web-CSS-Reference-Properties-clip-path--9a10446fa0.md) property
- [offset-path](Web-CSS-Reference-Properties-offset-path--b984c67869.md) property
- [basic-shape](Web-CSS-Reference-Values-basic-shape--66ab761de4.md) data type
- [CSS shapes](Web-CSS-Guides-Shapes--b96986f24d.md) module
- [Guide to basic shapes](Web-CSS-Guides-Shapes-Using_shape-outside--3bd630745f.md)
