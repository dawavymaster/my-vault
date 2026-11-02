---
title: MDN — `lighting-color` CSS property
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/lighting-color
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 24c9ede6de06d4f29ce9002db43d1bf7a60058348f06b3978f97c28c079082e4
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 277
---

# MDN — `lighting-color` CSS property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSS: Cascading Style Sheets](Web-CSS--2f6ea8623d.md) · [`background-color` CSS property](Web-CSS-Reference-Properties-background-color--6a508a7d92.md) · [`fill` CSS property](Web-CSS-Reference-Properties-fill--2112d9f858.md) · [`flood-color` CSS property](Web-CSS-Reference-Properties-flood-color--e958762eb2.md) · [`flood-opacity` CSS property](Web-CSS-Reference-Properties-flood-opacity--e058011ba0.md) · [`height` CSS property](Web-CSS-Reference-Properties-height--40f535d07f.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/lighting-color) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/lighting-color/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/lighting-color/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-property`
- browser-compat: `css.properties.lighting-color`

## Reference text

The **`lighting-color`** [CSS](Web-CSS--2f6ea8623d.md) property defines the color of the light source for the [feDiffuseLighting](../web-svg/Web-SVG-Reference-Element-feDiffuseLighting--4d791ee2b4.md) and [feSpecularLighting](../web-svg/Web-SVG-Reference-Element-feSpecularLighting--02b7e511c9.md) SVG lighting filter primitives within an SVG [filter](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/filter). If present, it overrides the element's [lighting-color](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/lighting-color) attribute.

> [!NOTE]
> The `lighting-color` property only applies to [feDiffuseLighting](../web-svg/Web-SVG-Reference-Element-feDiffuseLighting--4d791ee2b4.md) and [feSpecularLighting](../web-svg/Web-SVG-Reference-Element-feSpecularLighting--02b7e511c9.md) elements nested in an [svg](../web-svg/Web-SVG-Reference-Element-svg--60b6fdde87.md). It doesn't apply to other SVG, HTML, or pseudo-elements.

## Syntax

```css
/* <color> values */
lighting-color: red;
lighting-color: hsl(120deg 75% 25% / 60%);
lighting-color: currentColor;

/* Global values */
lighting-color: inherit;
lighting-color: initial;
lighting-color: revert;
lighting-color: revert-layer;
lighting-color: unset;
```

### Values

This property is specified as one `<color>` value:

- [&lt;color&gt;](Web-CSS-Reference-Values-color_value--d48afe8bad.md)
  - : The lighting's color. This can be any valid CSS [&lt;color&gt;](Web-CSS-Reference-Values-color_value--d48afe8bad.md) value.

## Formal definition

[MDN CSSInfo](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/lighting-color)

## Formal syntax

[MDN csssyntax](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/lighting-color)

## Examples

### Defining the color of filter lighting

This example demonstrates the basic use case of `lighting-color`, and how the CSS `lighting-color` property takes precedence over the `lighting-color` attribute.

#### HTML

We have an SVG with two [filter](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/filter) elements, one with a `<feDiffuseLighting>` and one with a `<feSpecularLighting>` child. Each includes the SVG `lighting-color` attribute defining the lighting color as `red`. Both of these children have a [fePointLight](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/fePointLight), the required child that sets the light source. We included two [rect](../web-svg/Web-SVG-Reference-Element-rect--d2d983ef69.md) elements with a filter attribute; this is where the filters will be displayed.

```html
<svg viewBox="0 0 420 120" xmlns="http://www.w3.org/2000/svg">
  <filter id="flood1">
    <feDiffuseLighting lighting-color="red">
      <fePointLight x="75" y="30" z="10" />
    </feDiffuseLighting>
  </filter>
  <filter id="flood2">
    <feSpecularLighting specularExponent="5" lighting-color="red">
      <fePointLight x="225" y="75" z="5" />
    </feSpecularLighting>
  </filter>

  <rect id="r1" filter="url(#flood1)" />
  <rect id="r2" filter="url(#flood2)" />
</svg>
```

#### CSS

We define the size and position of our `<rect>` using the CSS [height](Web-CSS-Reference-Properties-height--40f535d07f.md), [width](Web-CSS-Reference-Properties-width--b5ceaed3be.md), [x](Web-CSS-Reference-Properties-x--6a1601bb89.md), and [y](Web-CSS-Reference-Properties-y--9453ddcb17.md) properties. We also add a background image to the SVG to make any color alpha transparency more apparent:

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

We then apply different lighting color values to the filter's child elements using the CSS `lighting-color` property. We use a named color and a 3-digit hexadecimal color, but we can use any valid CSS color syntax:

```css
feDiffuseLighting {
  lighting-color: blue;
}

feSpecularLighting {
  lighting-color: #ff0099;
}
```

#### Results

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/lighting-color)

The attributes defined the color of both light filters as `red`, but these values were overridden by the CSS `lighting-color` values.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/lighting-color)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/lighting-color)

## See also

- [color](https://developer.mozilla.org/en-US/docs/Web/CSS/color)
- [fill](Web-CSS-Reference-Properties-fill--2112d9f858.md)
- [flood-color](Web-CSS-Reference-Properties-flood-color--e958762eb2.md)
- [stop-color](Web-CSS-Reference-Properties-stop-color--d16b258e21.md)
- [stroke](Web-CSS-Reference-Properties-stroke--f64804a01d.md)
- [flood-opacity](Web-CSS-Reference-Properties-flood-opacity--e058011ba0.md)
- [background-color](Web-CSS-Reference-Properties-background-color--6a508a7d92.md)
- [&lt;color&gt;](Web-CSS-Reference-Values-color_value--d48afe8bad.md)
- [filter-function](Web-CSS-Reference-Values-filter-function--616cecbe21.md)
- SVG [lighting-color](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/lighting-color) attribute
