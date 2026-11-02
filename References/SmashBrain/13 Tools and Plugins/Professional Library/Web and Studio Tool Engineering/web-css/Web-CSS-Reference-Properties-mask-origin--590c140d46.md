---
title: MDN — `mask-origin` CSS property
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/mask-origin
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 2058375c7d5879e4b63ed94e0f0eecdd5b57e95a0dcb524980811c9f10b06b33
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 964
---

# MDN — `mask-origin` CSS property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSS: Cascading Style Sheets](Web-CSS--2f6ea8623d.md) · [CSS masking](Web-CSS-Guides-Masking--230fb34606.md) · [Introduction to CSS masking](Web-CSS-Guides-Masking-Introduction--96d8c23d7a.md) · [CSS mask properties](Web-CSS-Guides-Masking-Mask_properties--979795049f.md) · [Declaring multiple masks](Web-CSS-Guides-Masking-Multiple_masks--d3ff8b80ea.md) · [Shapes from box values](Web-CSS-Guides-Shapes-From_box_values--5ed40a0815.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/mask-origin) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/mask-origin/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/mask-origin/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-property`
- browser-compat: `css.properties.mask-origin`

## Reference text

The **`mask-origin`** [CSS](Web-CSS--2f6ea8623d.md) property sets the origin of a mask. This property determines the mask positioning area: the area within which a mask image is positioned. HTML elements can have masks contained within their content border box, padding box, or content box, whereas SVG elements (which don't have the associated CSS layout boxes) can have masks contained inside their fill, stroke, or view box.
For elements rendered as multiple boxes, such as a [span](../web-html/Web-HTML-Reference-Elements-span--e51ef2d8e2.md) of text that spans more than one line, the `mask-origin` property specifies which boxes the [box-decoration-break](Web-CSS-Reference-Properties-box-decoration-break--4af5d661c4.md) property operates on to determine the mask positioning area.

## Syntax

```css
/* Keyword values */
mask-origin: content-box;
mask-origin: padding-box;
mask-origin: border-box;
mask-origin: fill-box;
mask-origin: stroke-box;
mask-origin: view-box;

/* Multiple values */
mask-origin: padding-box, content-box;
mask-origin: view-box, fill-box, border-box;

/* Global values */
mask-origin: inherit;
mask-origin: initial;
mask-origin: revert;
mask-origin: revert-layer;
mask-origin: unset;
```

### Values

The `mask-origin` property is a comma-separated list of `<coord-box>` keyword values, including:

- `content-box`
  - : The position is relative to the [content box](Web-CSS-Guides-Shapes-From_box_values--5ed40a0815.md).
- `padding-box`
  - : The position is relative to the [padding box](Web-CSS-Guides-Shapes-From_box_values--5ed40a0815.md).
- `border-box`
  - : The position is relative to the [border box](Web-CSS-Guides-Shapes-From_box_values--5ed40a0815.md).
- `fill-box`
  - : The position is relative to the object bounding box.
- `stroke-box`
  - : The position is relative to the stroke bounding box.
- `view-box`
  - : Uses the nearest SVG viewport as reference box. If a [viewBox](../web-svg/Web-SVG-Reference-Attribute-viewBox--287a30fbd3.md) attribute is specified for the element creating the SVG viewport, the reference box is positioned at the origin of the coordinate system established by the `viewBox` attribute and the dimension of the reference box is set to the width and height values of the `viewBox` attribute.

There are three non-standard values that are shortcuts for standard `<coord-box>` values: `content` is an alias for `content-box`, `padding` is an alias for `padding-box`, and `border` is an alias for `border-box`.

## Description

The `mask-origin` property is very similar to the [background-origin](https://developer.mozilla.org/en-US/docs/Web/CSS/background-origin) property, but it has a different set of values and a different initial value. The initial value depends on if there is an associated CSS layout box; if yes, the default value is `border-box`. In comparison, the default for `background-origin` is `padding-box`.

For SVG elements without an associated CSS layout box, the values `content-box`, `padding-box`, and `border-box` (the default value) compute to `fill-box`, meaning the position is relative to the object bounding box. For HTML elements, if an SVG-related value of `fill-box`, `stroke-box`, or `view-box` is set, the value is computed to `border-box`.

An element can have multiple mask layers applied. The number of layers is determined by the number of comma-separated values in the [mask-image](Web-CSS-Reference-Properties-mask-image--54a17646ca.md) property value (even if one or more of those values is `none`). Each `mask-origin` value in the comma-separated list of values is matched with a comma-separated `mask-image` value, in the same order.

If the number of values in the two properties differs, any excess values of `mask-origin` are not used in cases where `mask-origin` has more values than `mask-image`. If `mask-origin` has fewer values than `mask-image`, the `mask-origin` values are repeated.

For elements rendered as a single box, this property specifies the mask positioning area — or the origin position — of the image referenced by the `mask-image` property.

For elements rendered as multiple boxes, such as inline boxes that span more than one line, the `mask-origin` property specifies which boxes the [box-decoration-break](Web-CSS-Reference-Properties-box-decoration-break--4af5d661c4.md) property operates upon to determine the mask positioning area.

The `mask-origin` can cause the mask layer image to be clipped. For example, if the [mask-clip](Web-CSS-Reference-Properties-mask-clip--be4dd00897.md) property is set to `padding-box`, the `mask-origin` is set to `border-box`, the [mask-position](Web-CSS-Reference-Properties-mask-position--95ae8a9aee.md) is set to the `top left` edge, and the element has a border, then the mask layer image will be clipped at the top-left edge.

## Formal definition

[MDN cssinfo](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/mask-origin)

## Formal syntax

[MDN csssyntax](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/mask-origin)

## Examples

### Comparing content, padding, and border

This example demonstrates basic usage while comparing three values of the `mask-origin` property.

#### HTML

We include four [section](../web-html/Web-HTML-Reference-Elements-section--172d75b2e5.md) elements, each containing one [div](../web-html/Web-HTML-Reference-Elements-div--54711d13fa.md) element.

```html
<section class="content">
  <div></div>
</section>
<section class="padding">
  <div></div>
</section>
<section class="border">
  <div></div>
</section>
<section class="comparison">
  <div></div>
</section>
```

#### CSS

We apply [border](Web-CSS-Reference-Properties-border--0cf5caaf6b.md), [padding](Web-CSS-Reference-Properties-padding--304cfc6ba6.md), and [margin](Web-CSS-Reference-Properties-margin--6cbf8101cb.md) to every `<div>`. These create the reference points for the mask image origin. The `border` shorthand includes a [border-color](Web-CSS-Reference-Properties-border-color--f1fc4640ec.md). We also include a [background-color](Web-CSS-Reference-Properties-background-color--6a508a7d92.md). These provide a green background and a blue border to mask. Finally, all our `<div>` elements are provided with a [mask-image](Web-CSS-Reference-Properties-mask-image--54a17646ca.md).

```css
div {
  width: 100px;
  height: 100px;
  margin: 10px;
  border: 10px solid blue;
  background-color: #8cffa0;
  padding: 10px;
  mask-image: url("https://mdn.github.io/shared-assets/images/examples/mask-star.svg");
}
section {
  border: 1px solid black;
}
```

We give each `<div>` a different `mask-origin` value.

```css
.content div {
  mask-origin: content-box;
}

.padding div {
  mask-origin: padding-box;
}

.border div {
  mask-origin: border-box;
}

.comparison div {
  mask-image: none;
}
```

We also generate some text inside each `<section>` to indicate the mask origin for each `<div>` container.

```css
section::before {
  content: attr(class);
  display: block;
  text-align: center;
}
```

```css hidden
body {
  display: flex;
  flex-flow: row wrap;
  gap: 10px;
}
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/mask-origin)

Notice the difference between the three values. In the first three boxes, respectively, the mask originates from:

- The outside edge of the border.
- The inside border edge, which is the outer edge of the padding box.
- The inside padding edge, which is the outer edge of the content box.

The fourth box has no `mask-image` specified: it is a reference image, included to allow you to easily visualize the extent of the content and padding areas.

### Multiple values

This example demonstrates using different `mask-origin` values for different `mask-image`s applied to a single element.

#### HTML

We include a single `<div>`.

```html
<div></div>
```

#### CSS

We apply three mask images instead of one, each with a different [mask-position](Web-CSS-Reference-Properties-mask-position--95ae8a9aee.md). We also set the mask images not to repeat.

```css
div {
  width: 120px;
  height: 120px;
  margin: 10px;
  border: 10px solid blue;
  background-color: #8cffa0;
  padding: 10px;
  mask-image:
    url("https://mdn.github.io/shared-assets/images/examples/mask-star.svg"),
    url("https://mdn.github.io/shared-assets/images/examples/mask-star.svg"),
    url("https://mdn.github.io/shared-assets/images/examples/mask-star.svg");
  mask-position:
    top left,
    top right,
    bottom center;
  mask-repeat: no-repeat;
  mask-origin: content-box, border-box;
}
```

#### Results

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/mask-origin)

We have three `mask-image` values, but only two `mask-origin` values. This means the `mask-origin` values are repeated, as if we had set `mask-origin: content-box, padding-box, content-box;`. The `border-box` star, the only mask overlapping the border, is the top-right star.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/mask-origin)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/mask-origin)

## See also

- [background-origin](https://developer.mozilla.org/en-US/docs/Web/CSS/background-origin)
- [mask-image](Web-CSS-Reference-Properties-mask-image--54a17646ca.md)
- [mask-position](Web-CSS-Reference-Properties-mask-position--95ae8a9aee.md)
- [mask-repeat](Web-CSS-Reference-Properties-mask-repeat--9e8fb47f1f.md)
- [mask-size](Web-CSS-Reference-Properties-mask-size--2dd52d52ed.md)
- [mask](Web-CSS-Reference-Properties-mask--77707bece2.md) shorthand
- [Introduction to CSS masking](Web-CSS-Guides-Masking-Introduction--96d8c23d7a.md)
- [CSS `mask` properties](Web-CSS-Guides-Masking-Mask_properties--979795049f.md)
- [Declaring multiple masks](Web-CSS-Guides-Masking-Multiple_masks--d3ff8b80ea.md)
- [CSS masking](Web-CSS-Guides-Masking--230fb34606.md) module
