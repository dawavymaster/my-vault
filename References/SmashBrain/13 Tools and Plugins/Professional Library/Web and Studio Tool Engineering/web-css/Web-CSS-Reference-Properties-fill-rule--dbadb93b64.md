---
title: MDN — `fill-rule` CSS property
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/fill-rule
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 8a15264123cbbc5436d287cb9dcdbed9408497c1cf7f17fa637ac05ce3b02b61
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 548
---

# MDN — `fill-rule` CSS property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSS: Cascading Style Sheets](Web-CSS--2f6ea8623d.md) · [`background-color` CSS property](Web-CSS-Reference-Properties-background-color--6a508a7d92.md) · [`clip-rule` CSS property](Web-CSS-Reference-Properties-clip-rule--608734456b.md) · [`color-interpolation-filters` CSS property](Web-CSS-Reference-Properties-color-interpolation-filters--a9263a7cc3.md) · [`fill` CSS property](Web-CSS-Reference-Properties-fill--2112d9f858.md) · [`fill-opacity` CSS property](Web-CSS-Reference-Properties-fill-opacity--33ffc6d0a6.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/fill-rule) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/fill-rule/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/fill-rule/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-property`
- browser-compat: `css.properties.fill-rule`

## Reference text

The **`fill-rule`** [CSS](Web-CSS--2f6ea8623d.md) property defines the rule used to determine which parts of the SVG shape's canvas are included inside a shape to be filled. If present, it overrides the element's [fill-rule](../web-svg/Web-SVG-Reference-Attribute-fill-rule--b7df4df0b9.md) attribute.

The `fill-rule` clarifies which areas of a shape should be considered "inside" the shape. It provides two values you can set to tell the browser how the inside of a shape should be determined. For shapes that don't have intersecting paths, like a circle, the bounds of what is inside a shape to be filled are intuitively clear. With complex shapes that include intersecting paths (such as a Venn diagram) or paths enclosing other paths (such as a donut), the interpretation of which sections of the shape are "inside" the shape and should be filled by the [fill](Web-CSS-Reference-Properties-fill--2112d9f858.md) property, may not be obvious.

> [!NOTE]
> The `fill-rule` property only applies to [path](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/path), [polygon](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/polygon), [polyline](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/polyline), [text](../web-svg/Web-SVG-Reference-Element-text--d3ea856586.md), [textPath](../web-svg/Web-SVG-Reference-Element-textPath--757425084c.md), and [tspan](../web-svg/Web-SVG-Reference-Element-tspan--798788b2ac.md) elements nested in an [svg](../web-svg/Web-SVG-Reference-Element-svg--60b6fdde87.md). It doesn't apply to other SVG, HTML, or pseudo-elements.

## Syntax

```css
/* Keyword values */
fill-rule: evenodd;
fill-rule: nonzero;

/* Global values */
fill-rule: inherit;
fill-rule: initial;
fill-rule: revert;
fill-rule: revert-layer;
fill-rule: unset;
```

### Values

This property is specified as one of the following keyword values:

- `nonzero`
  - : For every point in the shape, a ray is drawn in a random direction to beyond the shape's outer edges. Each ray is examined to determine the places where the ray crosses the shape. Starting with a count of zero, add one each time a path segment crosses the ray from left to right and subtract one each time a path segment crosses the ray from right to left. After counting the crossings, if the result is zero then the point is outside the path. Otherwise, it is inside.

- `evenodd`
  - : For every point in the fill rule's box, a ray is drawn in a random direction. The number of path segments from the given shape that the ray crosses are counted. If this number is odd, the point is inside; if even, the point is outside. Zero is taken to be even.

## Formal definition

[MDN CSSInfo](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/fill-rule)

## Formal syntax

[MDN csssyntax](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/fill-rule)

## Examples

### Defining the fill rules for SVG elements

This example demonstrates how a `fill-rule` is declared, the effect of the property, and how the CSS `fill-rule` property takes precedence over the `fill-rule` attribute.

#### HTML

We define an SVG with two complex shapes defined using the SVG [polygon](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/polygon) and [path](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/path) elements. The polygon has the SVG `fill-rule` attribute set to `evenodd` and the star-shaped path is set to `nonzero`, which is the default. To make the lines visible, we set the outline to `red` using the SVG [stroke](../web-svg/Web-SVG-Reference-Attribute-stroke--ddfb30d3e1.md) attribute (we could have alternatively used the [stroke](Web-CSS-Reference-Properties-stroke--f64804a01d.md) property).

```html hidden
<p>Original SVG</p>
```

```html
<svg viewBox="0 0 220 120" xmlns="http://www.w3.org/2000/svg">
  <polygon
    points="180,10 150,100 220,40 140,40 210,100"
    stroke="red"
    fill-rule="evenodd" />
  <path
    d="M 10,5 l 90,0 -80,80 0,-60 80,80 -90,0 z"
    stroke="red"
    fill-rule="nonzero" />
</svg>
```

```html hidden
<p><code>fill-rule: nonzero;</code></p>
<svg viewBox="0 0 220 120" xmlns="http://www.w3.org/2000/svg">
  <polygon
    points="180,10 150,100 220,40 140,40 210,100"
    stroke="red"
    fill-rule="evenodd" />
  <path
    d="M 10,5 l 90,0 -80,80 0,-60 80,80 -90,0 z"
    stroke="red"
    fill-rule="nonzero" />
</svg>
<p><code>fill-rule: evenodd;</code></p>
<svg viewBox="0 0 220 120" xmlns="http://www.w3.org/2000/svg">
  <polygon
    points="180,10 150,100 220,40 140,40 210,100"
    stroke="red"
    fill-rule="evenodd" />
  <path
    d="M 10,5 l 90,0 -80,80 0,-60 80,80 -90,0 z"
    stroke="red"
    fill-rule="nonzero" />
</svg>
```

The above SVG is repeated three times; we've only shown one copy for the sake of brevity.

#### CSS

The shapes nested in the first SVG have no CSS applied. We set the shapes inside the second SVG to use the `nonzero` value. The third SVG has all its nested shapes set to `evenodd`.

```css hidden
svg {
  border: 1px solid;
  height: calc(33vh - 2.5em);
  margin-bottom: 10px;
}
p {
  margin: 0;
}
```

```css
svg:nth-of-type(2) > * {
  fill-rule: nonzero;
}
svg:nth-of-type(3) > * {
  fill-rule: evenodd;
}
```

#### Results

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/fill-rule)

With the `nonzero` value for `fill-rule`, the "inside" of the shape is the entire shape. The `evenodd` value defines some space as empty. The first image renders the `fill-rule` included as an attribute. Declaring the `fill-rule` in the CSS overrides the attribute values in the second and third images.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/fill-rule)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/fill-rule)

## See also

- SVG [fill-rule](../web-svg/Web-SVG-Reference-Attribute-fill-rule--b7df4df0b9.md) attribute
- Presentation properties: `fill-rule`, [clip-rule](Web-CSS-Reference-Properties-clip-rule--608734456b.md), [color-interpolation-filters](Web-CSS-Reference-Properties-color-interpolation-filters--a9263a7cc3.md), [fill-opacity](Web-CSS-Reference-Properties-fill-opacity--33ffc6d0a6.md), [fill](Web-CSS-Reference-Properties-fill--2112d9f858.md), [marker-end](Web-CSS-Reference-Properties-marker-end--6a72bc9041.md), [marker-mid](Web-CSS-Reference-Properties-marker-mid--dd056a90cd.md), [marker-start](Web-CSS-Reference-Properties-marker-start--fd20c1d2a9.md), [shape-rendering](Web-CSS-Reference-Properties-shape-rendering--6ea9e1622d.md), [stop-color](Web-CSS-Reference-Properties-stop-color--d16b258e21.md), [stop-opacity](Web-CSS-Reference-Properties-stop-opacity--16f5da1a6e.md), [stroke](Web-CSS-Reference-Properties-stroke--f64804a01d.md), [stroke-dasharray](Web-CSS-Reference-Properties-stroke-dasharray--564f833c4b.md), [stroke-dashoffset](Web-CSS-Reference-Properties-stroke-dashoffset--3ffbf71ecf.md), [stroke-linecap](Web-CSS-Reference-Properties-stroke-linecap--f9c429a32f.md), [stroke-linejoin](Web-CSS-Reference-Properties-stroke-linejoin--ab588a0cc1.md), [stroke-miterlimit](Web-CSS-Reference-Properties-stroke-miterlimit--6e75d3b483.md), [stroke-opacity](Web-CSS-Reference-Properties-stroke-opacity--a40546dfa5.md), [stroke-width](Web-CSS-Reference-Properties-stroke-width--f33b619d37.md), [text-anchor](Web-CSS-Reference-Properties-text-anchor--415157a77f.md), and [vector-effect](Web-CSS-Reference-Properties-vector-effect--ce5f81674b.md)
- [opacity](https://developer.mozilla.org/en-US/docs/Web/CSS/opacity)
- [background-color](Web-CSS-Reference-Properties-background-color--6a508a7d92.md)
- [&lt;color&gt;](Web-CSS-Reference-Values-color_value--d48afe8bad.md)
- [basic-shape](Web-CSS-Reference-Values-basic-shape--66ab761de4.md) data type
