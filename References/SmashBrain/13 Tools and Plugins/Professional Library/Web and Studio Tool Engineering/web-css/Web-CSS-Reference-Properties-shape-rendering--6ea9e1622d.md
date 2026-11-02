---
title: MDN — `shape-rendering` CSS property
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/shape-rendering
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 84e78b5a71c8e2e3e2ca3cfa1ab5ddc2f1b9a466cc9aa4b34dd393ee9e8eb65d
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 298
---

# MDN — `shape-rendering` CSS property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSS: Cascading Style Sheets](Web-CSS--2f6ea8623d.md) · [`<length>` CSS type](Web-CSS-Reference-Values-length--3aea6e399e.md) · [`<percentage>` CSS type](Web-CSS-Reference-Values-percentage--0da59b43b6.md) · [shape-rendering](../web-svg/Web-SVG-Reference-Attribute-shape-rendering--a8c62855ef.md) · [<circle>](../web-svg/Web-SVG-Reference-Element-circle--f7e216ea62.md) · [<ellipse>](../web-svg/Web-SVG-Reference-Element-ellipse--bc63be7a7a.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/shape-rendering) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/shape-rendering/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/shape-rendering/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-property`
- browser-compat: `css.properties.shape-rendering`

## Reference text

The **`shape-rendering`** [CSS](Web-CSS--2f6ea8623d.md) property provides hints to the renderer about what tradeoffs to make when rendering shapes like paths, circles, or rectangles.
It only has an effect on the [circle](../web-svg/Web-SVG-Reference-Element-circle--f7e216ea62.md), [ellipse](../web-svg/Web-SVG-Reference-Element-ellipse--bc63be7a7a.md), [line](../web-svg/Web-SVG-Reference-Element-line--47945d4044.md), [path](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/path), [polygon](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/polygon), [polyline](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/polyline), and [rect](../web-svg/Web-SVG-Reference-Element-rect--d2d983ef69.md) elements. If explicitly declared, the value of the CSS property overrides the any values of the element's [shape-rendering](../web-svg/Web-SVG-Reference-Attribute-shape-rendering--a8c62855ef.md) attribute.

## Syntax

```css
shape-rendering: auto;
shape-rendering: crispEdges;
shape-rendering: geometricPrecision;
shape-rendering: optimizeSpeed;

/* Global values */
shape-rendering: inherit;
shape-rendering: initial;
shape-rendering: revert;
shape-rendering: revert-layer;
shape-rendering: unset;
```

### Values

The [length](Web-CSS-Reference-Values-length--3aea6e399e.md) and [percentage](Web-CSS-Reference-Values-percentage--0da59b43b6.md) values denote the horizontal center of the circle or ellipse.

- `auto`
  - : This value directs the user agents to make tradeoffs in order to balance speed, edge crispness, and geometric precision, with geometric precision given more importance than speed and edge crispness.
- `crispEdges`
  - : This value directs the user agent to emphasize edge contrast over geometric precision or rendering speed. The final rendering is likely to skip techniques such as anti-aliasing. It may also adjust line positions and line widths in order to align edges with device pixels.
- `geometricPrecision`
  - : This value directs the user agent to emphasize geometric precision over speed or crisp edges. The final rendering may involve techniques such as anti-aliasing.
- `optimizeSpeed`
  - : This value directs the user agent to emphasize rendering speed over geometric precision or edge crispness. The final rendering is likely to skip techniques such as anti-aliasing.

## Formal definition

[MDN CSSInfo](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/shape-rendering)

## Formal syntax

[MDN csssyntax](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/shape-rendering)

## Example

To show the different renderings, we create a set of four ellipses of equal size and shape.

```html
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 120">
  <ellipse cx="50" cy="60" rx="40" ry="60" />
  <ellipse cx="150" cy="60" rx="40" ry="60" />
  <ellipse cx="250" cy="60" rx="40" ry="60" />
  <ellipse cx="350" cy="60" rx="40" ry="60" />
</svg>
```

We then apply the four values of `shape-rendering`, one per ellipse.

```css
ellipse:nth-of-type(1) {
  shape-rendering: crispEdges;
}
ellipse:nth-of-type(2) {
  shape-rendering: geometricPrecision;
}
ellipse:nth-of-type(3) {
  shape-rendering: optimizeSpeed;
}
ellipse:nth-of-type(4) {
  shape-rendering: auto;
}
```

The resulting SVG is shown here. The first and third ellipses (counting from left to right) are more likely to show jagged edges, whereas the second should have a smoother appearance. The fourth and last ellipse's appearance will be dictated by the specific tradeoffs made by the user agent you use to view the example.

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/shape-rendering)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/shape-rendering)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/shape-rendering)

## See also

- SVG [shape-rendering](../web-svg/Web-SVG-Reference-Attribute-shape-rendering--a8c62855ef.md) attribute
