---
title: MDN — <feGaussianBlur>
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/feGaussianBlur
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: f03d6065bfd3881e457580786bd85d573e217e3590584944451fb33248df9c66
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 169
---

# MDN — <feGaussianBlur>

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [SVGFEGaussianBlurElement](../web-api/Web-API-SVGFEGaussianBlurElement--f3c3902441.md) · [SVG: Scalable Vector Graphics](Web-SVG--08f1599d21.md) · [SVG Attribute reference](Web-SVG-Reference-Attribute--f1085f013b.md) · [color-interpolation-filters](Web-SVG-Reference-Attribute-color-interpolation-filters--865b49753c.md) · [edgeMode](Web-SVG-Reference-Attribute-edgeMode--e97f7f0ff0.md) · [height](Web-SVG-Reference-Attribute-height--6ea23a439b.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/feGaussianBlur) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/svg/reference/element/fegaussianblur/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/svg/reference/element/fegaussianblur/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `svg-element`
- browser-compat: `svg.elements.feGaussianBlur`

## Reference text

The **`<feGaussianBlur>`** [SVG](Web-SVG--08f1599d21.md) filter primitive blurs the input image by the amount specified in [stdDeviation](Web-SVG-Reference-Attribute-stdDeviation--6f51b9a134.md), which defines the bell-curve.

Like other filter primitives, it handles color components in the `linearRGB` [color space](https://developer.mozilla.org/en-US/docs/Glossary/color%20space) by default. You can use [color-interpolation-filters](Web-SVG-Reference-Attribute-color-interpolation-filters--865b49753c.md) to use `sRGB` instead.

A Gaussian blur can extend beyond the bounds of the input image. The [filter](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/filter) element's [x](Web-SVG-Reference-Attribute-x--a348685381.md), [y](Web-SVG-Reference-Attribute-y--3af3269b37.md), [width](Web-SVG-Reference-Attribute-width--839b83089b.md), and [height](Web-SVG-Reference-Attribute-height--6ea23a439b.md) attributes define the filter region within which the blurred output is rendered; pixels outside this region are clipped. By default, `x` and `y` are `-10%` and `width` and `height` are `120%`, providing a margin for the blur to spread. For larger [stdDeviation](Web-SVG-Reference-Attribute-stdDeviation--6f51b9a134.md) values, expand the filter region further.
For example:

```svg
<filter x="-30%" y="-30%" width="160%" height="160%">
```

## Usage context

[MDN svginfo](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/feGaussianBlur)

## Attributes

- [in](Web-SVG-Reference-Attribute-in--ab60e032e2.md)
- [stdDeviation](Web-SVG-Reference-Attribute-stdDeviation--6f51b9a134.md)
- [edgeMode](Web-SVG-Reference-Attribute-edgeMode--e97f7f0ff0.md)
- [Filter primitive attributes](Web-SVG-Reference-Attribute--f1085f013b.md): [x](Web-SVG-Reference-Attribute-x--a348685381.md), [y](Web-SVG-Reference-Attribute-y--3af3269b37.md), [width](Web-SVG-Reference-Attribute-width--839b83089b.md), [height](Web-SVG-Reference-Attribute-height--6ea23a439b.md), [result](Web-SVG-Reference-Attribute-result--3fb2e6be66.md)

## DOM Interface

This element implements the [SVGFEGaussianBlurElement](../web-api/Web-API-SVGFEGaussianBlurElement--f3c3902441.md) interface.

## Example

### Basic example

#### SVG

```html
<svg
  width="230"
  height="120"
  xmlns="http://www.w3.org/2000/svg"
  xmlns:xlink="http://www.w3.org/1999/xlink">
  <filter id="blurMe">
    <feGaussianBlur in="SourceGraphic" stdDeviation="5" />
  </filter>

  <circle cx="60" cy="60" r="50" fill="green" />

  <circle cx="170" cy="60" r="50" fill="green" filter="url(#blurMe)" />
</svg>
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/feGaussianBlur)

### Drop shadow example

#### SVG

```html
<svg
  width="120"
  height="120"
  xmlns="http://www.w3.org/2000/svg"
  xmlns:xlink="http://www.w3.org/1999/xlink">
  <filter id="dropShadow">
    <feGaussianBlur in="SourceAlpha" stdDeviation="3" />
    <feOffset dx="2" dy="4" />
    <feMerge>
      <feMergeNode />
      <feMergeNode in="SourceGraphic" />
    </feMerge>
  </filter>

  <circle cx="60" cy="60" r="50" fill="green" filter="url(#dropShadow)" />
</svg>
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/feGaussianBlur)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/feGaussianBlur)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/feGaussianBlur)

## See also

- [SVG Filter primitive attributes](Web-SVG-Reference-Attribute--f1085f013b.md)
- [filter](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/filter)
- [feBlend](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/feBlend)
- [feColorMatrix](Web-SVG-Reference-Element-feColorMatrix--390ec51ce1.md)
- [feComponentTransfer](Web-SVG-Reference-Element-feComponentTransfer--243c1b4185.md)
- [feComposite](Web-SVG-Reference-Element-feComposite--dadac4b47f.md)
- [feConvolveMatrix](Web-SVG-Reference-Element-feConvolveMatrix--d7e3ad2428.md)
- [feDiffuseLighting](Web-SVG-Reference-Element-feDiffuseLighting--4d791ee2b4.md)
- [feDisplacementMap](Web-SVG-Reference-Element-feDisplacementMap--c97c7eee75.md)
- [feFlood](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/feFlood)
- [feImage](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/feImage)
- [feMerge](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/feMerge)
- [feMorphology](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/feMorphology)
- [feOffset](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/feOffset)
- [feSpecularLighting](Web-SVG-Reference-Element-feSpecularLighting--02b7e511c9.md)
- [feTile](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/feTile)
- [feTurbulence](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/feTurbulence)
- [SVG tutorial: Filter effects](Web-SVG-Tutorials-SVG_from_scratch-Filter_effects--8576db6e27.md)
