---
title: MDN — `xywh()` CSS function
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/basic-shape/xywh
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: b92008d107182a3b724977273c97cd2be029734d5d583f8570146bdeb3f52095
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 392
---

# MDN — `xywh()` CSS function

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSS: Cascading Style Sheets](Web-CSS--2f6ea8623d.md) · [CSS shapes](Web-CSS-Guides-Shapes--b96986f24d.md) · [Basic shapes with shape-outside](Web-CSS-Guides-Shapes-Using_shape-outside--3bd630745f.md) · [`border-radius` CSS property](Web-CSS-Reference-Properties-border-radius--c4dc916bf2.md) · [`border-shape` CSS property](Web-CSS-Reference-Properties-border-shape--3d7523f978.md) · [`clip-path` CSS property](Web-CSS-Reference-Properties-clip-path--9a10446fa0.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/basic-shape/xywh) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/values/basic-shape/xywh/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/values/basic-shape/xywh/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-function`
- browser-compat: `css.types.basic-shape.xywh`

## Reference text

The **`xywh()`** [CSS](Web-CSS--2f6ea8623d.md) function creates a rectangle using the specified distances from the left (`x`) and top (`y`) edges of the containing block and the specified width (`w`) and height (`h`) of the rectangle. It is a basic shape function of the [basic-shape](Web-CSS-Reference-Values-basic-shape--66ab761de4.md) [data type](Web-CSS-Reference-Values-Data_types--2bc94b08f9.md). You can use the `xywh()` function in CSS properties such as [offset-path](Web-CSS-Reference-Properties-offset-path--b984c67869.md) to create the rectangular path along which an element moves, in [clip-path](Web-CSS-Reference-Properties-clip-path--9a10446fa0.md) to define the shape of the clipping region, and in [border-shape](Web-CSS-Reference-Properties-border-shape--3d7523f978.md) to define the shape of an element's border.

## Syntax

```css
offset-path: xywh(0 1% 2px 3% round 0 1px 2% 3px);
clip-path: xywh(1px 2% 3px 4em round 0 1% 2px 3em);
border-shape: xywh(5% 5% 90% 90% round 20px);
```

### Values

- `<length-percentage>`
  - : Specifies the [&lt;length-percentage&gt;](https://developer.mozilla.org/en-US/docs/Web/CSS/length-percentage) values for the `x` and `y` coordinates of the rectangle.
- `<length-percentage [0,∞]>`
  - : Specifies non-negative [&lt;length-percentage&gt;](https://developer.mozilla.org/en-US/docs/Web/CSS/length-percentage) values for the width and height of the rectangle. The minimum value can be zero, and the maximum value has no limit.
- `round <'border-radius'>`
  - : Specifies the radius of the rounded corners of the rectangle using the same syntax as the CSS [border-radius](Web-CSS-Reference-Properties-border-radius--c4dc916bf2.md) shorthand property. This parameter is optional.

## Formal syntax

[MDN CSSSyntax](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/basic-shape/xywh)

## Examples

### Creating offset-path using xywh()

In the example below, the [offset-path](Web-CSS-Reference-Properties-offset-path--b984c67869.md) property uses the `xywh()` function to define the shape of the path on which the element, a magenta box in this case, moves. Two different scenarios are shown, each with different values for the `xywh()` function. The arrow inside the boxes points to the right edge of the box.

```html
<div class="container">
  Rectangular path 1
  <div class="path xywh-path-1">→</div>
</div>
<div class="container">
  Rectangular path 2
  <div class="path xywh-path-2">→</div>
</div>
```

```css
.container {
  position: relative;
  display: inline-block;
  width: 200px;
  height: 200px;
  border: 1px solid black;
  margin: 30px;
  text-align: center;
}

.path {
  width: 50px;
  height: 50px;
  position: absolute;
  background-color: magenta;
  animation: move 10s linear infinite;
}

.xywh-path-1 {
  offset-path: xywh(20px 20px 100% 100% round 10%);
}

.xywh-path-2 {
  offset-path: xywh(20px 30% 150% 200%);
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

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/basic-shape/xywh)

- The path 1 rectangle is offset by `20px` from the left and top edges of the containing block. This path rectangle has the same dimension as the containing block, that is, the width is `100%` of the width of the containing block, and the height is `100%` of the height of the containing block. Notice how the arrow inside the box follows the `10%` curve (defined by `round 10%`) at the rectangular path corners.
- As the upper limit of both width and height in `xywh()` is infinity, setting the height to `200%` in the path 2 rectangle makes the generated rectangle twice as tall as the containing block. Notice how the arrow inside the box behaves at the corners when no `round <'border-radius'>` is specified.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/basic-shape/xywh)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/basic-shape/xywh)

## See also

- [inset()](Web-CSS-Reference-Values-basic-shape-inset--9318927819.md) function
- [rect()](Web-CSS-Reference-Values-basic-shape-rect--bc5fefa9fe.md) function
- [border-shape](Web-CSS-Reference-Properties-border-shape--3d7523f978.md) property
- [clip-path](Web-CSS-Reference-Properties-clip-path--9a10446fa0.md) property
- [offset-path](Web-CSS-Reference-Properties-offset-path--b984c67869.md) property
- [basic-shape](Web-CSS-Reference-Values-basic-shape--66ab761de4.md) data type
- [CSS shapes](Web-CSS-Guides-Shapes--b96986f24d.md) module
- [Guide to basic shapes](Web-CSS-Guides-Shapes-Using_shape-outside--3bd630745f.md)
