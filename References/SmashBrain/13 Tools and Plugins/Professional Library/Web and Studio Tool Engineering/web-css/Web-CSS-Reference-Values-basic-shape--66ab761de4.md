---
title: MDN — `<basic-shape>` CSS type
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/basic-shape
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 47bbe9d9dbbfc545e435447e0ed71eaf3c6bf6604d44a0ac79c875b410da30cf
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 1862
---

# MDN — `<basic-shape>` CSS type

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Interpolation](../glossary/Glossary-Interpolation--ea50b2bff0.md) · [CSS: Cascading Style Sheets](Web-CSS--2f6ea8623d.md) · [CSS masking](Web-CSS-Guides-Masking--230fb34606.md) · [Introduction to CSS masking](Web-CSS-Guides-Masking-Introduction--96d8c23d7a.md) · [CSS shapes](Web-CSS-Guides-Shapes--b96986f24d.md) · [Overview of shapes](Web-CSS-Guides-Shapes-Overview--34f3f7a42b.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/basic-shape) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/values/basic-shape/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/values/basic-shape/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-type`
- browser-compat: `css.types.basic-shape`

## Reference text

The **`<basic-shape>`** [CSS](Web-CSS--2f6ea8623d.md) [data type](Web-CSS-Reference-Values-Data_types--2bc94b08f9.md) represents a shape used in the [border-shape](Web-CSS-Reference-Properties-border-shape--3d7523f978.md), [clip-path](Web-CSS-Reference-Properties-clip-path--9a10446fa0.md), [offset-path](Web-CSS-Reference-Properties-offset-path--b984c67869.md), and [shape-outside](Web-CSS-Reference-Properties-shape-outside--261add7bfb.md) properties.

[MDN InteractiveExample — CSS Demo: &lt;basic-shape&gt;](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/basic-shape)

```css interactive-example-choice
clip-path: inset(22% 12% 15px 35px);
```

```css interactive-example-choice
clip-path: circle(6rem at 12rem 8rem);
```

```css interactive-example-choice
clip-path: ellipse(115px 55px at 50% 40%);
```

```css interactive-example-choice
clip-path: polygon(
  50% 2.4%,
  34.5% 33.8%,
  0% 38.8%,
  25% 63.1%,
  19.1% 97.6%,
  50% 81.3%,
  80.9% 97.6%,
  75% 63.1%,
  100% 38.8%,
  65.5% 33.8%
);
```

```css interactive-example-choice
clip-path: path("M 50,245 A 160,160 0,0,1 360,120 z");
```

```html interactive-example
<section class="default-example" id="default-example">
  <div class="transition-all" id="example-element"></div>
</section>
```

```css interactive-example
#default-example {
  background: #ffee99;
}

#example-element {
  background: linear-gradient(to bottom right, #ff5522, #0055ff);
  width: 100%;
  height: 100%;
}
```

## Syntax

The `<basic-shape>` data type is used to create basic shapes including rectangles by [container inset](#syntax_for_rectangles_by_container_insets), by [coordinate distance](#syntax_for_rectangles_by_distance), or by [set dimensions](#syntax_for_rectangles_with_dimensions), [circles](#syntax_for_circles), [ellipses](#syntax_for_ellipses), [polygons](#syntax_for_polygons), [paths](#syntax_for_paths), and [author created shapes](#syntax_for_shapes). These basic shapes are defined using one `<basic_shape>` CSS functions, with each value requiring a parameter that follows the shape's function-specific syntax.

### Common parameters

The parameters common across the syntax of some basic shape functions include:

- `round <'border-radius'>`
  - : Defines rounded corners for [rectangles by container insets](#syntax_for_rectangles_by_container_insets), [rectangles by distance](#syntax_for_rectangles_by_distance), and [rectangles with dimensions](#syntax_for_rectangles_with_dimensions) using the same syntax as the CSS [border-radius](Web-CSS-Reference-Properties-border-radius--c4dc916bf2.md) shorthand property.

- `<shape-radius>`
  - : Defines the radius for a [circle](#syntax_for_circles) or an [ellipse](#syntax_for_ellipses). Valid values include [length](Web-CSS-Reference-Values-length--3aea6e399e.md), [percentage](Web-CSS-Reference-Values-percentage--0da59b43b6.md), `closest-side` (the default), `farthest-side`, `closest-corner`, and `farthest-corner`. Negative values are invalid.

    The `closest-side` keyword value uses the length from the center of the shape to the closest side of the reference box to create the radius length. The `farthest-side` keyword value uses the length from the center of the shape to the farthest side of the reference box.
    Similarly, the `closest-corner` and `farthest-corner` use the length from the center of the shape to the closest and farthest corners, respectively.

- `<position>`
  - : Defines the center [&lt;position&gt;](Web-CSS-Reference-Properties-position--eb23718820.md) of a [circle](#syntax_for_circles) or an [ellipse](#syntax_for_ellipses). It defaults to `center` if omitted.

- `<fill-rule>`
  - : Sets the [fill-rule](../web-svg/Web-SVG-Reference-Attribute-fill-rule--b7df4df0b9.md) that is used to determine how the interior of the shape defined by the basic shapes [polygon](#syntax_for_polygons), [path](#syntax_for_paths), and [shape](#syntax_for_shapes) is to be filled. Possible values are `nonzero` (the default) and `evenodd`.

    > [!NOTE]
    > `<fill-rule>` is not supported in [offset-path](Web-CSS-Reference-Properties-offset-path--b984c67869.md) and using it invalidates the property.

### Syntax for rectangles: `<basic-shape-rect>`

The `<basic-shape-rect>` type, a subset of the `<basic-shape>` type, represents the basic-shape functions limited to creating rectangles, including [inset()](Web-CSS-Reference-Values-basic-shape-inset--9318927819.md), [rect()](Web-CSS-Reference-Values-basic-shape-rect--bc5fefa9fe.md), and [xywh()](Web-CSS-Reference-Values-basic-shape-xywh--91a48a1255.md).

The [`polygon()`](Web-CSS-Reference-Values-basic-shape-polygon--fab363ef36.md), [`path()`](Web-CSS-Reference-Values-basic-shape-path--4903cc708d.md), and [`shape()`](Web-CSS-Reference-Values-basic-shape-shape--b26ee20217.md) functions can also be used to create rectangles, but are not limited to only four-sided, right-angled shapes.

#### Syntax for rectangles by container insets

The [inset()](Web-CSS-Reference-Values-basic-shape-inset--9318927819.md) function creates an inset rectangle, with its size defined by the offset distance of each of the four sides of its container and, optionally, rounded corners.

```plain
inset( <length-percentage>{1,4} [ round <'border-radius'> ]? )
```

When all of the first four arguments are supplied, they represent the top, right, bottom, and left offsets from the reference box inward that define the position of the edges of the inset rectangle. These arguments follow the syntax of the [margin](Web-CSS-Reference-Properties-margin--6cbf8101cb.md) shorthand, which lets you set all four insets with one, two, three, or four values.

If a pair of insets for a dimension adds up to more than 100% of that dimension, both values are proportionally reduced so their sum equals 100%. For example, the value `inset(90% 10% 60% 10%)` has a top inset of `90%` and a bottom inset of `60%`. These values are reduced proportionally to `inset(60% 10% 40% 10%)`. Shapes such as this, that enclose no area and have no [shape-margin](https://developer.mozilla.org/en-US/docs/Web/CSS/shape-margin), do not affect wrapping.

#### Syntax for rectangles by distance

The [rect()](Web-CSS-Reference-Values-basic-shape-rect--bc5fefa9fe.md) function defines a rectangle using the specified distances from the top and left edges of the reference box, with optional rounded corners.

```plain
rect( [ <length-percentage> | auto ]{4} [ round <'border-radius'> ]? )
```

When using the `rect()` function, you do not define the width and height of the rectangle. Instead, you specify four values to create the rectangle, with its dimensions determined by the size of the reference box and the four offset values. Each value can be either a [length](Web-CSS-Reference-Values-length--3aea6e399e.md), a [percentage](Web-CSS-Reference-Values-percentage--0da59b43b6.md), or the keyword `auto`. The `auto` keyword is interpreted as `0%` for the top and left values and as `100%` for the bottom and right values.

#### Syntax for rectangles with dimensions

The [xywh()](Web-CSS-Reference-Values-basic-shape-xywh--91a48a1255.md) function defines a rectangle located at the specified distances from the left (`x`) and top (`y`) edges of the reference box and sized by the specified width (`w`) and height (`h`) of the rectangle, in that order, with optional rounded corners.

```plain
xywh( <length-percentage>{2} <length-percentage [0,∞]>{2} [ round <'border-radius'> ]? )
```

### Syntax for circles

The [circle()](Web-CSS-Reference-Values-basic-shape-circle--18f67faa54.md) function defines a circle using a radius and a position.

```plain
circle( <shape-radius>? [ at <position> ]? )
```

The `<shape-radius>` argument represents the radius of the circle defined as either a [length](Web-CSS-Reference-Values-length--3aea6e399e.md) or a [percentage](Web-CSS-Reference-Values-percentage--0da59b43b6.md). A percentage value here is resolved from the used width and height of the reference box as `sqrt(width^2+height^2)/sqrt(2)`. If omitted, the radius is defined by `closest-side`.

### Syntax for ellipses

The [ellipse()](Web-CSS-Reference-Values-basic-shape-ellipse--e27fb6878a.md) function defines an ellipse using two radii and a position.

```plain
ellipse( [ <shape-radius>{2} ]? [ at <position> ]? )
```

The `<shape-radius>` arguments represent _rx_ and _ry_, the x-axis and y-axis radii of the ellipse, in that order. These values are specified as either a [length](Web-CSS-Reference-Values-length--3aea6e399e.md) or a [percentage](Web-CSS-Reference-Values-percentage--0da59b43b6.md). Percentage values here are resolved against the used width (for the rx value) and the used height (for the ry value) of the reference box. If only one radius value is provided, the `ellipse()` shape function is invalid. If no value is provided, `50% 50%` is used.

### Syntax for polygons

The [polygon()](Web-CSS-Reference-Values-basic-shape-polygon--fab363ef36.md) function defines a polygon using a set of comma-separated coordinate pairs, optionally preceded by an SVG [fill-rule](../web-svg/Web-SVG-Reference-Attribute-fill-rule--b7df4df0b9.md), a corner-rounding parameter, or both.

```plain
polygon( <'fill-rule'>? [ round <length> ]? , [ <length-percentage> <length-percentage> ]# )
```

The optional first parameter can contain one or both of the following, separated by a space:

- An SVG [fill-rule](../web-svg/Web-SVG-Reference-Attribute-fill-rule--b7df4df0b9.md) value, either `nonzero` or `evenodd`, specifying the algorithm used to fill the polygon shape.
- The keyword [`round`](Web-CSS-Reference-Values-basic-shape-polygon--fab363ef36.md) followed by a [length](Web-CSS-Reference-Values-length--3aea6e399e.md) value, separated by a space. This specifies that the polygon should have rounded corners, with the `<length>` specifying the corner radius.

Each coordinate pair consists of two space-separated `<length-percentage>` values. These values represent the x- and y-axis coordinates of a polygon vertex.

### Syntax for paths

The [path()](Web-CSS-Reference-Values-basic-shape-path--4903cc708d.md) function defines a shape using an SVG [fill-rule](../web-svg/Web-SVG-Reference-Attribute-fill-rule--b7df4df0b9.md) and an SVG [path definition](../web-svg/Web-SVG-Reference-Attribute-d--44968ae390.md).

```plain
path( <'fill-rule'>? , <string> )
```

The required `<string>` is an [SVG path](../web-svg/Web-SVG-Reference-Attribute-d--44968ae390.md) as a quoted string. The `path()` function is not a valid [shape-outside](Web-CSS-Reference-Properties-shape-outside--261add7bfb.md) property value.

### Syntax for shapes

The [shape()](Web-CSS-Reference-Values-basic-shape-shape--b26ee20217.md) function defines a shape using an initial starting point and a series of shape commands.

```plain
shape( <'fill-rule'>? from <coordinate-pair> , <shape-command># )
```

The `from <coordinate-pair>` parameter represents the starting point for the first shape command, and `<shape-command>` defines one or more shape commands, which are similar to the [SVG path commands](../web-svg/Web-SVG-Reference-Attribute-d--44968ae390.md). The `shape()` function is not a valid [shape-outside](Web-CSS-Reference-Properties-shape-outside--261add7bfb.md) property value.

## Description

When creating a shape, the reference box is defined by the property that uses `<basic-shape>` values. The coordinate system for the shape has its origin at the top-left corner of the element's margin box by default, with the x-axis running to the right and the y-axis running downwards. All the lengths expressed in percentages are resolved from the dimensions of the reference box.

The default reference box is the [`margin-box`](Web-CSS-Reference-Values-box-edge--682fba4562.md), as demonstrated in the image below. The image shows a circle created using `shape-outside: circle(50%)`, highlighting the different parts of the box model as seen in a browser's Developer Tools. The shape here is defined with reference to the margin-box.

[Source image: An image showing a circle inspected with the Firefox DevTools Shape Inspector. The different parts of the box model are highlighted.](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/basic-shape/shapes-reference-box.png)

### Computed values of basic shapes

The values in a `<basic-shape>` function are computed as specified, with the following additional considerations:

- For any omitted values, their defaults are used.
- A [&lt;position&gt;](Web-CSS-Reference-Values-position_value--924226a8db.md) value in `circle()` or `ellipse()` is computed as a pair of offsets from the top left corner of the reference box: the first offset is horizontal, and the second is vertical. Each offset is specified as a [length-percentage](https://developer.mozilla.org/en-US/docs/Web/CSS/length-percentage) value.
- A [`<border-radius>`](Web-CSS-Reference-Properties-border-radius--c4dc916bf2.md) value in `inset()` is expanded into a list of eight values, each either a [length](Web-CSS-Reference-Values-length--3aea6e399e.md) or a [percentage](Web-CSS-Reference-Values-percentage--0da59b43b6.md).
- [inset()](Web-CSS-Reference-Values-basic-shape-inset--9318927819.md), [rect()](Web-CSS-Reference-Values-basic-shape-rect--bc5fefa9fe.md), and [xywh()](Web-CSS-Reference-Values-basic-shape-xywh--91a48a1255.md) functions compute to the equivalent `inset()` function.

### Interpolation of basic shapes

When animating between two `<basic-shape>` functions, the [interpolation](../glossary/Glossary-Interpolation--ea50b2bff0.md) rules listed below are followed. The parameter values of each `<basic-shape>` function form a list. For interpolation to occur between two shapes, both shapes must use the same reference box and the number and type of values in both `<basic-shape>` lists must match.

Each value in the lists of the two `<basic-shape>` functions is interpolated based on its computed value as a [number](Web-CSS-Reference-Values-number--b3ba697ee0.md), [length](Web-CSS-Reference-Values-length--3aea6e399e.md), [percentage](Web-CSS-Reference-Values-percentage--0da59b43b6.md), [angle](Web-CSS-Reference-Values-angle--351b81e429.md), or [calc()](Web-CSS-Reference-Values-calc--245cca13e0.md) where possible. Interpolation can still occur if the values are not one of those data types but are identical between the two interpolating basic shape functions, such as `nonzero`.

- **Both shapes are of type `ellipse()` or type `circle()`**: Interpolation is applied between each corresponding value if their radii are specified as either a [length](Web-CSS-Reference-Values-length--3aea6e399e.md) or a [percentage](Web-CSS-Reference-Values-percentage--0da59b43b6.md) (rather than keywords such as `closest-side` or `farthest-side`).

- **Both shapes are of type `inset()`**: Interpolation is applied between each corresponding value.

- **Both shapes are of type `polygon()`**: Interpolation is applied between each corresponding value if they use the same `<fill-rule>` and have the same number of comma-separated coordinate pairs.

- **Both shapes are of type `path()`**: Interpolation is applied to each parameter as a [&lt;number&gt;](Web-CSS-Reference-Values-number--b3ba697ee0.md) if the path strings in both the shapes match the number, type, and sequence of [path data commands](../web-svg/Web-SVG-Reference-Attribute-d--44968ae390.md).

- **Both shapes are of type `shape()`**: Interpolation is applied between each corresponding value if they have the identical command keyword and use the same `<by-to>` keyword. If `shape()` is used in the [clip-path](Web-CSS-Reference-Properties-clip-path--9a10446fa0.md) property, the two shapes interpolate if they also have the same `<fill-rule>`.
  - If they use the `<curve-command>` or the `<smooth-command>`, the number of control points must match for interpolation.

  - If they use the `<arc-command>` with different `<arc-sweep>` directions, the interpolated result goes clockwise (`cw`). If they use different `<arc-size>` keywords, the size is interpolated using the `large` value.

- **One shape is of type `path()` and the other is of type `shape()`**: Interpolation is applied between each corresponding value if the list of path data commands is identical in number as well as sequence. The interpolated shape is a `shape()` function, maintaining the same list of path data commands.

In all other cases, no interpolation occurs and the animation is discrete.

## Examples

### Animated polygon

In this example, we use the [@keyframes](Web-CSS-Reference-At-rules--keyframes--e7aae5152e.md) at-rule to animate a clip path between two polygons. Note that both polygons have the same number of vertices, which is necessary for this type of animation to work.

#### HTML

```html
<div></div>
```

#### CSS

```css
div {
  width: 300px;
  height: 300px;
  background: repeating-linear-gradient(red, orange 50px);
  clip-path: polygon(
    50% 0%,
    60% 40%,
    100% 50%,
    60% 60%,
    50% 100%,
    40% 60%,
    0% 50%,
    40% 40%
  );
  animation: 4s poly infinite alternate ease-in-out;
  margin: 10px auto;
}

@keyframes poly {
  from {
    clip-path: polygon(
      50% 0%,
      60% 40%,
      100% 50%,
      60% 60%,
      50% 100%,
      40% 60%,
      0% 50%,
      40% 40%
    );
  }

  to {
    clip-path: polygon(
      50% 30%,
      100% 0%,
      70% 50%,
      100% 100%,
      50% 70%,
      0% 100%,
      30% 50%,
      0% 0%
    );
  }
}
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/basic-shape)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/basic-shape)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/basic-shape)

## See also

- Properties that use this data type: [border-shape](Web-CSS-Reference-Properties-border-shape--3d7523f978.md), [clip-path](Web-CSS-Reference-Properties-clip-path--9a10446fa0.md), [offset-path](Web-CSS-Reference-Properties-offset-path--b984c67869.md), [shape-outside](Web-CSS-Reference-Properties-shape-outside--261add7bfb.md)
- SVG shape elements: [circle](../web-svg/Web-SVG-Reference-Element-circle--f7e216ea62.md), [ellipse](../web-svg/Web-SVG-Reference-Element-ellipse--bc63be7a7a.md), [line](../web-svg/Web-SVG-Reference-Element-line--47945d4044.md), [polygon](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/polygon), [polyline](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/polyline), [rect](../web-svg/Web-SVG-Reference-Element-rect--d2d983ef69.md)
- [Overview of CSS shapes](Web-CSS-Guides-Shapes-Overview--34f3f7a42b.md)
- [CSS shapes](Web-CSS-Guides-Shapes--b96986f24d.md) module
- [Introduction to CSS masking](Web-CSS-Guides-Masking-Introduction--96d8c23d7a.md)
- [CSS masking](Web-CSS-Guides-Masking--230fb34606.md) module
- [Edit shape paths in Firefox developer tools](https://firefox-source-docs.mozilla.org/devtools-user/page_inspector/how_to/edit_css_shapes/index.html)
