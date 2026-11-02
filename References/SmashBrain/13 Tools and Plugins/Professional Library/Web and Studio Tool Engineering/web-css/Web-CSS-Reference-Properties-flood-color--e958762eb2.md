---
title: MDN — `flood-color` CSS property
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/flood-color
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 3340375e0e9c8a91ea00f69b5f3f41d29c8131a24b056763af59a08317197266
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 234
---

# MDN — `flood-color` CSS property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSS: Cascading Style Sheets](Web-CSS--2f6ea8623d.md) · [`background-color` CSS property](Web-CSS-Reference-Properties-background-color--6a508a7d92.md) · [`box-shadow` CSS property](Web-CSS-Reference-Properties-box-shadow--3671c335c8.md) · [`fill` CSS property](Web-CSS-Reference-Properties-fill--2112d9f858.md) · [`flood-opacity` CSS property](Web-CSS-Reference-Properties-flood-opacity--e058011ba0.md) · [`height` CSS property](Web-CSS-Reference-Properties-height--40f535d07f.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/flood-color) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/flood-color/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/flood-color/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-property`
- browser-compat: `css.properties.flood-color`

## Reference text

The **`flood-color`** [CSS](Web-CSS--2f6ea8623d.md) property defines the color of the current filter primitive subregion in [feFlood](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/feFlood) and [feDropShadow](../web-svg/Web-SVG-Reference-Element-feDropShadow--2723564776.md) elements within a [filter](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/filter). If present, it overrides the element's [flood-color](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/flood-color) attribute.

> [!NOTE]
> The `flood-color` property only applies to [feFlood](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/feFlood) and [feDropShadow](../web-svg/Web-SVG-Reference-Element-feDropShadow--2723564776.md) elements nested in an [svg](../web-svg/Web-SVG-Reference-Element-svg--60b6fdde87.md). It doesn't apply to other SVG, HTML, or pseudo-elements.

## Syntax

```css
/* <color> values */
flood-color: red;
flood-color: hsl(120deg 75% 25% / 60%);
flood-color: currentColor;

/* Global values */
flood-color: inherit;
flood-color: initial;
flood-color: revert;
flood-color: revert-layer;
flood-color: unset;
```

### Values

This property is specified as one `<color>` value:

- [&lt;color&gt;](Web-CSS-Reference-Values-color_value--d48afe8bad.md)
  - : The flood's color. This can be any valid CSS [&lt;color&gt;](Web-CSS-Reference-Values-color_value--d48afe8bad.md) value.

## Formal definition

[MDN CSSInfo](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/flood-color)

## Formal syntax

[MDN csssyntax](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/flood-color)

## Examples

### Defining the color of a filters flood

This example demonstrates the basic use case of `flood-color`, and how the CSS `flood-color` property takes precedence over the `flood-color` attribute.

#### HTML

We have an SVG with two [filter](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/filter) elements, each with a [feFlood](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/feFlood) child. Each `<feFlood>` element includes the SVG `flood-color` attribute defining the flood color as `seagreen`. We included two [rect](../web-svg/Web-SVG-Reference-Element-rect--d2d983ef69.md) elements with a filter attribute; this is where the filters will be displayed.

```html
<svg viewBox="0 0 420 120" xmlns="http://www.w3.org/2000/svg">
  <filter id="flood1">
    <feFlood flood-color="seagreen" />
  </filter>
  <filter id="flood2">
    <feFlood flood-color="seagreen" />
  </filter>

  <rect id="r1" filter="url(#flood1)" />
  <rect id="r2" filter="url(#flood2)" />
</svg>
```

#### CSS

We define the size and position of our `<rect>` using the CSS [height](Web-CSS-Reference-Properties-height--40f535d07f.md), [width](Web-CSS-Reference-Properties-width--b5ceaed3be.md), [x](Web-CSS-Reference-Properties-x--6a1601bb89.md), and [y](Web-CSS-Reference-Properties-y--9453ddcb17.md) properties:

```css
rect {
  width: 100px;
  height: 100px;
  x: 10px;
  y: 10px;
}
#r2 {
  x: 150px;
}
```

We then apply different flood color values to the `<feFlood>` elements using the CSS `flood-color` property. We use a named color and a 3-digit hexadecimal color, but we can use any valid CSS color syntax:

```css
#flood1 feFlood {
  flood-color: rebeccapurple;
}
#flood2 feFlood {
  flood-color: #ff3366;
}
```

#### Results

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/flood-color)

The attributes defined the squares as seagreen, but these values were overridden by the CSS `flood-color` values.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/flood-color)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/flood-color)

## See also

- [flood-opacity](Web-CSS-Reference-Properties-flood-opacity--e058011ba0.md)
- [color](https://developer.mozilla.org/en-US/docs/Web/CSS/color)
- [fill](Web-CSS-Reference-Properties-fill--2112d9f858.md)
- [lighting-color](Web-CSS-Reference-Properties-lighting-color--9f32bce7bd.md)
- [stop-color](Web-CSS-Reference-Properties-stop-color--d16b258e21.md)
- [stroke](Web-CSS-Reference-Properties-stroke--f64804a01d.md)
- [box-shadow](Web-CSS-Reference-Properties-box-shadow--3671c335c8.md)
- [text-shadow](Web-CSS-Reference-Properties-text-shadow--9335a81d9c.md)
- [background-color](Web-CSS-Reference-Properties-background-color--6a508a7d92.md)
- [&lt;color&gt;](Web-CSS-Reference-Values-color_value--d48afe8bad.md)
- [filter-function](Web-CSS-Reference-Values-filter-function--616cecbe21.md)
- SVG [flood-color](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/flood-color) attribute
