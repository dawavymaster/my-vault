---
title: MDN — `fill` CSS property
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/fill
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 5d6eaea391923e2e094205d87d54ce71ffe31a714d151fb17c3cb42b16f45c2b
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 625
---

# MDN — `fill` CSS property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSS: Cascading Style Sheets](Web-CSS--2f6ea8623d.md) · [`background-color` CSS property](Web-CSS-Reference-Properties-background-color--6a508a7d92.md) · [`clip-rule` CSS property](Web-CSS-Reference-Properties-clip-rule--608734456b.md) · [`color-interpolation-filters` CSS property](Web-CSS-Reference-Properties-color-interpolation-filters--a9263a7cc3.md) · [`fill-opacity` CSS property](Web-CSS-Reference-Properties-fill-opacity--33ffc6d0a6.md) · [`fill-rule` CSS property](Web-CSS-Reference-Properties-fill-rule--dbadb93b64.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/fill) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/fill/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/fill/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-property`
- browser-compat: `css.properties.fill`

## Reference text

The **`fill`** [CSS](Web-CSS--2f6ea8623d.md) property defines how SVG text content and the interior canvas of SVG shapes are filled or painted. If present, it overrides the element's [fill](../web-svg/Web-SVG-Reference-Attribute-fill--913823b09f.md) attribute.

The areas inside the outline of the SVG shape or text are painted. What is "inside" a shape may not always be clear. The paths defining a shape may overlap. The areas considered "inside" these complex shapes are clarified by the [fill-rule](Web-CSS-Reference-Properties-fill-rule--dbadb93b64.md) property or attribute.

If subpaths are open, `fill` closes the path before painting, as if a "closepath" command were included connecting the last point of the subpath with the first point of the subpath. In other words, `fill` applies to open subpaths within `path` elements (i.e., subpaths without a closepath command) and `polyline` elements.

> [!NOTE]
> The `fill` property only applies to [circle](../web-svg/Web-SVG-Reference-Element-circle--f7e216ea62.md), [ellipse](../web-svg/Web-SVG-Reference-Element-ellipse--bc63be7a7a.md), [path](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/path), [polygon](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/polygon), [polyline](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/polyline), [rect](../web-svg/Web-SVG-Reference-Element-rect--d2d983ef69.md), [text](../web-svg/Web-SVG-Reference-Element-text--d3ea856586.md), [textPath](../web-svg/Web-SVG-Reference-Element-textPath--757425084c.md), and [tspan](../web-svg/Web-SVG-Reference-Element-tspan--798788b2ac.md) elements nested in an [svg](../web-svg/Web-SVG-Reference-Element-svg--60b6fdde87.md). It doesn't apply to other SVG, HTML, or pseudo-elements.

## Syntax

```css
/* Keyword values */
fill: none;
fill: context-fill;
fill: context-stroke;

/* <color> values */
fill: red;
fill: hsl(120deg 75% 25% / 60%);

/* <url> values */
fill: url("#gradientElementID");
fill: url("star.png");

/* <url> with fallback */
fill: url("#gradientElementID") blue;
fill: url("star.png") none;

/* Global values */
fill: inherit;
fill: initial;
fill: revert;
fill: revert-layer;
fill: unset;
```

### Values

This property is specified as a single value from the following list or as two values when using `<url>`:

- `none`
  - : No `fill` is painted; the areas inside the stroke, if any, are transparent.

- `context-fill`
  - : Uses the paint value of `fill` from a context element.

- `context-stroke`
  - : Uses the paint value of `stroke` from a context element.

- [&lt;color&gt;](Web-CSS-Reference-Values-color_value--d48afe8bad.md)
  - : The color of the fill as any valid CSS [&lt;color&gt;](Web-CSS-Reference-Values-color_value--d48afe8bad.md) value.

- `<url>`
  - : A URL reference to an SVG paint server element, such as a [linearGradient](../web-svg/Web-SVG-Reference-Element-linearGradient--b644dd0828.md), [radialGradient](../web-svg/Web-SVG-Reference-Element-radialGradient--e446ede516.md), or [pattern](../web-svg/Web-SVG-Reference-Element-pattern--5e0d223c5b.md). The resource reference can optionally be followed by a `<color>` or `none`, which will be used as a fallback if the referenced paint server doesn't resolve.

## Formal definition

[MDN CSSInfo](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/fill)

## Formal syntax

[MDN csssyntax](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/fill)

## Examples

### Defining fill values for SVG elements

This example demonstrates how a `fill` is declared, the effect of the property, and how the CSS `fill` property takes precedence over the `fill` attribute.

#### HTML

We have an SVG with two complex shapes defined using the SVG [polygon](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/polygon) and [path](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/path) elements. Both have the `fill` attribute set to the default `black`. We add a dark gray stroke of `#666666` using the SVG [stroke](../web-svg/Web-SVG-Reference-Attribute-stroke--ddfb30d3e1.md) attribute but could have used the [stroke](Web-CSS-Reference-Properties-stroke--f64804a01d.md) property.

```html
<svg viewBox="0 0 220 120" xmlns="http://www.w3.org/2000/svg">
  <path
    d="M 10,5 l 90,0 -80,80 0,-60 80,80 -90,0 z"
    stroke="#666666"
    fill="black" />
  <polygon
    points="180,10 150,100 220,40 140,40 210,100"
    stroke="#666666"
    fill="black" />
</svg>
```

#### CSS

We set `fill` values on the shapes in the SVG.

```css hidden
svg {
  border: 1px solid;
  height: calc(100vh - 20px);
  margin-bottom: 10px;
}
```

```css
path {
  fill: red;
}
polygon {
  fill: hsl(0deg 100% 50% / 60%);
}
```

#### Results

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/fill)

The CSS `fill` property value overrides the SVG `fill` attribute value, resulting in both shapes being filled with a red color; the polygon's red is translucent.

### Using fill keyword values

This example demonstrates using keyword values for `fill`.

#### HTML

We include three [path](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/path) elements and a [marker](../web-svg/Web-SVG-Reference-Element-marker--2d57f05807.md) element that adds a [circle](../web-svg/Web-SVG-Reference-Element-circle--f7e216ea62.md) to every path point. We set the circle marker to be black with a gray fill with the SVG [stroke](../web-svg/Web-SVG-Reference-Attribute-stroke--ddfb30d3e1.md) and [fill](../web-svg/Web-SVG-Reference-Attribute-fill--913823b09f.md) attributes.

```html
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 300 90">
  <path d="M 10 44.64 L 30 10 L 70 10 L 90 44.64 L 70 79.28 L 30 79.28 Z" />
  <path d="M 100 44.64 L 80 10 L 120 10 L 140 44.64 L 120 79.28 L 80 79.28 Z" />
  <path
    d="M 150 44.64 L 130 10 L 170 10 L 190 44.64 L 170 79.28 L 130 79.28 Z" />
  <marker
    id="circle"
    markerWidth="12"
    markerHeight="12"
    refX="6"
    refY="6"
    markerUnits="userSpaceOnUse">
    <circle cx="6" cy="6" r="3" stroke-width="2" stroke="black" fill="grey" />
  </marker>
</svg>
```

#### CSS

We set different `stroke` and `fill` colors on each path. The first path, the one with a red border, has its `fill` set to `none`. We set the circle marker's stroke and fill to the same color as the stroke of the element they're marking, using the `context-stroke` value.

```css hidden
svg {
  border: 1px solid;
  height: calc(100vh - 20px);
  margin-bottom: 10px;
}
```

```css
path {
  stroke-width: 2px;
  marker: url("#circle");
}
path:nth-of-type(1) {
  stroke: red;
  fill: none;
}
path:nth-of-type(2) {
  stroke: green;
  fill: lightgreen;
}
path:nth-of-type(3) {
  stroke: blue;
  fill: lightblue;
}
circle {
  stroke: context-stroke;
  fill: context-stroke;
}
```

#### Results

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/fill)

Note how the first path has a transparent background because the `fill` is `none`, overriding the default `fill` of `black`. The circles are filled with the color of the stroke. If you change the value to `context-fill`, the circles will be transparent, `lightgreen` and `lightblue` instead of `red`, `green`, and `blue`.

### Fills and fallbacks

This example demonstrates how to include a `url()` value with a fallback as a `fill` value.

#### HTML

We have an SVG containing two [polygon](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/polygon) stars and a [linearGradient](../web-svg/Web-SVG-Reference-Element-linearGradient--b644dd0828.md) that goes from green to gold to red.

```html
<svg viewBox="0 0 220 120" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <linearGradient id="myGradient">
      <stop offset="5%" stop-color="green" />
      <stop offset="50%" stop-color="gold" />
      <stop offset="95%" stop-color="red" />
    </linearGradient>
  </defs>
  <polygon points="80,10 50,100 120,40 40,40 110,100" />
  <polygon points="180,10 150,100 220,40 140,40 210,100" />
</svg>
```

#### CSS

We set `fill` values on the polygons in the SVG, providing a `url()` value and a fallback.

```css hidden
svg {
  border: 1px solid;
  height: calc(100vh - 20px);
  margin-bottom: 10px;
}
```

```css
polygon:first-of-type {
  fill: url("#myGradient") magenta;
}
polygon:last-of-type {
  fill: url("#MISSINGIMAGE") magenta;
}
```

#### Results

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/fill)

The first star has a gradient as a background. The second star uses the fallback value, as the element referenced in the `url()` does not exist.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/fill)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/fill)

## See also

- SVG [fill](../web-svg/Web-SVG-Reference-Attribute-fill--913823b09f.md) attribute
- Presentation properties: `fill`, [clip-rule](Web-CSS-Reference-Properties-clip-rule--608734456b.md), [color-interpolation-filters](Web-CSS-Reference-Properties-color-interpolation-filters--a9263a7cc3.md), [fill-opacity](Web-CSS-Reference-Properties-fill-opacity--33ffc6d0a6.md), [fill-rule](Web-CSS-Reference-Properties-fill-rule--dbadb93b64.md), [marker-end](Web-CSS-Reference-Properties-marker-end--6a72bc9041.md), [marker-mid](Web-CSS-Reference-Properties-marker-mid--dd056a90cd.md), [marker-start](Web-CSS-Reference-Properties-marker-start--fd20c1d2a9.md), [shape-rendering](Web-CSS-Reference-Properties-shape-rendering--6ea9e1622d.md), [stop-color](Web-CSS-Reference-Properties-stop-color--d16b258e21.md), [stop-opacity](Web-CSS-Reference-Properties-stop-opacity--16f5da1a6e.md), [stroke](Web-CSS-Reference-Properties-stroke--f64804a01d.md), [stroke-dasharray](Web-CSS-Reference-Properties-stroke-dasharray--564f833c4b.md), [stroke-dashoffset](Web-CSS-Reference-Properties-stroke-dashoffset--3ffbf71ecf.md), [stroke-linecap](Web-CSS-Reference-Properties-stroke-linecap--f9c429a32f.md), [stroke-linejoin](Web-CSS-Reference-Properties-stroke-linejoin--ab588a0cc1.md), [stroke-miterlimit](Web-CSS-Reference-Properties-stroke-miterlimit--6e75d3b483.md), [stroke-opacity](Web-CSS-Reference-Properties-stroke-opacity--a40546dfa5.md), [stroke-width](Web-CSS-Reference-Properties-stroke-width--f33b619d37.md), [text-anchor](Web-CSS-Reference-Properties-text-anchor--415157a77f.md), and [vector-effect](Web-CSS-Reference-Properties-vector-effect--ce5f81674b.md)
- [opacity](https://developer.mozilla.org/en-US/docs/Web/CSS/opacity)
- [background-color](Web-CSS-Reference-Properties-background-color--6a508a7d92.md)
- [&lt;color&gt;](Web-CSS-Reference-Values-color_value--d48afe8bad.md)
- [basic-shape](Web-CSS-Reference-Values-basic-shape--66ab761de4.md) data type
