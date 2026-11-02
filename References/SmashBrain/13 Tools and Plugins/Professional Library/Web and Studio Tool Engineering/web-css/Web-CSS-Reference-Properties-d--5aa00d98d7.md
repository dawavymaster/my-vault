---
title: MDN — `d` CSS property
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/d
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 168384da43b429fdb7ba297b6a5bbc62e5f8a638cfbb2b870f88816d58352125
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 396
---

# MDN — `d` CSS property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSS: Cascading Style Sheets](Web-CSS--2f6ea8623d.md) · [CSS shapes](Web-CSS-Guides-Shapes--b96986f24d.md) · [Overview of shapes](Web-CSS-Guides-Shapes-Overview--34f3f7a42b.md) · [`fill` CSS property](Web-CSS-Reference-Properties-fill--2112d9f858.md) · [`stroke` CSS property](Web-CSS-Reference-Properties-stroke--f64804a01d.md) · [`stroke-width` CSS property](Web-CSS-Reference-Properties-stroke-width--f33b619d37.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/d) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/d/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/d/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-property`
- browser-compat: `css.properties.d`

## Reference text

The **`d`** [CSS](Web-CSS--2f6ea8623d.md) property defines a path to be drawn by the SVG [path](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/path) element. If present, it overrides the element's [d](../web-svg/Web-SVG-Reference-Attribute-d--44968ae390.md) attribute.

> [!NOTE]
> The `d` property only applies to [path](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/path) elements nested in an [svg](../web-svg/Web-SVG-Reference-Element-svg--60b6fdde87.md). It doesn't apply to other SVG elements nor to HTML elements or pseudo-elements.

## Syntax

```css
/* Default */
d: none;

/* Basic usage */
d: path("m 5,5 h 35 L 20,30 z");
d: path("M 0,25 l 50,150 l 200,50 z");
d: path("M 10,5 l 90,0 -80,80 0,-60 80,80 -90,0 z");

/* Global values */
d: inherit;
d: initial;
d: revert;
d: revert-layer;
d: unset;
```

### Values

The value is either a [path()](Web-CSS-Reference-Values-basic-shape-path--4903cc708d.md) function with a single [&lt;string&gt;](Web-CSS-Reference-Values-string--e0166458c2.md) parameter or the keyword `none`:

- `none`
  - : No path is drawn.
- `path(<string>)`
  - : A `path()` function with a quoted [data string](../web-svg/Web-SVG-Reference-Attribute-d--44968ae390.md) parameter. The data string defines an [SVG path](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/path). The SVG path data string contains [path commands](../web-svg/Web-SVG-Reference-Attribute-d--44968ae390.md) that implicitly use pixel units. An empty path is considered invalid.

## Formal definition

[MDN CSSInfo](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/d)

## Formal syntax

[MDN csssyntax](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/d)

## Examples

### Specifying path data

This example demonstrates the basic use case of `d`, and how the CSS `d` property takes precedence over the `d` attribute.

#### HTML

We include two identical `<path>` elements in an SVG; their `d` attribute values are `"m 5,5 h 90 v 90 h -90 v -90 z"`, which creates a `90px` square.

```html
<svg>
  <path d="m 5,5 h 90 v 90 h -90 v -90 z" />
  <path d="m 5,5 h 90 v 90 h -90 v -90 z" />
</svg>
```

#### CSS

With CSS, we style both paths, providing a black [stroke](Web-CSS-Reference-Properties-stroke--f64804a01d.md) and semi-opaque red [fill](Web-CSS-Reference-Properties-fill--2112d9f858.md). We then use the `d` property to override the value of the SVG [d](../web-svg/Web-SVG-Reference-Attribute-d--44968ae390.md) attribute for the last path only. The browser renders SVG images as `300px` wide and `150px` tall by default.

```css
svg {
  border: 1px solid;
}

path {
  fill: #ff333388;
  stroke: black;
}

path:last-of-type {
  d: path(
    "M10,30 A20,20 0,0,1 50,30 A20,20 0,0,1 90,30 Q90,60 50,90 Q10,60 10,30 z"
  );
}
```

#### Results

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/d)

The second `<path>` is a heart, as defined in the CSS `d` property's `path()` function value. The unstyled `<path>`'s path remained a square, as defined in its SVG `d` attribute value.

### Animating data paths

This example demonstrates animating the `d` attribute value.

#### HTML

We create a `<svg>` containing a single `<path>` element.

```html
<svg>
  <path />
</svg>
```

#### CSS

We use the `d` attribute to define a heart with a line through it. We use CSS to define the [fill](Web-CSS-Reference-Properties-fill--2112d9f858.md), [stroke](Web-CSS-Reference-Properties-stroke--f64804a01d.md), and [stroke-width](Web-CSS-Reference-Properties-stroke-width--f33b619d37.md) of that path, and add a two-second [transition](Web-CSS-Reference-Properties-transition--5d723926a0.md). We add a [:hover](Web-CSS-Reference-Selectors--hover--6ff31c8f66.md) style that contains a slightly different [path()](Web-CSS-Reference-Values-basic-shape-path--4903cc708d.md) function; the path has the same number of data points as the default state, making the path animatable.

```css
svg {
  border: 1px solid;
}

path {
  d: path(
    "M10,30 A20,20 0,0,1 50,30 A20,20 0,0,1 90,30 Q90,60 50,90 Q10,60 10,30 z M90,5 L5,90"
  );
  transition: all 2s;
  fill: none;
  stroke: red;
  stroke-width: 3px;
}

svg:hover path {
  d: path(
    "M10,30 A20,20 0,0,1 50,30 A20,20 0,0,1 90,30 Q90,60 50,90 Q10,60 10,30 z M5,5 L90,90"
  );
  stroke: black;
}
```

#### Results

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/d)

To view the animation, hover over the SVG.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/d)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/d)

## See also

- SVG [d](../web-svg/Web-SVG-Reference-Attribute-d--44968ae390.md) attribute
- [fill](Web-CSS-Reference-Properties-fill--2112d9f858.md)
- [stroke](Web-CSS-Reference-Properties-stroke--f64804a01d.md)
- [path()](Web-CSS-Reference-Values-basic-shape-path--4903cc708d.md) function
- [basic-shape](Web-CSS-Reference-Values-basic-shape--66ab761de4.md) data type
- [Overview of CSS shapes](Web-CSS-Guides-Shapes-Overview--34f3f7a42b.md)
- [CSS shapes](Web-CSS-Guides-Shapes--b96986f24d.md) module
