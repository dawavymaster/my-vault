---
title: MDN — CSS masking
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Masking
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: ed8063b59a710bb02e8de9407d79e1955fede834904032671e015992adceddf9
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 471
---

# MDN — CSS masking

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CanvasRenderingContext2D: clip() method](../web-api/Web-API-CanvasRenderingContext2D-clip--6f7c35a696.md) · [SVGMaskElement: maskContentUnits property](../web-api/Web-API-SVGMaskElement-maskContentUnits--fa45637425.md) · [CSS backgrounds and borders](Web-CSS-Guides-Backgrounds_and_borders--4e4f6dd022.md) · [CSS filter effects](Web-CSS-Guides-Filter_effects--8f67c27474.md) · [Introduction to CSS clipping](Web-CSS-Guides-Masking-Clipping--121feb673d.md) · [Introduction to CSS masking](Web-CSS-Guides-Masking-Introduction--96d8c23d7a.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Masking) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/guides/masking/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/guides/masking/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-module`
- spec-urls: `https://drafts.csswg.org/css-masking-1/`

## Reference text

The **CSS masking** module defines masking and clipping, two different graphical operations that are used to partially or fully hide portions of visual elements.

**Clipping** involves defining a closed vector path, shape, or polygon as a **clipping path**. Everything inside the clipping path region remains visible while everything outside is hidden, or "clipped out". The [clip-path](Web-CSS-Reference-Properties-clip-path--9a10446fa0.md) property specifies a [basic-shape](Web-CSS-Reference-Values-basic-shape--66ab761de4.md) or references an SVG [clipPath](../web-svg/Web-SVG-Reference-Element-clipPath--cae613e8c3.md) element to be used as a clipping path.

CSS **masking** properties are used to apply a mask to an element or its border. A graphical object is then painted onto the background or border, completely or partially masking out parts of the element or its border, depending on the opacity or luminance of the mask.

The image used as the mask is specified by the [mask-image](Web-CSS-Reference-Properties-mask-image--54a17646ca.md) or [mask-border-source](Web-CSS-Reference-Properties-mask-border-source--dc3f36ee21.md) properties. The specified mask can be an [image](https://developer.mozilla.org/en-US/docs/Web/CSS/image), a [gradient](Web-CSS-Reference-Values-gradient--e8134947df.md), or an SVG [mask](../web-svg/Web-SVG-Reference-Element-mask--c937f72503.md) element. The mask can be sized and positioned similarly to [background and border images](Web-CSS-Guides-Backgrounds_and_borders--4e4f6dd022.md).

Clipping and masking in CSS behaves the same way as it does with SVG: First, the element is styled without filter effects, masking, clipping, and opacity. Then, any effects are applied to the element in the following order: [filter effects](Web-CSS-Guides-Filter_effects--8f67c27474.md), clipping, masking, and opacity.

While masking provides more control and options, clipping can perform better if a basic shape is all that's required — they are easier to interpolate.

## Reference

### Properties

- [clip](https://developer.mozilla.org/en-US/docs/Web/CSS/clip) *[deprecated]*
- [clip-path](Web-CSS-Reference-Properties-clip-path--9a10446fa0.md)
- [clip-rule](Web-CSS-Reference-Properties-clip-rule--608734456b.md)
- [mask](Web-CSS-Reference-Properties-mask--77707bece2.md) shorthand
- [mask-clip](Web-CSS-Reference-Properties-mask-clip--be4dd00897.md)
- [mask-composite](Web-CSS-Reference-Properties-mask-composite--040565f2fa.md)
- [mask-image](Web-CSS-Reference-Properties-mask-image--54a17646ca.md)
- [mask-mode](Web-CSS-Reference-Properties-mask-mode--ff5fb97ab3.md)
- [mask-origin](Web-CSS-Reference-Properties-mask-origin--590c140d46.md)
- [mask-position](Web-CSS-Reference-Properties-mask-position--95ae8a9aee.md)
- [mask-repeat](Web-CSS-Reference-Properties-mask-repeat--9e8fb47f1f.md)
- [mask-size](Web-CSS-Reference-Properties-mask-size--2dd52d52ed.md)
- [mask-type](Web-CSS-Reference-Properties-mask-type--4e6627b665.md)
- [mask-border](Web-CSS-Reference-Properties-mask-border--db2ced127e.md) shorthand
- [mask-border-outset](Web-CSS-Reference-Properties-mask-border-outset--a6782b85ad.md)
- [mask-border-repeat](Web-CSS-Reference-Properties-mask-border-repeat--112d80fc8a.md)
- [mask-border-slice](Web-CSS-Reference-Properties-mask-border-slice--99381515ce.md)
- [mask-border-source](Web-CSS-Reference-Properties-mask-border-source--dc3f36ee21.md)
- [mask-border-width](Web-CSS-Reference-Properties-mask-border-width--6ab431c921.md)
- [mask-border-mode](https://developer.mozilla.org/en-US/docs/Web/CSS/mask-border-mode)

### Data types

- [`<geometry-box>`](Web-CSS-Reference-Properties-clip-path--9a10446fa0.md)

### Functions

- [rect()](Web-CSS-Reference-Values-basic-shape-rect--bc5fefa9fe.md) function

### Interfaces

- [SVGClipPathElement](https://developer.mozilla.org/en-US/docs/Web/API/SVGClipPathElement)
- [SVGMaskElement](https://developer.mozilla.org/en-US/docs/Web/API/SVGMaskElement)
  - [SVGMaskElement.maskContentUnits](../web-api/Web-API-SVGMaskElement-maskContentUnits--fa45637425.md)

## Guides

- [Introduction to CSS clipping](Web-CSS-Guides-Masking-Clipping--121feb673d.md)
  - : Introduction to clipping in CSS, including the `clip-path` property with examples.

- [Introduction to CSS masking](Web-CSS-Guides-Masking-Introduction--96d8c23d7a.md)
  - : Introduction to masking in CSS, the various mask image types, and the effects of luminance and alpha-transparency in masking.

- [Declaring multiple masks](Web-CSS-Guides-Masking-Multiple_masks--d3ff8b80ea.md)
  - : Introduction to mask layers and how to declare multiple mask images.

- [CSS mask properties](Web-CSS-Guides-Masking-Mask_properties--979795049f.md)
  - : An exploration of CSS masking and the `mask` shorthand component properties, with explanations and examples.

## Related concepts

- [`<coord-box>`](Web-CSS-Reference-Values-box-edge--682fba4562.md)
- [image](https://developer.mozilla.org/en-US/docs/Web/CSS/image)
- [&lt;position&gt;](Web-CSS-Reference-Properties-position--eb23718820.md)
- [&lt;url&gt;](Web-CSS-Reference-Values-url_value--400b4d5840.md)

- [CSS backgrounds and borders](Web-CSS-Guides-Backgrounds_and_borders--4e4f6dd022.md) module
  - [background](Web-CSS-Reference-Properties-background--4ffa7cb394.md) shorthand
  - [background-origin](https://developer.mozilla.org/en-US/docs/Web/CSS/background-origin)
  - [background-position](Web-CSS-Reference-Properties-background-position--996f99cb33.md)
  - [background-repeat](Web-CSS-Reference-Properties-background-repeat--fe9c35b2d1.md)
  - [background-size](Web-CSS-Reference-Properties-background-size--f011659a8f.md)
  - [border-image](Web-CSS-Reference-Properties-border-image--3ca1c6146d.md) shorthand
  - [border-image-repeat](Web-CSS-Reference-Properties-border-image-repeat--477e488f17.md)
  - [border-image-slice](Web-CSS-Reference-Properties-border-image-slice--81ab40657b.md)
  - [border-image-source](https://developer.mozilla.org/en-US/docs/Web/CSS/border-image-source)
  - [border-image-width](Web-CSS-Reference-Properties-border-image-width--53b9629073.md)
  - [`<repeat-style>`](Web-CSS-Reference-Properties-background-repeat--fe9c35b2d1.md) data type

- [CSS shapes](Web-CSS-Guides-Shapes--b96986f24d.md) module
  - [basic-shape](Web-CSS-Reference-Values-basic-shape--66ab761de4.md) data type
  - [polygon()](Web-CSS-Reference-Values-basic-shape-polygon--fab363ef36.md) function
  - [`<shape-box>`](Web-CSS-Reference-Properties-shape-outside--261add7bfb.md) data type

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Masking)

## See also

- [background-clip](Web-CSS-Reference-Properties-background-clip--aebda4e9b7.md)
- [CSS filter effects](Web-CSS-Guides-Filter_effects--8f67c27474.md) module
- [SVG tutorial: clipping and masking](../web-svg/Web-SVG-Tutorials-SVG_from_scratch-Clipping_and_masking--67e739d3e0.md)
- [CanvasRenderingContext2D.clip()](../web-api/Web-API-CanvasRenderingContext2D-clip--6f7c35a696.md)
- [WebGLRenderingContext.colorMask()](https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/colorMask)
- [PWA icon masking](../web-progressive_web_apps/Web-Progressive_web_apps-How_to-Define_app_icons--575e88eca7.md)
