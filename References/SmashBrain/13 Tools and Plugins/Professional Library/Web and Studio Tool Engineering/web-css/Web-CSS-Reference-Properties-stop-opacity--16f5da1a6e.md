---
title: MDN — `stop-opacity` CSS property
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/stop-opacity
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 1b44af75def8c98cad8a0a82f6e536e974f77e1099f4c0877f11ade43306aeba
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 417
---

# MDN — `stop-opacity` CSS property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSS: Cascading Style Sheets](Web-CSS--2f6ea8623d.md) · [`background-color` CSS property](Web-CSS-Reference-Properties-background-color--6a508a7d92.md) · [`clip-rule` CSS property](Web-CSS-Reference-Properties-clip-rule--608734456b.md) · [`color-interpolation-filters` CSS property](Web-CSS-Reference-Properties-color-interpolation-filters--a9263a7cc3.md) · [`fill` CSS property](Web-CSS-Reference-Properties-fill--2112d9f858.md) · [`fill-opacity` CSS property](Web-CSS-Reference-Properties-fill-opacity--33ffc6d0a6.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/stop-opacity) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/stop-opacity/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/stop-opacity/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-property`
- browser-compat: `css.properties.stop-opacity`

## Reference text

The **`stop-opacity`** [CSS](Web-CSS--2f6ea8623d.md) property defines the opacity of a given color gradient stop in the SVG [stop](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/stop) element within an SVG gradient. If present, it overrides the element's [stop-opacity](../web-svg/Web-SVG-Reference-Attribute-stop-opacity--5631e719b3.md) attribute.

The property value impacts the [stop-color](Web-CSS-Reference-Properties-stop-color--d16b258e21.md)'s alpha channel; it can increase the transparency of a `<stop>`'s color but cannot make the color defined by the `stop-color` property more opaque.

> [!NOTE]
> The `stop-opacity` property only applies to [stop](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/stop) elements nested in an [svg](../web-svg/Web-SVG-Reference-Element-svg--60b6fdde87.md). It doesn't apply to other SVG, HTML, or pseudo-elements.

## Syntax

```css
/* numeric and percentage values */
stop-opacity: 0.2;
stop-opacity: 20%;

/* Global values */
stop-opacity: inherit;
stop-opacity: initial;
stop-opacity: revert;
stop-opacity: revert-layer;
stop-opacity: unset;
```

### Values

The `<opacity-value>` is a [number](Web-CSS-Reference-Values-number--b3ba697ee0.md) or [percentage](Web-CSS-Reference-Values-percentage--0da59b43b6.md) denoting the opacity of the SVG gradient `<stop>` element.

- [number](Web-CSS-Reference-Values-number--b3ba697ee0.md)
  - : A numeric value between `0` and `1`, inclusive.

- [percentage](Web-CSS-Reference-Values-percentage--0da59b43b6.md)
  - : A percentage value between `0%` and `100%`, inclusive.

With `0` or `0%` set, the stop is fully transparent. With `1` or `100%` set, the element is the full opacity of the `stop-color` value, which may or may not be partially opaque.

## Formal definition

[MDN CSSInfo](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/stop-opacity)

## Formal syntax

[MDN CSSSyntaxRaw](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/stop-opacity)

## Examples

### Defining the opacity of an SVG gradient color stop

This example demonstrates the basic use case of `stop-opacity`, and how the CSS `stop-opacity` property takes precedence over the `stop-opacity` attribute.

#### HTML

We have an SVG with a few [polygon](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/polygon) stars and three [linearGradient](../web-svg/Web-SVG-Reference-Element-linearGradient--b644dd0828.md) elements: each has three [stop](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/stop) elements defining three color-stops that create a gradient going from blue to white to pink; the only difference between them is the `id` value.

```html
<svg viewBox="0 0 250 120" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <linearGradient id="myGradient1">
      <stop offset="5%" stop-color="#66ccff" stop-opacity="1" />
      <stop offset="50%" stop-color="#fefefe" stop-opacity="1" />
      <stop offset="95%" stop-color="#f4aab9" stop-opacity="1" />
    </linearGradient>
    <linearGradient id="myGradient2">
      <stop offset="5%" stop-color="#66ccff" stop-opacity="1" />
      <stop offset="50%" stop-color="#fefefe" stop-opacity="1" />
      <stop offset="95%" stop-color="#f4aab9" stop-opacity="1" />
    </linearGradient>
    <linearGradient id="myGradient3">
      <stop offset="5%" stop-color="#66ccff" stop-opacity="1" />
      <stop offset="50%" stop-color="#fefefe" stop-opacity="1" />
      <stop offset="95%" stop-color="#f4aab9" stop-opacity="1" />
    </linearGradient>
  </defs>
  <polygon points="40,10 10,100 80,40 0,40 70,100" />
  <polygon points="125,10 95,100 165,40 85,40 155,100" />
  <polygon points="210,10 180,100 250,40 170,40 240,100" />
</svg>
```

#### CSS

We include a [stroke](Web-CSS-Reference-Properties-stroke--f64804a01d.md) and [stroke-width](Web-CSS-Reference-Properties-stroke-width--f33b619d37.md) making the polygon path line visible.

Each `polygon` has a gradient background set using the [fill](Web-CSS-Reference-Properties-fill--2112d9f858.md) property; the gradient's `id` is the `url()` parameter. We set `magenta` as the fallback color.

We define the opacity of the stops of each gradient using the `stop-opacity` property.

The SVG has a striped background to make the transparency settings more apparent.

```css hidden
svg {
  border: 1px solid;
  height: calc(100vh - 20px);
  margin-bottom: 10px;
  background: repeating-linear-gradient(
    to top left,
    white 0 9px,
    black 9px 10px
  );
}
```

```css
polygon {
  stroke: #333333;
  stroke-width: 1px;
}
polygon:nth-of-type(1) {
  fill: url("#myGradient1") magenta;
}
polygon:nth-of-type(2) {
  fill: url("#myGradient2") magenta;
}
polygon:nth-of-type(3) {
  fill: url("#myGradient3") magenta;
}

#myGradient1 stop {
  stop-opacity: 1;
}
#myGradient2 stop {
  stop-opacity: 0.8;
}
#myGradient3 stop {
  stop-opacity: 25%;
}
```

#### Results

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/stop-opacity)

The first star is fully opaque. The fill of the second star is 80% opaque because the color stops are slightly translucent; the `stop-opacity: 0.8;` overrode the `stop-opacity="1"` element attribute value. The fill of the last star is barely noticeable with color stops that are 25% opaque. Note the stroke is the same opaque dark gray in all cases.

> [!NOTE]
> Because we used the same `stop-opacity` value for all the sibling `<stop>` elements in the linear gradient, we could have instead used a single `<linearGradient>` with fully opaque stops, and set a value for each `<polygon>`s [fill-opacity](Web-CSS-Reference-Properties-fill-opacity--33ffc6d0a6.md) property instead.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/stop-opacity)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/stop-opacity)

## See also

- SVG [stop-opacity](../web-svg/Web-SVG-Reference-Attribute-stop-opacity--5631e719b3.md) attribute
- Presentation properties: `stop-opacity`, [clip-rule](Web-CSS-Reference-Properties-clip-rule--608734456b.md), [color-interpolation-filters](Web-CSS-Reference-Properties-color-interpolation-filters--a9263a7cc3.md), [fill-opacity](Web-CSS-Reference-Properties-fill-opacity--33ffc6d0a6.md), [fill-rule](Web-CSS-Reference-Properties-fill-rule--dbadb93b64.md), [fill](Web-CSS-Reference-Properties-fill--2112d9f858.md), [marker-end](Web-CSS-Reference-Properties-marker-end--6a72bc9041.md), [marker-mid](Web-CSS-Reference-Properties-marker-mid--dd056a90cd.md), [marker-start](Web-CSS-Reference-Properties-marker-start--fd20c1d2a9.md), [shape-rendering](Web-CSS-Reference-Properties-shape-rendering--6ea9e1622d.md), [stop-color](Web-CSS-Reference-Properties-stop-color--d16b258e21.md), [stroke](Web-CSS-Reference-Properties-stroke--f64804a01d.md), [stroke-dasharray](Web-CSS-Reference-Properties-stroke-dasharray--564f833c4b.md), [stroke-dashoffset](Web-CSS-Reference-Properties-stroke-dashoffset--3ffbf71ecf.md), [stroke-linecap](Web-CSS-Reference-Properties-stroke-linecap--f9c429a32f.md), [stroke-linejoin](Web-CSS-Reference-Properties-stroke-linejoin--ab588a0cc1.md), [stroke-miterlimit](Web-CSS-Reference-Properties-stroke-miterlimit--6e75d3b483.md), [stroke-opacity](Web-CSS-Reference-Properties-stroke-opacity--a40546dfa5.md), [stroke-width](Web-CSS-Reference-Properties-stroke-width--f33b619d37.md), [text-anchor](Web-CSS-Reference-Properties-text-anchor--415157a77f.md), and [vector-effect](Web-CSS-Reference-Properties-vector-effect--ce5f81674b.md)
- [opacity](https://developer.mozilla.org/en-US/docs/Web/CSS/opacity)
- [background-color](Web-CSS-Reference-Properties-background-color--6a508a7d92.md)
- [&lt;color&gt;](Web-CSS-Reference-Values-color_value--d48afe8bad.md)
- [basic-shape](Web-CSS-Reference-Values-basic-shape--66ab761de4.md) data type
