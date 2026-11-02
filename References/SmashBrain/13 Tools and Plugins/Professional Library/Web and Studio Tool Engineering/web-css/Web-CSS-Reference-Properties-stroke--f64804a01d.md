---
title: MDN — `stroke` CSS property
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/stroke
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 65a7732b0835b212569c750e81fa7d4b0c9dc9e17dd0b6cd02dc6b4198957d3d
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 675
---

# MDN — `stroke` CSS property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSS: Cascading Style Sheets](Web-CSS--2f6ea8623d.md) · [`paint-order` CSS property](Web-CSS-Reference-Properties-paint-order--fb73b75b85.md) · [`stroke-dasharray` CSS property](Web-CSS-Reference-Properties-stroke-dasharray--564f833c4b.md) · [`stroke-dashoffset` CSS property](Web-CSS-Reference-Properties-stroke-dashoffset--3ffbf71ecf.md) · [`stroke-linecap` CSS property](Web-CSS-Reference-Properties-stroke-linecap--f9c429a32f.md) · [`stroke-linejoin` CSS property](Web-CSS-Reference-Properties-stroke-linejoin--ab588a0cc1.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/stroke) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/stroke/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/stroke/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-property`
- browser-compat: `css.properties.stroke`

## Reference text

The **`stroke`** [CSS](Web-CSS--2f6ea8623d.md) property defines the color or SVG paint server used to draw an element's stroke. As such, `stroke` only has an effect on elements that can be given a stroke (for example, [rect](../web-svg/Web-SVG-Reference-Element-rect--d2d983ef69.md) or [ellipse](../web-svg/Web-SVG-Reference-Element-ellipse--bc63be7a7a.md)); see the page on the SVG [stroke](../web-svg/Web-SVG-Reference-Attribute-stroke--ddfb30d3e1.md) attribute for a complete list. When declared, the CSS value overrides any value of the element's [stroke](../web-svg/Web-SVG-Reference-Attribute-stroke--ddfb30d3e1.md) SVG attribute.

> [!NOTE]
> According to the 4 April 2017 draft of the [CSS Fill and Stroke Module Level 3](https://drafts.csswg.org/fill-stroke-3/#stroke-shorthand) specification, the `stroke` property is a shorthand for a number of other stroke properties. In practice, as of August 2024, browsers do not support the setting of other stroke-related values such as width or dash patterns via the `stroke` property, treating it instead as a direct analogue of the SVG [stroke](../web-svg/Web-SVG-Reference-Attribute-stroke--ddfb30d3e1.md) attribute.

## Syntax

```css
/* assorted color values */
stroke: rgb(153 51 102 / 1);
stroke: color-mix(in lch, var(--primaryColor) 35%, gray 15%);
stroke: dodgerblue;
stroke: currentColor;
stroke: transparent;
stroke: context-stroke;

/* Global values */
stroke: inherit;
stroke: initial;
stroke: revert;
stroke: revert-layer;
stroke: unset;
```

### Values

- [&lt;color&gt;](https://developer.mozilla.org/en-US/docs/Web/CSS/color)
  - : Sets the painting of the stroke with any valid CSS color value.

- `<image>`
  - : Sets the painting of the stroke with what SVG calls a [_paint server_](https://w3c.github.io/svgwg/svg2-draft/pservers.html), which in this context is an SVG gradient or pattern. CSS gradients cannot be used with the `stroke` property.

- `context-stroke`
  - : Causes an element to "inherit" its stroke definition from its [_context element_](https://w3c.github.io/svgwg/svg2-draft/painting.html#TermContextElement). If there is no valid context element, then this value will result in no paint being used for the stroke.

## Formal definition

[MDN CSSInfo](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/stroke)

## Formal syntax

[MDN csssyntax](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/stroke)

## Examples

### Basic color stroking

In this example, we create two different shapes, a circle and a rectangle, which are part of a [g](../web-svg/Web-SVG-Reference-Element-g--49134b8073.md) (group) that has a gray stroke color as a default for the two shapes.

```html
<svg>
  <g fill="none" stroke="gray" stroke-width="10">
    <circle cx="100" cy="100" r="40" />
    <rect x="20" y="20" width="80" height="80" />
  </g>
</svg>
```

Via CSS, we then apply a dusky purple color to the rectangle and a red to the circle.

```css
rect {
  stroke: rebeccapurple;
}
circle {
  stroke: red;
}
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/stroke)

### Pattern stroking

This example uses the same group and shapes (with the circle moved over a bit) as seen in the previous example, but also has an SVG pattern defined.

```html
<svg>
  <g fill="none" stroke="gray" stroke-width="23">
    <circle cx="150" cy="90" r="40" />
    <rect x="20" y="20" width="80" height="80" />
  </g>
  <defs>
    <pattern id="star" viewBox="0,0,10,10" width="10%" height="10%">
      <polygon points="0,0 2,5 0,10 5,8 10,10 8,5 10,0 5,2" />
    </pattern>
  </defs>
</svg>
```

The pattern is then referenced in the CSS with a URL value pointing to the ID of the pattern. This pattern is applied to both shapes as a stroking paint, with the result shown.

```css
rect,
circle {
  stroke: url("#star");
}
```

The pattern is drawn relative to the shapes' bounding boxes, which can lead to visual interference where they overlap, because parts of the pattern are transparent.

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/stroke)

### SVG versus CSS gradients

Here, we once again use the same group-and-shapes markup as the first example, but also add a definition for an SVG gradient.

```html
<svg>
  <g fill="none" stroke="gray" stroke-width="10">
    <circle cx="100" cy="100" r="40" />
    <rect x="20" y="20" width="80" height="80" />
  </g>
  <defs>
    <linearGradient id="greenwhite">
      <stop offset="0%" stop-color="green" />
      <stop offset="100%" stop-color="white" />
    </linearGradient>
  </defs>
</svg>
```

In the CSS, we apply that SVG gradient to the rectangle using a URL value pointing to the ID of the linear gradient. To the circle, we apply a CSS linear gradient that is equivalent in intent to the SVG gradient.

```css
rect {
  stroke: url("#greenwhite");
}
circle {
  stroke: linear-gradient(90deg, green, white);
}
```

Only the rectangle receives a gradient stroke, whereas the circle falls back to the gray stroke set by the group element. This happens because CSS gradients are not valid values for the `stroke` property, whereas URL references to SVG gradients are permitted.

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/stroke)

### Contextual stroking

In this case, we again start with a group element, inside of which two rectangle-shaped paths are defined. After that, a linear gradient and an SVG marker are defined.

```html
<svg>
  <g fill="none" stroke="gray" stroke-width="4">
    <path d="M 20,20 l 180,0 0,100 -180,0 z" />
    <path d="M 100,40 l 180,0 0,100 -180,0 z" />
  </g>
  <defs>
    <linearGradient id="orangered">
      <stop offset="0%" stop-color="orange" />
      <stop offset="100%" stop-color="red" />
    </linearGradient>
    <marker
      id="circle"
      markerWidth="20"
      markerHeight="20"
      refX="10"
      refY="10"
      markerUnits="userSpaceOnUse">
      <circle
        cx="10"
        cy="10"
        r="8"
        stroke-width="4"
        stroke="none"
        fill="none" />
    </marker>
  </defs>
</svg>
```

We then write CSS to add a marker to both paths, and also to have a dusky purple stroke color. This is overridden for the second path, which is given a URL value to apply the orange-to-red gradient as its stroke. Finally, we set the circle element in the marker element to have a stroke value of `context-stroke`.

```css
path {
  stroke: rebeccapurple;
  marker: url("#circle");
}
path:nth-of-type(2) {
  stroke: url("#orangered");
}
marker circle {
  stroke: context-stroke;
}
```

Because `stroke-context` is being applied to an element that descends from a [marker](../web-svg/Web-SVG-Reference-Element-marker--2d57f05807.md) element, the context element for every circle is the element that called the `<marker>` element; that is, the [path](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/path) elements. The result is that the markers on the first path use the color of the calling path, and are purple. The markers on the second path, by contrast, use the same orange-to-red SVG gradient the path uses. This latter case illustrates how SVG gradients are applied as a single gradient to the entire shape, rather than being applied independently to each individual part of the shape.

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/stroke)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/stroke)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/stroke)

## See also

- [stroke-dasharray](Web-CSS-Reference-Properties-stroke-dasharray--564f833c4b.md)
- [stroke-dashoffset](Web-CSS-Reference-Properties-stroke-dashoffset--3ffbf71ecf.md)
- [stroke-linecap](Web-CSS-Reference-Properties-stroke-linecap--f9c429a32f.md)
- [stroke-linejoin](Web-CSS-Reference-Properties-stroke-linejoin--ab588a0cc1.md)
- [stroke-miterlimit](Web-CSS-Reference-Properties-stroke-miterlimit--6e75d3b483.md)
- [stroke-opacity](Web-CSS-Reference-Properties-stroke-opacity--a40546dfa5.md)
- [stroke-width](Web-CSS-Reference-Properties-stroke-width--f33b619d37.md)
- [paint-order](Web-CSS-Reference-Properties-paint-order--fb73b75b85.md)
- SVG [stroke](../web-svg/Web-SVG-Reference-Attribute-stroke--ddfb30d3e1.md) attribute
