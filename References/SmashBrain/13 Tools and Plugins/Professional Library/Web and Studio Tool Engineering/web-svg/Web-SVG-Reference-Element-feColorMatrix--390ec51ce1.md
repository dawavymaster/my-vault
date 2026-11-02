---
title: MDN — <feColorMatrix>
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/feColorMatrix
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 37008c95a2bf59346a8ec379e6421edf58048a1f0a42f871c8b8d722e0d0a239
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 319
---

# MDN — <feColorMatrix>

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [SVGFEColorMatrixElement](../web-api/Web-API-SVGFEColorMatrixElement--b3a7fe5f6c.md) · [SVG: Scalable Vector Graphics](Web-SVG--08f1599d21.md) · [SVG Attribute reference](Web-SVG-Reference-Attribute--f1085f013b.md) · [color-interpolation-filters](Web-SVG-Reference-Attribute-color-interpolation-filters--865b49753c.md) · [height](Web-SVG-Reference-Attribute-height--6ea23a439b.md) · [in](Web-SVG-Reference-Attribute-in--ab60e032e2.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/feColorMatrix) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/svg/reference/element/fecolormatrix/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/svg/reference/element/fecolormatrix/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `svg-element`
- browser-compat: `svg.elements.feColorMatrix`

## Reference text

The **`<feColorMatrix>`** [SVG](Web-SVG--08f1599d21.md) filter element changes colors based on a transformation matrix. Every pixel's color value `[R,G,B,A]` is [matrix multiplied](https://en.wikipedia.org/wiki/Matrix_multiplication) by a 5 by 5 color matrix to create new color `[R',G',B',A']`.

> [!NOTE]
> The prime symbol **`'`** is used in mathematics indicate the result of a transformation.

```plain
| R' |     | r1 r2 r3 r4 r5 |   | R |
| G' |     | g1 g2 g3 g4 g5 |   | G |
| B' |  =  | b1 b2 b3 b4 b5 | * | B |
| A' |     | a1 a2 a3 a4 a5 |   | A |
| 1  |     | 0  0  0  0  1  |   | 1 |
```

In simplified terms, below is how each color channel in the new pixel is calculated. The last row is ignored because its values are constant.

```plain
R' = r1*R + r2*G + r3*B + r4*A + r5
G' = g1*R + g2*G + g3*B + g4*A + g5
B' = b1*R + b2*G + b3*B + b4*A + b5
A' = a1*R + a2*G + a3*B + a4*A + a5
```

Take the amount of red in the new pixel, or `R'`:

It is the sum of:

- `r1` times the old pixel's red `R`,
- `r2` times the old pixel's green `G`,
- `r3` times of the old pixel's blue `B`,
- `r4` times the old pixel's alpha `A`,
- plus a shift `r5`.

These specified amounts can be any real number, though the final **R'** will be clamped between 0 and 1. The same goes for **G'**, **B'**, and **A'**.

```plain
R'      =      r1 * R      +        r2 * G      +       r3 * B      +       r4 * A       +       r5
New red = [ r1 * old red ] + [ r2 * old green ] + [ r3 * old Blue ] + [ r4 * old Alpha ] + [ shift of r5 ]
```

If, say, we want to make a completely black image redder, we can make the `r5` a positive real number _x_, boosting the redness on every pixel of the new image by _x_.

An **identity matrix** looks like this:

```plain
     R G B A W
R' | 1 0 0 0 0 |
G' | 0 1 0 0 0 |
B' | 0 0 1 0 0 |
A' | 0 0 0 1 0 |
```

In it, every new value is exactly 1 times its old value, with nothing else added. It is recommended to start manipulating the matrix from here.

Like other filter primitives, it handles color components in the `linearRGB` [color space](https://developer.mozilla.org/en-US/docs/Glossary/color%20space) by default. You can use [color-interpolation-filters](Web-SVG-Reference-Attribute-color-interpolation-filters--865b49753c.md) to use `sRGB` instead.

## Usage context

[MDN svginfo](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/feColorMatrix)

## Attributes

- [in](Web-SVG-Reference-Attribute-in--ab60e032e2.md)
- [type](Web-SVG-Reference-Attribute-type--363e247f95.md): Values include `matrix`, `saturate`, `hueRotate`, and `luminanceToAlpha`
- [values](Web-SVG-Reference-Attribute-values--1e05383ab9.md): The value for the matrix type set in the `type` attribute
- [Filter primitive attributes](Web-SVG-Reference-Attribute--f1085f013b.md): [x](Web-SVG-Reference-Attribute-x--a348685381.md), [y](Web-SVG-Reference-Attribute-y--3af3269b37.md), [width](Web-SVG-Reference-Attribute-width--839b83089b.md), [height](Web-SVG-Reference-Attribute-height--6ea23a439b.md), [result](Web-SVG-Reference-Attribute-result--3fb2e6be66.md)

## DOM Interface

This element implements the [SVGFEColorMatrixElement](../web-api/Web-API-SVGFEColorMatrixElement--b3a7fe5f6c.md) interface.

## Example

### SVG

```html
<svg
  width="100%"
  height="100%"
  viewBox="0 0 150 500"
  preserveAspectRatio="xMidYMid meet"
  xmlns="http://www.w3.org/2000/svg"
  xmlns:xlink="http://www.w3.org/1999/xlink">
  <!-- ref -->
  <defs>
    <g id="circles">
      <circle cx="30" cy="30" r="20" fill="blue" fill-opacity="0.5" />
      <circle cx="20" cy="50" r="20" fill="green" fill-opacity="0.5" />
      <circle cx="40" cy="50" r="20" fill="red" fill-opacity="0.5" />
    </g>
  </defs>
  <use href="#circles" />
  <text x="70" y="50">Reference</text>

  <!-- identity matrix -->
  <filter id="colorMeTheSame">
    <feColorMatrix
      in="SourceGraphic"
      type="matrix"
      values="1 0 0 0 0
              0 1 0 0 0
              0 0 1 0 0
              0 0 0 1 0" />
  </filter>
  <use
    href="#circles"
    transform="translate(0 70)"
    filter="url(#colorMeTheSame)" />
  <text x="70" y="120">Identity matrix</text>

  <!-- Combine RGB into green matrix -->
  <filter id="colorMeGreen">
    <feColorMatrix
      in="SourceGraphic"
      type="matrix"
      values="0 0 0 0 0
              1 1 1 1 0
              0 0 0 0 0
              0 0 0 1 0" />
  </filter>
  <use
    href="#circles"
    transform="translate(0 140)"
    filter="url(#colorMeGreen)" />
  <text x="70" y="190">rgbToGreen</text>

  <!-- saturate -->
  <filter id="colorMeSaturate">
    <feColorMatrix in="SourceGraphic" type="saturate" values="0.2" />
  </filter>
  <use
    href="#circles"
    transform="translate(0 210)"
    filter="url(#colorMeSaturate)" />
  <text x="70" y="260">saturate</text>

  <!-- hueRotate -->
  <filter id="colorMeHueRotate">
    <feColorMatrix in="SourceGraphic" type="hueRotate" values="180" />
  </filter>
  <use
    href="#circles"
    transform="translate(0 280)"
    filter="url(#colorMeHueRotate)" />
  <text x="70" y="330">hueRotate</text>

  <!-- luminanceToAlpha -->
  <filter id="colorMeLTA">
    <feColorMatrix in="SourceGraphic" type="luminanceToAlpha" />
  </filter>
  <use href="#circles" transform="translate(0 350)" filter="url(#colorMeLTA)" />
  <text x="70" y="400">luminanceToAlpha</text>
</svg>
```

### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/feColorMatrix)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/feColorMatrix)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/feColorMatrix)

## See also

- [SVG filter primitive attributes](Web-SVG-Reference-Attribute--f1085f013b.md)
- [filter](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/filter)
- [animate](Web-SVG-Reference-Element-animate--d9c99ed604.md)
- [set](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/set)
- [feBlend](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/feBlend)
- [feComponentTransfer](Web-SVG-Reference-Element-feComponentTransfer--243c1b4185.md)
- [feComposite](Web-SVG-Reference-Element-feComposite--dadac4b47f.md)
- [feConvolveMatrix](Web-SVG-Reference-Element-feConvolveMatrix--d7e3ad2428.md)
- [feDiffuseLighting](Web-SVG-Reference-Element-feDiffuseLighting--4d791ee2b4.md)
- [feDisplacementMap](Web-SVG-Reference-Element-feDisplacementMap--c97c7eee75.md)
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
