---
title: MDN — <feDisplacementMap>
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/feDisplacementMap
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 39943fd92a3debb7bb46c3b466c7cb4bae7146d3ceedbb6f5355654c439c8f5d
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 153
---

# MDN — <feDisplacementMap>

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [SVGFEDisplacementMapElement](../web-api/Web-API-SVGFEDisplacementMapElement--39fd10283a.md) · [SVG: Scalable Vector Graphics](Web-SVG--08f1599d21.md) · [SVG Attribute reference](Web-SVG-Reference-Attribute--f1085f013b.md) · [color-interpolation-filters](Web-SVG-Reference-Attribute-color-interpolation-filters--865b49753c.md) · [height](Web-SVG-Reference-Attribute-height--6ea23a439b.md) · [in](Web-SVG-Reference-Attribute-in--ab60e032e2.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/feDisplacementMap) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/svg/reference/element/fedisplacementmap/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/svg/reference/element/fedisplacementmap/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `svg-element`
- browser-compat: `svg.elements.feDisplacementMap`

## Reference text

The **`<feDisplacementMap>`** [SVG](Web-SVG--08f1599d21.md) filter primitive uses the pixel values from the image from [in2](Web-SVG-Reference-Attribute-in2--c9059480d9.md) to spatially displace the image from [in](Web-SVG-Reference-Attribute-in--ab60e032e2.md).

The formula for the transformation looks like this:

`P'(x,y) ← P(x + scale * (XC(x,y) - 0.5), y + scale * (YC(x,y) - 0.5))`

where `P(x,y)` is the input image, [in](Web-SVG-Reference-Attribute-in--ab60e032e2.md), and `P'(x,y)` is the destination. `XC(x,y)` and `YC(x,y)` are the component values of the channel designated by [xChannelSelector](Web-SVG-Reference-Attribute-xChannelSelector--1059ba37f6.md) and [yChannelSelector](Web-SVG-Reference-Attribute-yChannelSelector--4264c93ffd.md).

Like other filter primitives, it handles color components in the `linearRGB` [color space](https://developer.mozilla.org/en-US/docs/Glossary/color%20space) by default. You can use [color-interpolation-filters](Web-SVG-Reference-Attribute-color-interpolation-filters--865b49753c.md) to use `sRGB` instead.

## Usage context

[MDN svginfo](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/feDisplacementMap)

## Attributes

- [in](Web-SVG-Reference-Attribute-in--ab60e032e2.md)
- [in2](Web-SVG-Reference-Attribute-in2--c9059480d9.md)
- [scale](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/scale)
- [xChannelSelector](Web-SVG-Reference-Attribute-xChannelSelector--1059ba37f6.md)
- [yChannelSelector](Web-SVG-Reference-Attribute-yChannelSelector--4264c93ffd.md)
- [Filter primitive attributes](Web-SVG-Reference-Attribute--f1085f013b.md): [x](Web-SVG-Reference-Attribute-x--a348685381.md), [y](Web-SVG-Reference-Attribute-y--3af3269b37.md), [width](Web-SVG-Reference-Attribute-width--839b83089b.md), [height](Web-SVG-Reference-Attribute-height--6ea23a439b.md), [result](Web-SVG-Reference-Attribute-result--3fb2e6be66.md)

## DOM Interface

This element implements the [SVGFEDisplacementMapElement](../web-api/Web-API-SVGFEDisplacementMapElement--39fd10283a.md) interface.

## Example

```html
<svg
  width="200"
  height="200"
  viewBox="0 0 220 220"
  xmlns="http://www.w3.org/2000/svg">
  <filter id="displacementFilter">
    <feTurbulence
      type="turbulence"
      baseFrequency="0.05"
      numOctaves="2"
      result="turbulence" />
    <feDisplacementMap
      in2="turbulence"
      in="SourceGraphic"
      scale="50"
      xChannelSelector="R"
      yChannelSelector="G" />
  </filter>

  <circle cx="100" cy="100" r="100" filter="url(#displacementFilter)" />
</svg>
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/feDisplacementMap)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/feDisplacementMap)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/feDisplacementMap)

## See also

- [SVG filter primitive attributes](Web-SVG-Reference-Attribute--f1085f013b.md)
- [filter](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/filter)
- [animate](Web-SVG-Reference-Element-animate--d9c99ed604.md)
- [set](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/set)
- [feBlend](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/feBlend)
- [feColorMatrix](Web-SVG-Reference-Element-feColorMatrix--390ec51ce1.md)
- [feComponentTransfer](Web-SVG-Reference-Element-feComponentTransfer--243c1b4185.md)
- [feComposite](Web-SVG-Reference-Element-feComposite--dadac4b47f.md)
- [feConvolveMatrix](Web-SVG-Reference-Element-feConvolveMatrix--d7e3ad2428.md)
- [feDiffuseLighting](Web-SVG-Reference-Element-feDiffuseLighting--4d791ee2b4.md)
- [feFlood](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/feFlood)
- [feGaussianBlur](Web-SVG-Reference-Element-feGaussianBlur--6b45b2b23b.md)
- [feImage](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/feImage)
- [feMerge](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/feMerge)
- [feMorphology](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/feMorphology)
- [feOffset](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/feOffset)
- [feSpecularLighting](Web-SVG-Reference-Element-feSpecularLighting--02b7e511c9.md)
- [feTile](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/feTile)
- [feTurbulence](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/feTurbulence)
- [SVG tutorial: Filter effects](Web-SVG-Tutorials-SVG_from_scratch-Filter_effects--8576db6e27.md)
