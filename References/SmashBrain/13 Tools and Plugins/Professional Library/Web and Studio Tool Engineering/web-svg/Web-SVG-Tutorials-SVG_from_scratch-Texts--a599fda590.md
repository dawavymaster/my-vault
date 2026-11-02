---
title: MDN — Texts
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/SVG/Tutorials/SVG_from_scratch/Texts
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 33679072070fa0c63e4f8873bb78afcfec5ac4ec82129027bf4b84042457affe
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 451
---

# MDN — Texts

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [dominant-baseline](Web-SVG-Reference-Attribute-dominant-baseline--6886518c9c.md) · [font-size](Web-SVG-Reference-Attribute-font-size--cf2d750e94.md) · [font-size-adjust](Web-SVG-Reference-Attribute-font-size-adjust--6e391cb64b.md) · [font-variant](Web-SVG-Reference-Attribute-font-variant--24fa6a9849.md) · [letter-spacing](Web-SVG-Reference-Attribute-letter-spacing--b59cbb277e.md) · [text-anchor](Web-SVG-Reference-Attribute-text-anchor--b4d0699335.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/SVG/Tutorials/SVG_from_scratch/Texts) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/svg/tutorials/svg_from_scratch/texts/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/svg/tutorials/svg_from_scratch/texts/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `tutorial-chapter`

## Reference text

[MDN PreviousNext — Web/SVG/Tutorials/SVG_from_scratch/Patterns](https://developer.mozilla.org/en-US/docs/Web/SVG/Tutorials/SVG_from_scratch/Texts)

When talking about text in SVG, we have to differentiate between two almost completely separate topics. One is the inclusion and display of text in an image, and the other is SVG fonts. The latter is described in a later section of the tutorial, while this page will focus on the first part: bringing text into an SVG image.

## Basics

We have seen in the [introducing example](Web-SVG-Tutorials-SVG_from_scratch-Getting_started--73ccf69a53.md) that the `text` element can be used to put arbitrary text in SVG documents:

```xml
<text x="10" y="10">Hello World!</text>
```

The `x` and `y` attributes determine where in the viewport the text will appear. The attribute [text-anchor](Web-SVG-Reference-Attribute-text-anchor--b4d0699335.md), which can have the values `"start"`, `"middle"`, `"end"` or `"inherit"`, decides in which direction the text flows from this point. The attribute [dominant-baseline](Web-SVG-Reference-Attribute-dominant-baseline--6886518c9c.md) decides the vertical alignment.

Like with the shape elements, text can be colorized with the `fill` attribute and given a stroke with the `stroke` attribute. Both may also refer to gradients or patterns, which makes coloring text in SVG very powerful.

## Setting font properties

An essential part of a text is the font in which it is displayed. SVG offers a set of attributes, many similar to their CSS counterparts, to enable font selection. Each of the following properties can be set as an attribute or via a CSS declaration: [font-family](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/font-family), [font-style](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/font-style), [font-weight](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/font-weight), [font-variant](Web-SVG-Reference-Attribute-font-variant--24fa6a9849.md), [font-stretch](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/font-stretch), [font-size](Web-SVG-Reference-Attribute-font-size--cf2d750e94.md), [font-size-adjust](Web-SVG-Reference-Attribute-font-size-adjust--6e391cb64b.md), [letter-spacing](Web-SVG-Reference-Attribute-letter-spacing--b59cbb277e.md), [word-spacing](Web-SVG-Reference-Attribute-word-spacing--5ead3d49b3.md) and [text-decoration](Web-SVG-Reference-Attribute-text-decoration--280dd7b101.md).

## Other text-related elements

### tspan

This element is used to mark up sub-portions of a larger text. It must be a child of a `text` element or another `tspan` element. A typical use case is to paint one word of a sentence bold red.

```html
<svg width="350" height="60" xmlns="http://www.w3.org/2000/svg">
  <text>
    This is
    <tspan font-weight="bold" fill="red">bold and red</tspan>
  </text>

  <style>
    <![CDATA[
      text {
        dominant-baseline: hanging;
        font: 28px Verdana, Helvetica, Arial, sans-serif;
      }
    ]]>
  </style>
</svg>
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/SVG/Tutorials/SVG_from_scratch/Texts)

The `tspan` element has the following custom attributes:

- `x`
  - : Sets a new absolute `x` coordinate for the containing text. This overwrites the default current text position. The attribute may also contain a list of numbers that are one by one applied to the single characters of the `tspan` element.
- `dx`
  - : Starts drawing the text with a horizontal offset `dx` from the default current position. Here, too, you may provide a list of values that are applied to consecutive characters, hence piling up the offset over time.

    Likewise, there are **`y`** and **`dy`** for vertical displacement.

- `rotate`
  - : Rotates all characters by this degree. A list of numbers makes each character rotate to its respective value, with remaining characters rotating according to the last value.
- `textLength`
  - : Gives the calculated length of the string. This is a more obscure attribute, and it is meant to allow the rendering engine to fine-tune the positions of the glyphs when its own measured text length doesn't meet the one provided here.

### textPath

This element fetches via its `href` attribute an arbitrary path and aligns the characters, which it encircles, along this path:

```html
<svg width="200" height="100" xmlns="http://www.w3.org/2000/svg">
  <path id="my_path" d="M 20,20 C 80,60 100,40 120,20" fill="none" />
  <text>
    <textPath href="#my_path">A curve.</textPath>
  </text>

  <style>
    <![CDATA[
      text {
        dominant-baseline: hanging;
        font: 28px Verdana, Helvetica, Arial, sans-serif;
      }
    ]]>
  </style>
</svg>
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/SVG/Tutorials/SVG_from_scratch/Texts)

[MDN PreviousNext — Web/SVG/Tutorials/SVG_from_scratch/Patterns](https://developer.mozilla.org/en-US/docs/Web/SVG/Tutorials/SVG_from_scratch/Texts)
