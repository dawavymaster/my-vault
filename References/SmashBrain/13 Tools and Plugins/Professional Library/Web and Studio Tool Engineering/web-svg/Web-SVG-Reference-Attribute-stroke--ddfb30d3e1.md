---
title: MDN — stroke
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/stroke
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 013f02cb88e3bf714c2bb36dbf6cfdee0b92add9fa171ffdfdad8149731e83ef
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 254
---

# MDN — stroke

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [`stroke` CSS property](../web-css/Web-CSS-Reference-Properties-stroke--f64804a01d.md) · [Content type](Web-SVG-Guides-Content_type--09af16a30a.md) · [fill](Web-SVG-Reference-Attribute-fill--913823b09f.md) · [<circle>](Web-SVG-Reference-Element-circle--f7e216ea62.md) · [<ellipse>](Web-SVG-Reference-Element-ellipse--bc63be7a7a.md) · [<line>](Web-SVG-Reference-Element-line--47945d4044.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/stroke) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/svg/reference/attribute/stroke/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/svg/reference/attribute/stroke/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `svg-attribute`
- browser-compat: `svg.global_attributes.stroke`

## Reference text

The **`stroke`** attribute is a presentation attribute defining the color (_or any SVG paint servers like gradients or patterns_) used to paint the outline of the shape.

> [!NOTE]
> As a presentation attribute, `stroke` also has a CSS property counterpart: [stroke](../web-css/Web-CSS-Reference-Properties-stroke--f64804a01d.md). When both are specified, the CSS property takes priority.

You can use this attribute with the following SVG elements:

- [circle](Web-SVG-Reference-Element-circle--f7e216ea62.md)
- [ellipse](Web-SVG-Reference-Element-ellipse--bc63be7a7a.md)
- [line](Web-SVG-Reference-Element-line--47945d4044.md)
- [path](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/path)
- [polygon](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/polygon)
- [polyline](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/polyline)
- [rect](Web-SVG-Reference-Element-rect--d2d983ef69.md)
- [text](Web-SVG-Reference-Element-text--d3ea856586.md)
- [textPath](Web-SVG-Reference-Element-textPath--757425084c.md)
- [tspan](Web-SVG-Reference-Element-tspan--798788b2ac.md)

## Examples

### Basic color and gradient stroke

```css hidden
html,
body,
svg {
  height: 100%;
}
```

```html
<svg viewBox="0 0 20 10" xmlns="http://www.w3.org/2000/svg">
  <!-- Basic color stroke -->
  <circle cx="5" cy="5" r="4" fill="none" stroke="green" />

  <!-- Stroke a circle with a gradient -->
  <defs>
    <linearGradient id="myGradient">
      <stop offset="0%" stop-color="green" />
      <stop offset="100%" stop-color="white" />
    </linearGradient>
  </defs>

  <circle cx="15" cy="5" r="4" fill="none" stroke="url(#myGradient)" />
</svg>
```

The output is as follows:

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/stroke)

### `context-stroke` example

In this example, we define three shapes using [path](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/path) elements, each with a different `stroke` and [`fill`](Web-SVG-Reference-Attribute-fill--913823b09f.md) color set on them. We also define a [circle](Web-SVG-Reference-Element-circle--f7e216ea62.md) element as a marker via the [marker](Web-SVG-Reference-Element-marker--2d57f05807.md) element. Each shape has the marker applied via the `marker` CSS property.

The [circle](Web-SVG-Reference-Element-circle--f7e216ea62.md) has `stroke="context-stroke"` and `fill="context-fill"` set on it. Because it is being set as a marker in the context of the shapes, these attributes cause it to inherit the `fill` and `stroke` set on the [path](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/path) element in each case.

```html-nolint
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 300 90">
  <style>
    path {
      stroke-width: 2px;
      marker: url("#circle");
    }
  </style>
  <path d="M 10 44.64 L 30 10 L 70 10 L 90 44.64 L 70 79.28 L 30 79.28 Z"
        stroke="red" fill="orange" />
  <path d="M 100 44.64 L 80 10 L 120 10 L 140 44.64 L 120 79.28 L 80 79.28 Z"
        stroke="green" fill="lightgreen" />
  <path d="M 150 44.64 L 130 10 L 170 10 L 190 44.64 L 170 79.28 L 130 79.28 Z"
        stroke="blue" fill="lightblue" />
  <marker id="circle" markerWidth="12" markerHeight="12"
          refX="6" refY="6" markerUnits="userSpaceOnUse">
    <circle cx="6" cy="6" r="3" stroke-width="2"
            stroke="context-stroke" fill="context-fill"  />
  </marker>
</svg>
```

The output is as follows:

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/stroke)

> [!NOTE]
> Elements can also use `context-stroke` and `context-fill` to inherit `stroke` and `fill` values when they are referenced by [use](Web-SVG-Reference-Element-use--b16e1da4ab.md) elements.

## Usage notes

<table class="properties">
  <tbody>
    <tr>
      <th scope="row">Value</th>
      <td>
        <strong
          ><a href="Web-SVG-Guides-Content_type--09af16a30a.md"
            >&#x3C;paint></a
          ></strong
        >
      </td>
    </tr>
    <tr>
      <th scope="row">Default value</th>
      <td><code>none</code></td>
    </tr>
    <tr>
      <th scope="row">Animatable</th>
      <td>Yes</td>
    </tr>
  </tbody>
</table>

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/stroke)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/stroke)

## See also

- CSS [stroke](../web-css/Web-CSS-Reference-Properties-stroke--f64804a01d.md) property
