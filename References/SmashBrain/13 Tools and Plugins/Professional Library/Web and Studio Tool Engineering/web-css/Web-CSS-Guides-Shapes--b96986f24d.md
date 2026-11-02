---
title: MDN — CSS shapes
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Shapes
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 86a0e2563f7ed6a8a1824a2381b58c62a3f6e48fb99d4dc467db3bf0a3c6e3f5
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 457
---

# MDN — CSS shapes

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSS backgrounds and borders](Web-CSS-Guides-Backgrounds_and_borders--4e4f6dd022.md) · [CSS borders and box decorations](Web-CSS-Guides-Borders_and_box_decorations--5d55fa2ffa.md) · [CSS box model](Web-CSS-Guides-Box_model--e33c7bade5.md) · [CSS masking](Web-CSS-Guides-Masking--230fb34606.md) · [CSS motion path](Web-CSS-Guides-Motion_path--0a7aba4c1d.md) · [Shapes from box values](Web-CSS-Guides-Shapes-From_box_values--5ed40a0815.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Shapes) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/guides/shapes/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/guides/shapes/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-module`
- spec-urls: `['https://drafts.csswg.org/css-shapes-1/', 'https://drafts.csswg.org/css-shapes-2/']`

## Reference text

The **CSS shapes** module describes geometric shapes. It also defines CSS properties that can use the shapes to control the geometry of an element's float area; this area can then be applied to exclusions, or specify an element's content area.

The specification defines several ways to create shapes. Content can be wrapped around or within a shape rather than following the default rectangle shape of the element's box.

Shapes define geometries that can be used as CSS values. This module provides functions for creating ellipses, polygons, and arbitrary geometries. Other CSS modules can make use of shapes defined in this specification, including [CSS motion path](Web-CSS-Guides-Motion_path--0a7aba4c1d.md) and [CSS masking](Web-CSS-Guides-Masking--230fb34606.md).

## CSS shapes in action

The example below shows an image that has been floated left, and the `shape-outside` property applied with a value of `circle(50%)`. This creates a circle shape, and the content wrapping the float now wraps around that shape. This changes the length of the wrapping text's line boxes. You can click "Play" to edit the code in the MDN Playground.

```html live-sample___circle hidden
<div class="box">
  <img
    alt="A hot air balloon"
    src="https://mdn.github.io/shared-assets/images/examples/round-balloon.png" />
  <p>
    One November night in the year 1782, so the story runs, two brothers sat
    over their winter fire in the little French town of Annonay, watching the
    grey smoke-wreaths from the hearth curl up the wide chimney. Their names
    were Stephen and Joseph Montgolfier, they were papermakers by trade, and
    were noted as possessing thoughtful minds and a deep interest in all
    scientific knowledge and new discovery. Before that night—a memorable night,
    as it was to prove—hundreds of millions of people had watched the rising
    smoke-wreaths of their fires without drawing any special inspiration from
    the fact.
  </p>
</div>
```

```css live-sample___circle hidden
body {
  font: 1.2em / 1.5 sans-serif;
}
img {
  float: left;
  shape-outside: circle(50%);
}
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Shapes)

## Reference

### Properties

- [shape-image-threshold](Web-CSS-Reference-Properties-shape-image-threshold--26bec7f7a2.md)
- [shape-margin](https://developer.mozilla.org/en-US/docs/Web/CSS/shape-margin)
- [shape-outside](Web-CSS-Reference-Properties-shape-outside--261add7bfb.md)

The CSS shapes module also introduces the `shape-inside` and `shape-padding` properties. Currently, no browsers support these features.

### Data types

- [basic-shape](Web-CSS-Reference-Values-basic-shape--66ab761de4.md)

### Functions

- [circle()](Web-CSS-Reference-Values-basic-shape-circle--18f67faa54.md)
- [ellipse()](Web-CSS-Reference-Values-basic-shape-ellipse--e27fb6878a.md)
- [inset()](Web-CSS-Reference-Values-basic-shape-inset--9318927819.md)
- [path()](Web-CSS-Reference-Values-basic-shape-path--4903cc708d.md)
- [polygon()](Web-CSS-Reference-Values-basic-shape-polygon--fab363ef36.md)
- [rect()](Web-CSS-Reference-Values-basic-shape-rect--bc5fefa9fe.md)
- [shape()](Web-CSS-Reference-Values-basic-shape-shape--b26ee20217.md)
- [xywh()](Web-CSS-Reference-Values-basic-shape-xywh--91a48a1255.md)

### Terms

- [Reference box](Web-CSS-Guides-Shapes-Using_shape-outside--3bd630745f.md)

## Guides

- [Overview of shapes](Web-CSS-Guides-Shapes-Overview--34f3f7a42b.md)
  - : Defining basic shapes with the `shape-margin` and `clip-path` properties, and debugging basic shapes with
    Developer Tools.

- [Shapes from box values](Web-CSS-Guides-Shapes-From_box_values--5ed40a0815.md)
  - : Using `border-radius` curvatures and CSS box model values to create shapes.

- [Basic shapes with `shape-outside`](Web-CSS-Guides-Shapes-Using_shape-outside--3bd630745f.md)
  - : Creating rectangles, circles, ellipses, and polygons with CSS shapes, the reference box, and the `shape-outside` property.

- [Shapes from images](Web-CSS-Guides-Shapes-From_images--75b8db6e33.md)
  - : Creating shapes from semi-transparent image files and CSS Gradients.

## Related concepts

[CSS motion path](Web-CSS-Guides-Motion_path--0a7aba4c1d.md) module

- [offset](Web-CSS-Reference-Properties-offset--10af38a227.md)
- [offset-anchor](Web-CSS-Reference-Properties-offset-anchor--0c8f89a2d7.md)
- [offset-distance](https://developer.mozilla.org/en-US/docs/Web/CSS/offset-distance)
- [offset-path](Web-CSS-Reference-Properties-offset-path--b984c67869.md)
- [offset-position](Web-CSS-Reference-Properties-offset-position--10d76e87bc.md)
- [offset-rotate](https://developer.mozilla.org/en-US/docs/Web/CSS/offset-rotate)
- [ray](Web-CSS-Reference-Values-ray--24dc553255.md) function

[CSS masking](Web-CSS-Guides-Masking--230fb34606.md) module

- [clip](https://developer.mozilla.org/en-US/docs/Web/CSS/clip)
- [clip-path](Web-CSS-Reference-Properties-clip-path--9a10446fa0.md)
- [clip-rule](../web-svg/Web-SVG-Reference-Attribute-clip-rule--be7f96da34.md)
- [mask](Web-CSS-Reference-Properties-mask--77707bece2.md)
- [mask-origin](Web-CSS-Reference-Properties-mask-origin--590c140d46.md)
- [mask-position](Web-CSS-Reference-Properties-mask-position--95ae8a9aee.md)

[CSS backgrounds and borders](Web-CSS-Guides-Backgrounds_and_borders--4e4f6dd022.md) module

- [border-radius](Web-CSS-Reference-Properties-border-radius--c4dc916bf2.md) shorthand

[CSS borders and box decorations](Web-CSS-Guides-Borders_and_box_decorations--5d55fa2ffa.md) module

- [border-shape](Web-CSS-Reference-Properties-border-shape--3d7523f978.md)

[CSS box model](Web-CSS-Guides-Box_model--e33c7bade5.md) module

- [box-edge](Web-CSS-Reference-Values-box-edge--682fba4562.md) data type

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Shapes)

## See also

- [Shape generator](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Shapes/Shape_generator)
- [CSS Shapes resources](https://codepen.io/KristopherVanSant/post/css-shapes-resources)
- [CSS Shapes 101](https://alistapart.com/article/css-shapes-101/) via alistapart.com (2014)
- [Creating non-rectangular layouts with CSS Shapes](https://www.sarasoueidan.com/blog/css-shapes/) via sarasoueidan.com (2013)
- [How to use CSS Shapes in your web design](https://webdesign.tutsplus.com/how-to-use-css-shapes-in-your-web-design--cms-27498t) via tutsplus.com (2016)
- [Edit CSS shapes with the shape path editor](https://firefox-source-docs.mozilla.org/devtools-user/page_inspector/how_to/edit_css_shapes/index.html) via mozilla.org (2018) ([Video](https://www.youtube.com/watch?v=u9bDe3Bw0sA))
