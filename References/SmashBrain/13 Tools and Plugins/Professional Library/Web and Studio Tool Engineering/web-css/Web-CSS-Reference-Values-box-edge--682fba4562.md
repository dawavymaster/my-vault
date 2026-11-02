---
title: MDN — `<box-edge>` CSS type
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/box-edge
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 727151820c3620e992cb350f9dfa7dadf262ad2f6553ca5a6a3e72d5f4489452
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 773
---

# MDN — `<box-edge>` CSS type

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Coordinate systems](../web-api/Web-API-CSSOM_view_API-Coordinate_systems--2f5008cfdd.md) · [CSS box model](Web-CSS-Guides-Box_model--e33c7bade5.md) · [Introduction to the CSS box model](Web-CSS-Guides-Box_model-Introduction--10bf19c076.md) · [`background-clip` CSS property](Web-CSS-Reference-Properties-background-clip--aebda4e9b7.md) · [`border-radius` CSS property](Web-CSS-Reference-Properties-border-radius--c4dc916bf2.md) · [`border-shape` CSS property](Web-CSS-Reference-Properties-border-shape--3d7523f978.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/box-edge) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/values/box-edge/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/values/box-edge/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-type`
- spec-urls: `https://drafts.csswg.org/css-box-4/#keywords`

## Reference text

The **`<box-edge>`** value types represent a [box edge](Web-CSS-Guides-Box_model-Introduction--10bf19c076.md) keyword, such as [`content-box`](#content-box) and [`border-box`](#border-box). The box-edge keywords are used to define different aspects of an element's box model and how elements are positioned and rendered on screen.

The box-edge keywords are the components of, but not limited to, the data types `<visual-box>`, `<layout-box>`, `<paint-box>`, `<coord-box>`, and `<geometry-box>`. These types are applied to properties such as [transform-box](Web-CSS-Reference-Properties-transform-box--46fa0d1cea.md) and [background-clip](Web-CSS-Reference-Properties-background-clip--aebda4e9b7.md).

## Syntax

```plain
<visual-box> = content-box | padding-box | border-box /* the three <box> values */
<layout-box> or <shape-box> = <visual-box> | margin-box
<paint-box> = <visual-box> | fill-box | stroke-box
<coord-box> = <paint-box> | fill-box | stroke-box | view-box
<geometry-box> = <shape-box> | fill-box | stroke-box | view-box
```

### Values

A `<box-edge>` can be of the type `<visual-box>`, `<layout-box>`, `<paint-box>`, `<coord-box>`, or `<geometry-box>`.

- `<visual-box>`
  - : Refers to the rectangular box generated for an element as seen by a user on a web page. It includes the element's content, padding, and border. Also referred to as `<box>`, this value excludes the margin area. This value type is used for the [background-clip](Web-CSS-Reference-Properties-background-clip--aebda4e9b7.md) and [overflow-clip-margin](https://developer.mozilla.org/en-US/docs/Web/CSS/overflow-clip-margin) properties.

- `<layout-box>`
  - : Refers to the space occupied by an element, including its content, padding, border, and margin. This value type is used for layout and positioning purposes. Also referred to as `<shape-box>`, this value type is used for the [shape-outside](Web-CSS-Reference-Properties-shape-outside--261add7bfb.md) property.

- `<paint-box>`
  - : Refers to the area within the layout box that is used to visually render the content. This includes the area where the element's background and borders are painted. As an element's paintable area does not include its margins, this value excludes `margin-box`.

- `<coord-box>`
  - : Refers to the coordinate box used for positioning and sizing an element within its parent container. It is used to control how content flows around the edges of the box. It excludes the margin area. This value type is used for the [offset-path](Web-CSS-Reference-Properties-offset-path--b984c67869.md) property.

- `<geometry-box>`
  - : Defines the reference box for a [basic shape](Web-CSS-Reference-Values-basic-shape--66ab761de4.md), or if specified by itself, causes the edges of the specified box, including any corner shaping (such as a [border-radius](Web-CSS-Reference-Properties-border-radius--c4dc916bf2.md)), to be the clipping path. This value type is used for the [clip-path](Web-CSS-Reference-Properties-clip-path--9a10446fa0.md), [mask-clip](Web-CSS-Reference-Properties-mask-clip--be4dd00897.md), and [mask-origin](Web-CSS-Reference-Properties-mask-origin--590c140d46.md) properties and the SVG [clip-path](../web-svg/Web-SVG-Reference-Attribute-clip-path--513ef0fb7a.md) attribute; it is also used as part of the [border-shape](Web-CSS-Reference-Properties-border-shape--3d7523f978.md) property values.

### Keywords

The `<box-edge>` keywords are defined as follows:

- `content-box`
  - : Refers to the outer edge of the box's content area. The content box is the innermost box. The content area contains the actual content, such as text, images, or other HTML elements. In SVG, this value is treated as `fill-box`.

- `padding-box`
  - : Refers to the outer edge of the padding of the box. If there is no padding on a side, then the value is the same as `content-box`. In SVG, `padding-box` is treated as `fill-box`. The padding area surrounds the content area, starting at the outer edge of the content box.

- `border-box`
  - : Refers to the outer edge of the border of the box. If there is no border on a side, then the value is the same as `padding-box`. In SVG, `border-box` is treated as `stroke-box`. The border area surrounds the padding area, starting at the outer edge of the padding box.

- `half-border-box`
  - : Refers to a box shape that traverses the center of the border region; the inner half of the border region is inside the shape, and the outer half of the border region is outside the shape.

- `margin-box`
  - : Refers to the outer edge of the margin of the box. If there is no margin on a side, then the value is the same as `border-box`. In SVG, `margin-box` is treated as `stroke-box`.

- `fill-box`
  - : Refers to the object bounding box in SVG. In CSS, `fill-box` is treated as `content-box`. It is used to wrap the content around the edges defined by the `coord-box` values.

- `stroke-box`
  - : Refers to the stroke bounding box in SVG. In CSS, `stroke-box` is treated as `border-box`. It is used to define the shape of the element when strokes are applied.

- `view-box`
  - : Refers to the nearest SVG viewport element's origin box. The origin box is a rectangle with the width and height of the initial SVG user coordinate system established by the [viewBox](../web-svg/Web-SVG-Reference-Attribute-viewBox--287a30fbd3.md) attribute for that element. The origin box is positioned such that its top left corner is anchored at the [coordinate system](../web-api/Web-API-CSSOM_view_API-Coordinate_systems--2f5008cfdd.md) origin. In CSS, `view-box` is treated as `border-box`.
    > [!NOTE]
    > When the SVG viewport is not anchored at the origin, the origin box does not correspond to the SVG viewport.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/box-edge)

## See also

- [CSS box model](Web-CSS-Guides-Box_model--e33c7bade5.md) module
