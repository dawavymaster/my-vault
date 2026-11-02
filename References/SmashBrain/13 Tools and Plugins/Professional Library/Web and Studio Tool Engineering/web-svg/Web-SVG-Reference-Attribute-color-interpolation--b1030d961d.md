---
title: MDN — color-interpolation
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/color-interpolation
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: b5d0c9e1f7adf8366ffbc05389a1febe84016cf5230e5d3a1f101ddd8a793185
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 431
---

# MDN — color-interpolation

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [`color-interpolation` CSS property](../web-css/Web-CSS-Reference-Properties-color-interpolation--fdbf06d2b7.md) · [color-interpolation-filters](Web-SVG-Reference-Attribute-color-interpolation-filters--865b49753c.md) · [fill](Web-SVG-Reference-Attribute-fill--913823b09f.md) · [href](Web-SVG-Reference-Attribute-href--2c62bf6c53.md) · [stroke](Web-SVG-Reference-Attribute-stroke--ddfb30d3e1.md) · [<a>](Web-SVG-Reference-Element-a--808a2fe716.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/color-interpolation) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/svg/reference/attribute/color-interpolation/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/svg/reference/attribute/color-interpolation/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `svg-attribute`
- browser-compat: `svg.global_attributes.color-interpolation`

## Reference text

The **`color-interpolation`** attribute specifies the color space for gradient interpolations, color animations, and alpha compositing.

> [!NOTE]
> For filter effects, the [color-interpolation-filters](Web-SVG-Reference-Attribute-color-interpolation-filters--865b49753c.md) property controls which color space is used.

The `color-interpolation` property chooses between color operations occurring in the sRGB color space or in a (light energy linear) linearized RGB color space. Having chosen the appropriate color space, component-wise linear interpolation is used.

When a child element is blended into a background, the value of the `color-interpolation` property on the child determines the type of blending, not the value of the `color-interpolation` on the parent. For gradients which make use of the [href](Web-SVG-Reference-Attribute-href--2c62bf6c53.md) or the deprecated [xlink:href](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/xlink:href) attribute to reference another gradient, the gradient uses the property's value from the gradient element which is directly referenced by the [fill](Web-SVG-Reference-Attribute-fill--913823b09f.md) or [stroke](Web-SVG-Reference-Attribute-stroke--ddfb30d3e1.md) property. When animating colors, color interpolation is performed according to the value of the `color-interpolation` property on the element being animated.

> [!NOTE]
> As a presentation attribute, `color-interpolation` also has a CSS property counterpart: [color-interpolation](../web-css/Web-CSS-Reference-Properties-color-interpolation--fdbf06d2b7.md). When both are specified, the CSS property takes priority.

You can use this attribute with the following SVG elements:

- [a](Web-SVG-Reference-Element-a--808a2fe716.md)
- [animate](Web-SVG-Reference-Element-animate--d9c99ed604.md)
- [circle](Web-SVG-Reference-Element-circle--f7e216ea62.md)
- [clipPath](Web-SVG-Reference-Element-clipPath--cae613e8c3.md)
- [defs](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/defs)
- [ellipse](Web-SVG-Reference-Element-ellipse--bc63be7a7a.md)
- [foreignObject](Web-SVG-Reference-Element-foreignObject--fac76a5834.md)
- [g](Web-SVG-Reference-Element-g--49134b8073.md)
- [image](Web-SVG-Reference-Element-image--eaee3ac2cb.md)
- [line](Web-SVG-Reference-Element-line--47945d4044.md)
- [linearGradient](Web-SVG-Reference-Element-linearGradient--b644dd0828.md)
- [marker](Web-SVG-Reference-Element-marker--2d57f05807.md)
- [mask](Web-SVG-Reference-Element-mask--c937f72503.md)
- [path](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/path)
- [pattern](Web-SVG-Reference-Element-pattern--5e0d223c5b.md)
- [polygon](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/polygon)
- [polyline](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/polyline)
- [radialGradient](Web-SVG-Reference-Element-radialGradient--e446ede516.md)
- [rect](Web-SVG-Reference-Element-rect--d2d983ef69.md)
- [svg](Web-SVG-Reference-Element-svg--60b6fdde87.md)
- [switch](Web-SVG-Reference-Element-switch--8e8b2f5916.md)
- [symbol](Web-SVG-Reference-Element-symbol--144acb750d.md)
- [text](Web-SVG-Reference-Element-text--d3ea856586.md)
- [textPath](Web-SVG-Reference-Element-textPath--757425084c.md)
- [tspan](Web-SVG-Reference-Element-tspan--798788b2ac.md)
- [use](Web-SVG-Reference-Element-use--b16e1da4ab.md)

## Usage notes

<table class="properties">
  <tbody>
    <tr>
      <th scope="row">Value</th>
      <td><code>auto</code> | <code>sRGB</code> | <code>linearRGB</code></td>
    </tr>
    <tr>
      <th scope="row">Default value</th>
      <td><code>sRGB</code></td>
    </tr>
    <tr>
      <th scope="row">Animatable</th>
      <td>discrete</td>
    </tr>
  </tbody>
</table>

- `auto`
  - : Indicates that the user agent can choose either the `sRGB` or `linearRGB` spaces for color interpolation. This option indicates that the author doesn't require that color interpolation occur in a particular color space.
- `sRGB`
  - : Indicates that color interpolation should occur in the sRGB color space.
- `linearRGB`
  - : Indicates that color interpolation should occur in the linearized RGB color space as described in [the sRGB specification](https://webstore.iec.ch/en/publication/6169).

## Example

This example shows four SVGs, each with a [rect](Web-SVG-Reference-Element-rect--d2d983ef69.md) element and a different gradient used as a fill for the `<rect>`. The first two SVGs use [linearGradient](Web-SVG-Reference-Element-linearGradient--b644dd0828.md) and the second two use [radialGradient](Web-SVG-Reference-Element-radialGradient--e446ede516.md) elements. In unsupported browsers, the gradient looks the same.

In this first SVG, the `color-interpolation` attribute is not included on the `<linearGradient>` element, which defaults to `sRGB`.

```css hidden
svg {
  display: block;
}
```

```html
<svg width="450" height="70">
  <title>
    Example of linearGradient excluding the color-interpolation attribute
  </title>
  <defs>
    <linearGradient id="gradientDefault">
      <stop offset="0%" stop-color="white" />
      <stop offset="25%" stop-color="blue" />
      <stop offset="50%" stop-color="white" />
      <stop offset="75%" stop-color="red" />
      <stop offset="100%" stop-color="white" />
    </linearGradient>
  </defs>
  <rect
    x="0"
    y="0"
    width="400"
    height="40"
    fill="url(#gradientDefault)"
    stroke="black" />
  <text x="0" y="60" font-family="courier" font-size="16">
    color-interpolation not set
  </text>
</svg>
```

In this second SVG, the `color-interpolation` attribute is included on the `<linearGradient>` element and set to `linearRGB`.

```html
<svg width="450" height="70">
  <title>
    Example of linearGradient using the color-interpolation attribute
  </title>
  <defs>
    <linearGradient id="gradientLinearRGB" color-interpolation="linearRGB">
      <stop offset="0%" stop-color="white" />
      <stop offset="25%" stop-color="blue" />
      <stop offset="50%" stop-color="white" />
      <stop offset="75%" stop-color="red" />
      <stop offset="100%" stop-color="white" />
    </linearGradient>
  </defs>
  <rect
    x="0"
    y="0"
    width="400"
    height="40"
    fill="url(#gradientLinearRGB)"
    stroke="black" />
  <text x="0" y="60" font-family="courier" font-size="16">
    color-interpolation="linearRGB"
  </text>
</svg>
```

In this third SVG, the `color-interpolation` attribute is not included on the `<radialGradient>` element, which defaults to `sRGB`.

```html
<svg width="450" height="70">
  <title>
    Example of radialGradient excluding the color-interpolation attribute
  </title>
  <defs>
    <radialGradient id="none">
      <stop offset="0%" stop-color="red" />
      <stop offset="100%" stop-color="gold" />
    </radialGradient>
  </defs>
  <rect x="0" y="0" width="400" height="40" fill="url(#none)" stroke="black" />
  <text x="0" y="60" font-family="courier" font-size="16">
    color-interpolation not set
  </text>
</svg>
```

In this fourth SVG, the `color-interpolation` attribute is included on the `<radialGradient>` element and set to `linearRGB`.

```html
<svg width="450" height="70">
  <title>
    Example of radialGradient using the color-interpolation attribute
  </title>
  <defs>
    <radialGradient id="radLinearRGB" color-interpolation="linearRGB">
      <stop offset="0%" stop-color="red" />
      <stop offset="100%" stop-color="gold" />
    </radialGradient>
  </defs>
  <rect
    x="0"
    y="0"
    width="400"
    height="40"
    fill="url(#radLinearRGB)"
    stroke="black" />
  <text x="0" y="60" font-family="courier" font-size="16">
    color-interpolation="linearRGB" (SVG attr)
  </text>
</svg>
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/color-interpolation)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/color-interpolation)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/color-interpolation)

## See also

- [linearGradient](Web-SVG-Reference-Element-linearGradient--b644dd0828.md)
- [radialGradient](Web-SVG-Reference-Element-radialGradient--e446ede516.md)
- CSS [color-interpolation](../web-css/Web-CSS-Reference-Properties-color-interpolation--fdbf06d2b7.md) property
- [sRGB specification](https://webstore.iec.ch/en/publication/6169)
- [color-interpolation-filters](Web-SVG-Reference-Attribute-color-interpolation-filters--865b49753c.md)
- [Computer color is broken](https://www.youtube.com/watch?v=LKnqECcg6Gw) - popular demonstration of linearRGB
