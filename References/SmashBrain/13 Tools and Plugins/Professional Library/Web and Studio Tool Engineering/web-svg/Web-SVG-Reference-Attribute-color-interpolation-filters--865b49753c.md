---
title: MDN — color-interpolation-filters
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/color-interpolation-filters
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 649e37ed103f76713435922c32e002dd1fc3f1ec1059d74ffada048a8ba91093
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 262
---

# MDN — color-interpolation-filters

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [RGB](../glossary/Glossary-RGB--2c5cf715e5.md) · [`color-interpolation-filters` CSS property](../web-css/Web-CSS-Reference-Properties-color-interpolation-filters--a9263a7cc3.md) · [color-interpolation](Web-SVG-Reference-Attribute-color-interpolation--b1030d961d.md) · [<feColorMatrix>](Web-SVG-Reference-Element-feColorMatrix--390ec51ce1.md) · [<feComponentTransfer>](Web-SVG-Reference-Element-feComponentTransfer--243c1b4185.md) · [<feComposite>](Web-SVG-Reference-Element-feComposite--dadac4b47f.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/color-interpolation-filters) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/svg/reference/attribute/color-interpolation-filters/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/svg/reference/attribute/color-interpolation-filters/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `svg-attribute`
- browser-compat: `svg.global_attributes.color-interpolation-filters`

## Reference text

The **`color-interpolation-filters`** attribute specifies the color space for imaging operations performed via filter effects.

> [!NOTE]
> This property just has an effect on filter operations. Therefore, it has no effect on filter primitives like [feOffset](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/feOffset), [feImage](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/feImage), [feTile](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/feTile) or [feFlood](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/feFlood).
>
> `color-interpolation-filters` has a different initial value than [color-interpolation](Web-SVG-Reference-Attribute-color-interpolation--b1030d961d.md). `color-interpolation-filters` has an initial value of `linearRGB`, whereas `color-interpolation` has an initial value of `sRGB`. Thus, in the default case, filter effects operations occur in the linearRGB color space, whereas all other color interpolations occur by default in the sRGB color space.
>
> It has no effect on filter functions, which operate in the [sRGB](../glossary/Glossary-RGB--2c5cf715e5.md) color space.

> [!NOTE]
> As a presentation attribute, `color-interpolation-filters` also has a CSS property counterpart: [color-interpolation-filters](../web-css/Web-CSS-Reference-Properties-color-interpolation-filters--a9263a7cc3.md). When both are specified, the CSS property takes priority.

You can use this attribute with the following SVG elements:

- [feBlend](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/feBlend)
- [feColorMatrix](Web-SVG-Reference-Element-feColorMatrix--390ec51ce1.md)
- [feComponentTransfer](Web-SVG-Reference-Element-feComponentTransfer--243c1b4185.md)
- [feComposite](Web-SVG-Reference-Element-feComposite--dadac4b47f.md)
- [feConvolveMatrix](Web-SVG-Reference-Element-feConvolveMatrix--d7e3ad2428.md)
- [feDiffuseLighting](Web-SVG-Reference-Element-feDiffuseLighting--4d791ee2b4.md)
- [feDisplacementMap](Web-SVG-Reference-Element-feDisplacementMap--c97c7eee75.md)
- [feDropShadow](Web-SVG-Reference-Element-feDropShadow--2723564776.md)
- [feFlood](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/feFlood)
- [feGaussianBlur](Web-SVG-Reference-Element-feGaussianBlur--6b45b2b23b.md)
- [feImage](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/feImage)
- [feMerge](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/feMerge)
- [feMorphology](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/feMorphology)
- [feOffset](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/feOffset)
- [feSpecularLighting](Web-SVG-Reference-Element-feSpecularLighting--02b7e511c9.md)
- [feTile](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/feTile)
- [feTurbulence](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/feTurbulence)

## Usage notes

<table class="properties">
  <tbody>
    <tr>
      <th scope="row">Value</th>
      <td><code>auto</code> | <code>sRGB</code> | <code>linearRGB</code></td>
    </tr>
    <tr>
      <th scope="row">Default value</th>
      <td><code>linearRGB</code></td>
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

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/color-interpolation-filters)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/color-interpolation-filters)

## See also

- SVG [color-interpolation](Web-SVG-Reference-Attribute-color-interpolation--b1030d961d.md) attribute
- CSS [color-interpolation-filters](../web-css/Web-CSS-Reference-Properties-color-interpolation-filters--a9263a7cc3.md) property
- [sRGB specification](https://webstore.iec.ch/en/publication/6169)
