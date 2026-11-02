---
title: MDN — `offset-position` CSS property
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/offset-position
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 179650871d6de51e57d00b364906e500e2a6f9c69cd93e1d5a514a3389a9988b
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 461
---

# MDN — `offset-position` CSS property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSS: Cascading Style Sheets](Web-CSS--2f6ea8623d.md) · [`background-position` CSS property](Web-CSS-Reference-Properties-background-position--996f99cb33.md) · [`offset` CSS property](Web-CSS-Reference-Properties-offset--10af38a227.md) · [`offset-anchor` CSS property](Web-CSS-Reference-Properties-offset-anchor--0c8f89a2d7.md) · [`offset-path` CSS property](Web-CSS-Reference-Properties-offset-path--b984c67869.md) · [`position` CSS property](Web-CSS-Reference-Properties-position--eb23718820.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/offset-position) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/offset-position/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/offset-position/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-property`
- browser-compat: `css.properties.offset-position`

## Reference text

The **`offset-position`** [CSS](Web-CSS--2f6ea8623d.md) property defines the initial position of an element along a path. This property is typically used in combination with the [offset-path](Web-CSS-Reference-Properties-offset-path--b984c67869.md) property to create a motion effect. The value of `offset-position` determines where the element gets placed initially for moving along an offset path if an `offset-path` function such as [path()](Web-CSS-Reference-Values-basic-shape-path--4903cc708d.md) does not specify its own starting position.

The `offset-position` property is part of a motion system based on [offset](Web-CSS-Reference-Properties-offset--10af38a227.md) constituent properties, including [offset-anchor](Web-CSS-Reference-Properties-offset-anchor--0c8f89a2d7.md), [offset-distance](https://developer.mozilla.org/en-US/docs/Web/CSS/offset-distance), and `offset-path`. These properties work together to create various motion effects along a path.

## Syntax

```css
/* Keyword values */
offset-position: normal;
offset-position: auto;
offset-position: top;
offset-position: bottom;
offset-position: left;
offset-position: right;
offset-position: center;

/* <percentage> values */
offset-position: 25% 75%;

/* <length> values */
offset-position: 0 0;
offset-position: 1cm 2cm;
offset-position: 10ch 8em;

/* Edge offsets values */
offset-position: bottom 10px right 20px;
offset-position: right 3em bottom 10px;
offset-position: bottom 10px right;
offset-position: top right 10px;

/* Global values */
offset-position: inherit;
offset-position: initial;
offset-position: revert;
offset-position: revert-layer;
offset-position: unset;
```

### Values

- `normal`
  - : Indicates that the element does not have an offset starting position and places the element at `50% 50%` of the containing block. This is the default value.
- `auto`
  - : Indicates that the offset starting position is the top-left corner of the element's box.
- [&lt;position&gt;](Web-CSS-Reference-Properties-position--eb23718820.md)
  - : Specifies the position as an x/y coordinate to place an element relative to its box edges. The position can be defined using one to four values. If two non-keyword values are used, the first value represents the horizontal position and the second represents the vertical position. If only one value is specified, the second value is assumed to be `center`. If three or four values are used, the [length-percentage](https://developer.mozilla.org/en-US/docs/Web/CSS/length-percentage) values are offsets for the preceding keyword value(s). For more explanation of these value types, see [background-position](Web-CSS-Reference-Properties-background-position--996f99cb33.md).

## Formal definition

[MDN cssinfo](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/offset-position)

## Formal syntax

[MDN csssyntax](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/offset-position)

## Examples

### Setting initial offset-position for an offset-path

In this example, the [offset-path](Web-CSS-Reference-Properties-offset-path--b984c67869.md) property is used to define the path along which the `cyan` element should move. The value of the [path()](Web-CSS-Reference-Values-basic-shape-path--4903cc708d.md) CSS function is an [SVG data path](../web-svg/Web-SVG-Reference-Attribute-d--44968ae390.md) that describes a curved path. The element moves along this curved path during the `move` animation.

#### HTML

```html
<div id="wrap">
  <div id="motion-demo"></div>
</div>
```

#### CSS

```css hidden
#wrap {
  width: 260px;
  height: 160px;
  border: 1px dashed black;
}
```

```css
#motion-demo {
  offset-path: path("M20,20 C20,100 200,0 200,100");
  offset-position: left top;
  animation: move 3000ms infinite alternate ease-in-out;
  width: 40px;
  height: 40px;
  background: cyan;
}

@keyframes move {
  0%,
  20% {
    offset-distance: 0%;
  }
  80%,
  100% {
    offset-distance: 100%;
  }
}
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/offset-position)

### Comparing various offset starting positions

This example visually compares various initial offset starting position of an element when [ray()](Web-CSS-Reference-Values-ray--24dc553255.md) is used to specify a value for the [offset-path](Web-CSS-Reference-Properties-offset-path--b984c67869.md) property. The number inside the element box indicates the element to which CSS is applied as well as the element's anchor point.

```html hidden
<div class="wrap">
  <div class="box">0</div>
  <div class="box box0">0</div>
  <pre>
    offset-position: normal;
    /* No offset-path specified */
  </pre>
</div>

<div class="wrap">
  <div class="box">0</div>
  <div class="box box1">1</div>
  <pre>
    offset-position: normal;
    offset-path: ray(0deg);
  </pre>
</div>

<div class="wrap">
  <div class="box">0</div>
  <div class="box box2">2</div>
  <pre>
    offset-position: auto;
    offset-path: ray(0deg);
  </pre>
</div>

<div class="wrap">
  <div class="box">0</div>
  <div class="box box3">3</div>
  <pre>
    offset-position: left top;
    offset-path: ray(0deg);
  </pre>
</div>

<div class="wrap">
  <div class="box">0</div>
  <div class="box box4">4</div>
  <pre>
    offset-position: 30% 70%;
    offset-path: ray(120deg);
  </pre>
</div>
```

```css hidden
.wrap {
  position: relative;
  width: 80vw;
  height: 120px;
  border: 1px solid black;
  margin: 0 2em 4em 5em;
  text-align: center;
}

pre {
  font-size: 1em;
  text-align: right;
  padding-right: 10px;
  line-height: 1em;
}

.box {
  display: flex;
  justify-content: center;
  align-items: center;
  width: 50px;
  height: 50px;
}

.box + .box {
  opacity: 1;
}
```

```css
.box {
  background-color: green;
  border-top: 6px dashed white;
  background-clip: border-box;
  position: absolute;
  top: 20px;
  left: 20px;
  opacity: 20%;
  color: white;
}

.box0 {
  offset-position: normal;
}

.box1 {
  offset-position: normal;
  offset-path: ray(0deg);
}

.box2 {
  offset-position: auto;
  offset-path: ray(0deg);
}

.box3 {
  offset-position: left top;
  offset-path: ray(0deg);
}

.box4 {
  offset-position: 30% 70%;
  offset-path: ray(120deg);
}
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/offset-position)

In `box0`, the absence of the `offset-path` property means that an `offset-position` of either `normal` or `auto` has no effect. When `offset-position` is `normal`, the ray starts at the center of the containing block (i.e., `50% 50%`). This is the default starting position of an offset path and is used when no `offset-position` is specified. Notice the difference between offset starting positions `auto` and `left top`. The value `auto` aligns the element's anchor point to its own top-left corner, whereas the value `left top` aligns the element's anchor point to the top-left corner of the containing block.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/offset-position)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/offset-position)

## See also

- [offset](Web-CSS-Reference-Properties-offset--10af38a227.md)
- [offset-anchor](Web-CSS-Reference-Properties-offset-anchor--0c8f89a2d7.md)
- [offset-distance](https://developer.mozilla.org/en-US/docs/Web/CSS/offset-distance)
- [offset-path](Web-CSS-Reference-Properties-offset-path--b984c67869.md)
- [offset-rotate](https://developer.mozilla.org/en-US/docs/Web/CSS/offset-rotate)
