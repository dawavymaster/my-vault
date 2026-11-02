---
title: MDN — `flood-opacity` CSS property
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/flood-opacity
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: e6751c03193bbcf9e0ba5e90df874229ae7fa83c43947b6b8a3780f4ed34d1b1
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 330
---

# MDN — `flood-opacity` CSS property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSS: Cascading Style Sheets](Web-CSS--2f6ea8623d.md) · [`background-image` CSS property](Web-CSS-Reference-Properties-background-image--c0ca0e4545.md) · [`box-shadow` CSS property](Web-CSS-Reference-Properties-box-shadow--3671c335c8.md) · [`fill` CSS property](Web-CSS-Reference-Properties-fill--2112d9f858.md) · [`flood-color` CSS property](Web-CSS-Reference-Properties-flood-color--e958762eb2.md) · [`height` CSS property](Web-CSS-Reference-Properties-height--40f535d07f.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/flood-opacity) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/flood-opacity/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/flood-opacity/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-property`
- browser-compat: `css.properties.flood-opacity`

## Reference text

The **`flood-opacity`** [CSS](Web-CSS--2f6ea8623d.md) property defines the opacity of the current filter primitive subregion in [feFlood](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/feFlood) and [feDropShadow](../web-svg/Web-SVG-Reference-Element-feDropShadow--2723564776.md) elements within a [filter](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/filter). If present, it overrides the element's [flood-opacity](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/flood-opacity) attribute.

The property value impacts the [flood-color](Web-CSS-Reference-Properties-flood-color--e958762eb2.md)'s alpha channel; it can increase the transparency of a `flood-color` but cannot make the color defined by the `flood-color` property more opaque.

> [!NOTE]
> The `flood-opacity` property only applies to [feFlood](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/feFlood) and [feDropShadow](../web-svg/Web-SVG-Reference-Element-feDropShadow--2723564776.md) elements nested in an [svg](../web-svg/Web-SVG-Reference-Element-svg--60b6fdde87.md). It doesn't apply to other SVG, HTML, or pseudo-elements.

## Syntax

```css
/* numeric and percentage values */
flood-opacity: 0.2;
flood-opacity: 20%;

/* Global values */
flood-opacity: inherit;
flood-opacity: initial;
flood-opacity: revert;
flood-opacity: revert-layer;
flood-opacity: unset;
```

### Values

The `<opacity-value>` is a [number](Web-CSS-Reference-Values-number--b3ba697ee0.md) or [percentage](Web-CSS-Reference-Values-percentage--0da59b43b6.md) denoting the opacity of the SVG gradient `<flood>` element.

- [number](Web-CSS-Reference-Values-number--b3ba697ee0.md)
  - : A numeric value between `0` and `1`, inclusive.

- [percentage](Web-CSS-Reference-Values-percentage--0da59b43b6.md)
  - : A percentage value between `0%` and `100%`, inclusive.

With `0` or `0%` set, the flood is fully transparent. With `1` or `100%` set, the element is the full opacity of the `flood-color` value, which may or may not be partially opaque.

## Formal definition

[MDN CSSInfo](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/flood-opacity)

## Formal syntax

[MDN csssyntax](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/flood-opacity)

## Examples

### Defining the flood opacity of a filter

This example demonstrates the basic use case of `flood-opacity`, and how the CSS `flood-opacity` property takes precedence over the `flood-opacity` attribute.

#### HTML

We have an SVG with a few [filter](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/filter) elements, each with a [feFlood](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/feFlood) child. The `<feFlood>` define the filters as `seagreen`, with the first being declared by its `flood-opacity` attribute as fully opaque and the second being fully transparent. We included two [rect](../web-svg/Web-SVG-Reference-Element-rect--d2d983ef69.md) elements, each with a filter attribute.

```html
<svg viewBox="0 0 420 120" xmlns="http://www.w3.org/2000/svg">
  <filter id="flood1">
    <feFlood flood-color="seagreen" flood-opacity="1" />
  </filter>
  <filter id="flood2">
    <feFlood flood-color="seagreen" flood-opacity="0" />
  </filter>

  <rect id="r1" filter="url(#flood1)" />
  <rect id="r2" filter="url(#flood2)" />
</svg>
```

#### CSS

We define the [height](Web-CSS-Reference-Properties-height--40f535d07f.md), [width](Web-CSS-Reference-Properties-width--b5ceaed3be.md), [x](Web-CSS-Reference-Properties-x--6a1601bb89.md), and [y](Web-CSS-Reference-Properties-y--9453ddcb17.md),positioning of our rectangles with CSS, and include a repeating linear gradient as a [background-image](Web-CSS-Reference-Properties-background-image--c0ca0e4545.md) on the SVG so the opacity of the flood-color is more apparent:

```css
svg {
  background-image: repeating-linear-gradient(
    45deg,
    transparent 0 9px,
    #cccccc 0px 10px
  );
}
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

We then apply different flood opacity values to the `<feFlood>` elements using the CSS `flood-opacity`: property:

```css
#flood1 feFlood {
  flood-opacity: 0.5;
}
#flood2 feFlood {
  flood-opacity: 90%;
}
```

#### Results

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/flood-opacity)

The attributes defined the first square as fully opaque and the second as fully transparent, but these values were overridden by the CSS `flood-opacity` values. The seagreen filters are 50% and 90% opaque, respectively.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/flood-opacity)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/flood-opacity)

## See also

- [flood-color](Web-CSS-Reference-Properties-flood-color--e958762eb2.md)
- [fill](Web-CSS-Reference-Properties-fill--2112d9f858.md)
- [stop-opacity](Web-CSS-Reference-Properties-stop-opacity--16f5da1a6e.md)
- [stroke-opacity](Web-CSS-Reference-Properties-stroke-opacity--a40546dfa5.md)
- [opacity](https://developer.mozilla.org/en-US/docs/Web/CSS/opacity)
- [box-shadow](Web-CSS-Reference-Properties-box-shadow--3671c335c8.md)
- [text-shadow](Web-CSS-Reference-Properties-text-shadow--9335a81d9c.md)
- [filter-function](Web-CSS-Reference-Values-filter-function--616cecbe21.md), including [opacity()](Web-CSS-Reference-Values-filter-function-opacity--9796d6f08a.md)
- SVG [flood-opacity](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/flood-opacity) attribute
