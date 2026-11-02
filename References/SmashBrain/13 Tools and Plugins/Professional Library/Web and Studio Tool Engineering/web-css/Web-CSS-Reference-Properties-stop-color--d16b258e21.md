---
title: MDN — `stop-color` CSS property
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/stop-color
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 72054134ec7e73ffb0d4222052bf832113d95881d3b893001ff47c6367b69883
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 193
---

# MDN — `stop-color` CSS property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSS: Cascading Style Sheets](Web-CSS--2f6ea8623d.md) · [`background-color` CSS property](Web-CSS-Reference-Properties-background-color--6a508a7d92.md) · [`clip-rule` CSS property](Web-CSS-Reference-Properties-clip-rule--608734456b.md) · [`color-interpolation-filters` CSS property](Web-CSS-Reference-Properties-color-interpolation-filters--a9263a7cc3.md) · [`fill` CSS property](Web-CSS-Reference-Properties-fill--2112d9f858.md) · [`fill-opacity` CSS property](Web-CSS-Reference-Properties-fill-opacity--33ffc6d0a6.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/stop-color) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/stop-color/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/stop-color/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-property`
- browser-compat: `css.properties.stop-color`

## Reference text

The **`stop-color`** [CSS](Web-CSS--2f6ea8623d.md) property defines the color to use for an SVG [stop](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/stop) element within a gradient. If present, it overrides the element's [stop-color](../web-svg/Web-SVG-Reference-Attribute-stop-color--d73ecf37c8.md) attribute.

> [!NOTE]
> The `stop-color` property only applies to [stop](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/stop) elements nested in an [svg](../web-svg/Web-SVG-Reference-Element-svg--60b6fdde87.md). It doesn't apply to other SVG, HTML, or pseudo-elements.

## Syntax

```css
/* <color> values */
stop-color: red;
stop-color: hsl(120deg 75% 25% / 60%);
stop-color: currentColor;

/* Global values */
stop-color: inherit;
stop-color: initial;
stop-color: revert;
stop-color: revert-layer;
stop-color: unset;
```

### Values

- [&lt;color&gt;](Web-CSS-Reference-Values-color_value--d48afe8bad.md)
  - : The color of the fill. This can be any valid CSS [&lt;color&gt;](Web-CSS-Reference-Values-color_value--d48afe8bad.md) value.

## Formal definition

[MDN CSSInfo](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/stop-color)

## Formal syntax

[MDN CSSSyntaxRaw](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/stop-color)

## Examples

### Defining the color stops of SVG gradients

This example demonstrates the basic use case of `stop-color`, and how the CSS `stop-color` property takes precedence over the `stop-color` attribute.

#### HTML

We have an SVG with three [rect](../web-svg/Web-SVG-Reference-Element-rect--d2d983ef69.md) squares and three [linearGradient](../web-svg/Web-SVG-Reference-Element-linearGradient--b644dd0828.md) elements. Each gradient has four [stop](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/stop) elements creating gradients that go from black to white and then white to gray; the only difference between them is the `id` value.

```html
<svg viewBox="0 0 264 100" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <linearGradient id="myGradient1">
      <stop offset="25%" stop-color="black" />
      <stop offset="40%" stop-color="white" />
      <stop offset="60%" stop-color="white" />
      <stop offset="75%" stop-color="#333333" />
    </linearGradient>
    <linearGradient id="myGradient2">
      <stop offset="25%" stop-color="black" />
      <stop offset="40%" stop-color="white" />
      <stop offset="60%" stop-color="white" />
      <stop offset="75%" stop-color="#333333" />
    </linearGradient>
    <linearGradient id="myGradient3">
      <stop offset="25%" stop-color="black" />
      <stop offset="40%" stop-color="white" />
      <stop offset="60%" stop-color="white" />
      <stop offset="75%" stop-color="#333333" />
    </linearGradient>
  </defs>
  <rect x="2" y="10" width="80" height="80" fill="url('#myGradient1')" />
  <rect x="92" y="10" width="80" height="80" fill="url('#myGradient2')" />
  <rect x="182" y="10" width="80" height="80" fill="url('#myGradient3')" />
</svg>
```

#### CSS

We include a [stroke](Web-CSS-Reference-Properties-stroke--f64804a01d.md) and [stroke-width](Web-CSS-Reference-Properties-stroke-width--f33b619d37.md) outlining the rectangle. We define the colors of the first and last stops in each gradient, overriding their `stop-color` attribute values, using the `stop-color` property. Various CSS [&lt;color&gt;](Web-CSS-Reference-Values-color_value--d48afe8bad.md) syntaxes are shown.

```css hidden
svg {
  border: 1px solid;
  height: calc(100vh - 20px);
  margin-bottom: 10px;
}
```

```css
rect {
  stroke: #333333;
  stroke-width: 1px;
}

#myGradient1 {
  stop:first-of-type {
    stop-color: #66ccff;
  }
  stop:last-of-type {
    stop-color: #f4aab9;
  }
}
#myGradient2 {
  stop:first-of-type {
    stop-color: yellow;
  }
  stop:last-of-type {
    stop-color: purple;
  }
}
#myGradient3 {
  stop:first-of-type {
    stop-color: hsl(0deg 90% 50%);
  }
  stop:last-of-type {
    stop-color: hsl(20deg 60% 50%);
  }
}
```

#### Results

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/stop-color)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/stop-color)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/stop-color)

## See also

- SVG [stop-color](../web-svg/Web-SVG-Reference-Attribute-stop-color--d73ecf37c8.md) attribute
- Presentation properties: `stop-color`, [clip-rule](Web-CSS-Reference-Properties-clip-rule--608734456b.md), [color-interpolation-filters](Web-CSS-Reference-Properties-color-interpolation-filters--a9263a7cc3.md), [fill-opacity](Web-CSS-Reference-Properties-fill-opacity--33ffc6d0a6.md), [fill-rule](Web-CSS-Reference-Properties-fill-rule--dbadb93b64.md), [fill](Web-CSS-Reference-Properties-fill--2112d9f858.md), [marker-end](Web-CSS-Reference-Properties-marker-end--6a72bc9041.md), [marker-mid](Web-CSS-Reference-Properties-marker-mid--dd056a90cd.md), [marker-start](Web-CSS-Reference-Properties-marker-start--fd20c1d2a9.md), [shape-rendering](Web-CSS-Reference-Properties-shape-rendering--6ea9e1622d.md), [stop-opacity](Web-CSS-Reference-Properties-stop-opacity--16f5da1a6e.md), [stroke](Web-CSS-Reference-Properties-stroke--f64804a01d.md), [stroke-dasharray](Web-CSS-Reference-Properties-stroke-dasharray--564f833c4b.md), [stroke-dashoffset](Web-CSS-Reference-Properties-stroke-dashoffset--3ffbf71ecf.md), [stroke-linecap](Web-CSS-Reference-Properties-stroke-linecap--f9c429a32f.md), [stroke-linejoin](Web-CSS-Reference-Properties-stroke-linejoin--ab588a0cc1.md), [stroke-miterlimit](Web-CSS-Reference-Properties-stroke-miterlimit--6e75d3b483.md), [stroke-opacity](Web-CSS-Reference-Properties-stroke-opacity--a40546dfa5.md), [stroke-width](Web-CSS-Reference-Properties-stroke-width--f33b619d37.md), [text-anchor](Web-CSS-Reference-Properties-text-anchor--415157a77f.md), and [vector-effect](Web-CSS-Reference-Properties-vector-effect--ce5f81674b.md)
- [opacity](https://developer.mozilla.org/en-US/docs/Web/CSS/opacity)
- [background-color](Web-CSS-Reference-Properties-background-color--6a508a7d92.md)
- [&lt;color&gt;](Web-CSS-Reference-Values-color_value--d48afe8bad.md)
- [basic-shape](Web-CSS-Reference-Values-basic-shape--66ab761de4.md) data type
