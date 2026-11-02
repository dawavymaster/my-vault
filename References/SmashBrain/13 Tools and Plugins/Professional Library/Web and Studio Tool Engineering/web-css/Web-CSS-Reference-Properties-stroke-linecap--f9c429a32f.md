---
title: MDN — `stroke-linecap` CSS property
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/stroke-linecap
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 0f716b77b4f6874bdbc8b1e14d581270dab417e37a3da58a3c69ea754b441df8
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 428
---

# MDN — `stroke-linecap` CSS property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSS: Cascading Style Sheets](Web-CSS--2f6ea8623d.md) · [`stroke` CSS property](Web-CSS-Reference-Properties-stroke--f64804a01d.md) · [`stroke-dasharray` CSS property](Web-CSS-Reference-Properties-stroke-dasharray--564f833c4b.md) · [`stroke-dashoffset` CSS property](Web-CSS-Reference-Properties-stroke-dashoffset--3ffbf71ecf.md) · [`stroke-linejoin` CSS property](Web-CSS-Reference-Properties-stroke-linejoin--ab588a0cc1.md) · [`stroke-miterlimit` CSS property](Web-CSS-Reference-Properties-stroke-miterlimit--6e75d3b483.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/stroke-linecap) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/stroke-linecap/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/stroke-linecap/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-property`
- browser-compat: `css.properties.stroke-linecap`

## Reference text

The **`stroke-linecap`** [CSS](Web-CSS--2f6ea8623d.md) property defines the shape to be used at the end of open subpaths of [SVG](../web-svg/Web-SVG--08f1599d21.md) elements' unclosed strokes. If present, it overrides the element's [stroke-linecap](../web-svg/Web-SVG-Reference-Attribute-stroke-linecap--a68ba02329.md) attribute.

This property applies to any SVG shape that can have unclosed strokes and text-content element (see [stroke-linecap](../web-svg/Web-SVG-Reference-Attribute-stroke-linecap--a68ba02329.md) for a full list), but as an inherited property, it may be applied to elements such as [g](../web-svg/Web-SVG-Reference-Element-g--49134b8073.md) and still have the intended effect on descendant elements' strokes.

## Syntax

```css
/* keyword values */
stroke-linecap: butt;
stroke-linecap: round;
stroke-linecap: square;

/* Global values */
stroke-linecap: inherit;
stroke-linecap: initial;
stroke-linecap: revert;
stroke-linecap: revert-layer;
stroke-linecap: unset;
```

### Values

This property is specified as one of the following keyword values:

- `butt`
  - : Indicates that the stroke for each subpath does not extend beyond its two endpoints. On a zero-length subpath, the path will not be rendered at all. This is the default value.

- `round`
  - : Indicates that at the end of each subpath the stroke will be extended by a half circle with a diameter equal to the stroke width. On a zero-length subpath, the stroke consists of a full circle centered at the subpath's point.

- `square`
  - : Indicates that at the end of each subpath the stroke will be extended by a rectangle with a width equal to half the width of the stroke and a height equal to the width of the stroke. On a zero-length subpath, the stroke consists of a square with its width equal to the stroke width, centered at the subpath's point.

## Formal definition

[MDN CSSInfo](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/stroke-linecap)

## Formal syntax

[MDN csssyntax](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/stroke-linecap)

## Examples

### Linecaps

This example demonstrates the property's three keyword values.

#### HTML

We first set up a light-gray rectangle. Then, in a group, three paths are defined whose length is exactly the same as the width of the rectangle, and all of which start at the left edge of the rectangle. They are all set to have a `dodgerblue` stroke with a width of seven.

```html
<svg viewBox="0 0 100 50" width="500" height="250">
  <rect x="10" y="5" width="80" height="30" fill="#dddddd" />
  <g stroke="dodgerblue" stroke-width="7">
    <path d="M 10,10 h 80" />
    <path d="M 10,20 h 80" />
    <path d="M 10,30 h 80" />
  </g>
</svg>
```

#### CSS

We then apply a different linecap style to each path via CSS.

```css
path:nth-of-type(1) {
  stroke-linecap: butt;
}
path:nth-of-type(2) {
  stroke-linecap: square;
}
path:nth-of-type(3) {
  stroke-linecap: round;
}
```

#### Results

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/stroke-linecap)

The first path has `butt` linecaps, which essentially means the stroke runs exactly to the end points (both the start and the end) of the path, and no further. The second path has `square` linecaps, so the visible path extends out past the end points of the path, making the overall length of the path appear to be 87, since the path length is 80 and each of the two square caps is 3.5 wide. The third path has `circle` caps, so while it also appears to be 87 units long, the two caps are semicircular instead of square.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/stroke-linecap)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/stroke-linecap)

## See also

- [stroke-dasharray](Web-CSS-Reference-Properties-stroke-dasharray--564f833c4b.md)
- [stroke-dashoffset](Web-CSS-Reference-Properties-stroke-dashoffset--3ffbf71ecf.md)
- [stroke-linejoin](Web-CSS-Reference-Properties-stroke-linejoin--ab588a0cc1.md)
- [stroke-miterlimit](Web-CSS-Reference-Properties-stroke-miterlimit--6e75d3b483.md)
- [stroke-opacity](Web-CSS-Reference-Properties-stroke-opacity--a40546dfa5.md)
- [stroke-width](Web-CSS-Reference-Properties-stroke-width--f33b619d37.md)
- [stroke](Web-CSS-Reference-Properties-stroke--f64804a01d.md)
- SVG [stroke-linecap](../web-svg/Web-SVG-Reference-Attribute-stroke-linecap--a68ba02329.md) attribute
