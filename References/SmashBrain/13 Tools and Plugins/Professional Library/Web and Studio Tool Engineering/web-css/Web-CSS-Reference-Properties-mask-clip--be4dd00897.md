---
title: MDN — `mask-clip` CSS property
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/mask-clip
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: a2f5fe6233b98521958dc94a88f852973f0158904e04b8d5b46da02ec1771538
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 554
---

# MDN — `mask-clip` CSS property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSS: Cascading Style Sheets](Web-CSS--2f6ea8623d.md) · [CSS masking](Web-CSS-Guides-Masking--230fb34606.md) · [Introduction to CSS clipping](Web-CSS-Guides-Masking-Clipping--121feb673d.md) · [Introduction to CSS masking](Web-CSS-Guides-Masking-Introduction--96d8c23d7a.md) · [CSS mask properties](Web-CSS-Guides-Masking-Mask_properties--979795049f.md) · [Declaring multiple masks](Web-CSS-Guides-Masking-Multiple_masks--d3ff8b80ea.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/mask-clip) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/mask-clip/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/mask-clip/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-property`
- browser-compat: `css.properties.mask-clip`

## Reference text

The **`mask-clip`** [CSS](Web-CSS--2f6ea8623d.md) property determines the area which is affected by a mask. The painted content of an element must be restricted to this area.

## Syntax

```css
/* <coord-box> values */
mask-clip: content-box;
mask-clip: padding-box;
mask-clip: border-box;
mask-clip: fill-box;
mask-clip: stroke-box;
mask-clip: view-box;

/* Keyword value */
mask-clip: no-clip;

/* Multiple values */
mask-clip: padding-box, no-clip;
mask-clip: view-box, fill-box, border-box;

/* Global values */
mask-clip: inherit;
mask-clip: initial;
mask-clip: revert;
mask-clip: revert-layer;
mask-clip: unset;
```

### Values

The property accepts a comma-separated list of keyword values. Each value is a `<coord-box>` or `no-clip`:

- `content-box`
  - : The painted content is clipped to the content box.
- `padding-box`
  - : The painted content is clipped to the padding box.
- `border-box`
  - : The painted content is clipped to the border box.
- `fill-box`
  - : The painted content is clipped to the object bounding box.
- `stroke-box`
  - : The painted content is clipped to the stroke bounding box.
- `view-box`
  - : Uses the nearest SVG viewport as reference box. If a [`viewBox`](../web-svg/Web-SVG-Reference-Attribute-viewBox--287a30fbd3.md) attribute is specified for the element creating the SVG viewport, the reference box is positioned at the origin of the coordinate system established by the `viewBox` attribute and the dimension of the reference box is set to the width and height values of the `viewBox` attribute.
- `no-clip`
  - : The painted content is not clipped.
- `border`
  - : This keyword behaves the same as `border-box`.
- `padding`
  - : This keyword behaves the same as `padding-box`.
- `content`
  - : This keyword behaves the same as `content-box`.
- `text`
  - : This keyword clips the mask image to the text of the element.

## Description

The `mask-clip` property defines the area of the element that is affected by the applied mask.

For mask layer images that do not reference an SVG [mask](../web-svg/Web-SVG-Reference-Element-mask--c937f72503.md) element, the `mask-clip` property defines the mask painting area, or the area affected by the mask. The painted content of the element will be restricted to this area.

The `mask-clip` property has no effect on a mask layer image that references a `<mask>` element. The `<mask>` element's [x](../web-svg/Web-SVG-Reference-Attribute-x--a348685381.md), [y](../web-svg/Web-SVG-Reference-Attribute-y--3af3269b37.md), [width](../web-svg/Web-SVG-Reference-Attribute-width--839b83089b.md), [height](../web-svg/Web-SVG-Reference-Attribute-height--6ea23a439b.md), and [maskUnits](../web-svg/Web-SVG-Reference-Attribute-maskUnits--95b31419a4.md) attributes determine the mask painting area when the source of the [mask-image](Web-CSS-Reference-Properties-mask-image--54a17646ca.md) is a `<mask>`.

An element can have multiple mask layers applied. The number of layers is determined by the number of comma-separated values in the `mask-image` property value (even if a value is `none`). Each `mask-clip` value in the comma-separated list of values is matched up with the `mask-image` values, in order. If the number of values in the two properties differs, any excess values of `mask-clip` are not used, or, if `mask-clip` has fewer values than `mask-image`, the `mask-clip` values are repeated.

## Formal definition

[MDN cssinfo](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/mask-clip)

## Formal syntax

[MDN csssyntax](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/mask-clip)

## Examples

### Clipping a mask to the border box

This examples demonstrates three `mask-clip` values.

#### HTML

We include three elements, each with a different `<coord-box>` value as a class name.

```html live-sample___mask-clip-example
<div class="border-box"></div>
<div class="padding-box"></div>
<div class="content-box"></div>
```

#### CSS

The CSS defines the element to have a background, border, padding, and margin, along with a mask image, with each `<div>` having a different `<coord-box>`. We generated content with the name of the class, moving that text up 10px to prevent it from being masked out of view.

```css live-sample___mask-clip-example
div {
  width: 100px;
  height: 100px;
  background-color: #8cffa0;
  margin: 10px;
  border: 20px solid #8ca0ff;
  padding: 20px;
  mask-image: url("https://mdn.github.io/shared-assets/images/examples/mdn.svg");
  mask-size: 100% 100%;
}
.content-box {
  mask-clip: content-box;
}
.border-box {
  mask-clip: border-box;
}
.padding-box {
  mask-clip: padding-box;
}
div::before {
  content: attr(class);
  position: relative;
  top: -10px;
}
```

```css hidden live-sample___mask-clip-example
body {
  display: flex;
  flex-flow: row wrap;
}
```

#### Results

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/mask-clip)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/mask-clip)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/mask-clip)

## See also

- [mask](Web-CSS-Reference-Properties-mask--77707bece2.md) shorthand
- [mask-image](Web-CSS-Reference-Properties-mask-image--54a17646ca.md)
- [mask-origin](Web-CSS-Reference-Properties-mask-origin--590c140d46.md)
- [mask-position](Web-CSS-Reference-Properties-mask-position--95ae8a9aee.md)
- [mask-repeat](Web-CSS-Reference-Properties-mask-repeat--9e8fb47f1f.md)
- [mask-size](Web-CSS-Reference-Properties-mask-size--2dd52d52ed.md)
- [mask-border](Web-CSS-Reference-Properties-mask-border--db2ced127e.md)
- [clip-path](Web-CSS-Reference-Properties-clip-path--9a10446fa0.md)
- [background-clip](Web-CSS-Reference-Properties-background-clip--aebda4e9b7.md)
- [Introduction to CSS clipping](Web-CSS-Guides-Masking-Clipping--121feb673d.md)
- [Introduction to CSS masking](Web-CSS-Guides-Masking-Introduction--96d8c23d7a.md)
- [CSS `mask` properties](Web-CSS-Guides-Masking-Mask_properties--979795049f.md)
- [Declaring multiple masks](Web-CSS-Guides-Masking-Multiple_masks--d3ff8b80ea.md)
- [CSS masking](Web-CSS-Guides-Masking--230fb34606.md) module
