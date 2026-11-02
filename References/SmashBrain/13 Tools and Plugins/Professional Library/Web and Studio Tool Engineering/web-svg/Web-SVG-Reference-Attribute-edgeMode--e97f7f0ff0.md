---
title: MDN — edgeMode
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/edgeMode
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 2fa55c6c9f8cf8a69195ba933eb30aa63ce4bb39cee40cfe6b3aa2782ca9f9d1
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 362
---

# MDN — edgeMode

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [<feConvolveMatrix>](Web-SVG-Reference-Element-feConvolveMatrix--d7e3ad2428.md) · [<feGaussianBlur>](Web-SVG-Reference-Element-feGaussianBlur--6b45b2b23b.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/edgeMode) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/svg/reference/attribute/edgemode/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/svg/reference/attribute/edgemode/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `svg-attribute`
- spec-urls: `https://drafts.csswg.org/filter-effects-1/#element-attrdef-feconvolvematrix-edgemode`

## Reference text

The **`edgeMode`** attribute determines how to extend the input image as necessary with color values so that the matrix operations can be applied when the kernel is positioned at or near the edge of the input image.

You can use this attribute with the following SVG elements:

- [feConvolveMatrix](Web-SVG-Reference-Element-feConvolveMatrix--d7e3ad2428.md)
- [feGaussianBlur](Web-SVG-Reference-Element-feGaussianBlur--6b45b2b23b.md)

## feConvolveMatrix

For [feConvolveMatrix](Web-SVG-Reference-Element-feConvolveMatrix--d7e3ad2428.md), `edgeMode` determines how to extend the input image as necessary with color values so that the matrix operations can be applied when the kernel is positioned at or near the edge of the input image.

<table class="properties">
  <tbody>
    <tr>
      <th scope="row">Value</th>
      <td><code>duplicate</code> | <code>wrap</code> | <code>none</code></td>
    </tr>
    <tr>
      <th scope="row">Default value</th>
      <td><code>duplicate</code></td>
    </tr>
    <tr>
      <th scope="row">Animatable</th>
      <td>Yes</td>
    </tr>
  </tbody>
</table>

- `duplicate`
  - : This value indicates that the input image is extended along each of its borders as necessary by duplicating the color values at the given edge of the input image.
- `wrap`
  - : This value indicates that the input image is extended by taking the color values from the opposite edge of the image.
- `none`
  - : This value indicates that the input image is extended with pixel values of zero for R, G, B and A.

## feGaussianBlur

For [feGaussianBlur](Web-SVG-Reference-Element-feGaussianBlur--6b45b2b23b.md), `edgeMode` determines how to extend the input image as necessary with color values so that the matrix operations can be applied when the kernel is positioned at or near the edge of the input image.

<table class="properties">
  <tbody>
    <tr>
      <th scope="row">Value</th>
      <td><code>duplicate</code> | <code>wrap</code> | <code>none</code></td>
    </tr>
    <tr>
      <th scope="row">Default value</th>
      <td><code>none</code></td>
    </tr>
    <tr>
      <th scope="row">Animatable</th>
      <td>Yes</td>
    </tr>
  </tbody>
</table>

- `duplicate`
  - : This value indicates that the input image is extended along each of its borders as necessary by duplicating the color values at the given edge of the input image.
- `wrap`
  - : This value indicates that the input image is extended by taking the color values from the opposite edge of the image.
- `none`
  - : This value indicates that the input image is extended with pixel values of zero for R, G, B and A.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/edgeMode)
