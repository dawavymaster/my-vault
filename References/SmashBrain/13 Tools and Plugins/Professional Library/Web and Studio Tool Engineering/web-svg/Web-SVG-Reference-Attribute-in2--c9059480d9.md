---
title: MDN — in2
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/in2
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 4bf33d5641bce6f6b7046523e996617ab08796f006f6e1d6c1183ae2b2c65a51
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 291
---

# MDN — in2

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [in](Web-SVG-Reference-Attribute-in--ab60e032e2.md) · [<feComposite>](Web-SVG-Reference-Element-feComposite--dadac4b47f.md) · [<feDisplacementMap>](Web-SVG-Reference-Element-feDisplacementMap--c97c7eee75.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/in2) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/svg/reference/attribute/in2/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/svg/reference/attribute/in2/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `svg-attribute`
- spec-urls: `['https://drafts.csswg.org/filter-effects-1/#element-attrdef-fedisplacementmap-in2', 'https://drafts.csswg.org/filter-effects-1/#element-attrdef-fecomposite-in2', 'https://drafts.csswg.org/filter-effects-1/#element-attrdef-feblend-in2']`

## Reference text

The **`in2`** attribute identifies the second input for the given filter primitive. It works exactly like the [in](Web-SVG-Reference-Attribute-in--ab60e032e2.md) attribute.

You can use this attribute with the following SVG elements:

- [feBlend](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/feBlend)
- [feComposite](Web-SVG-Reference-Element-feComposite--dadac4b47f.md)
- [feDisplacementMap](Web-SVG-Reference-Element-feDisplacementMap--c97c7eee75.md)

## feBlend

For [feBlend](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/feBlend), `in2` defines the second input image to the blending operation.

<table class="properties">
  <tbody>
    <tr>
      <th scope="row">Value</th>
      <td>
        <code>SourceGraphic</code> | <code>SourceAlpha</code> |
        <code>BackgroundImage</code> | <code>BackgroundAlpha</code> |
        <code>FillPaint</code> | <code>StrokePaint</code> |
        <code>&#x3C;filter-primitive-reference></code>
      </td>
    </tr>
    <tr>
      <th scope="row">Default value</th>
      <td>
        <code>SourceGraphic</code> for first filter primitive, otherwise result
        of previous filter primitive
      </td>
    </tr>
    <tr>
      <th scope="row">Animatable</th>
      <td>Yes</td>
    </tr>
  </tbody>
</table>

## feComposite

For [feComposite](Web-SVG-Reference-Element-feComposite--dadac4b47f.md), `in2` defines the second input image to the compositing operation.

<table class="properties">
  <tbody>
    <tr>
      <th scope="row">Value</th>
      <td>
        <code>SourceGraphic</code> | <code>SourceAlpha</code> |
        <code>BackgroundImage</code> | <code>BackgroundAlpha</code> |
        <code>FillPaint</code> | <code>StrokePaint</code> |
        <code>&#x3C;filter-primitive-reference></code>
      </td>
    </tr>
    <tr>
      <th scope="row">Default value</th>
      <td>
        <code>SourceGraphic</code> for first filter primitive, otherwise result
        of previous filter primitive
      </td>
    </tr>
    <tr>
      <th scope="row">Animatable</th>
      <td>Yes</td>
    </tr>
  </tbody>
</table>

## feDisplacementMap

For [feDisplacementMap](Web-SVG-Reference-Element-feDisplacementMap--c97c7eee75.md), `in2` defines the second input image, which is used to displace the pixels in the image defined in the [in](Web-SVG-Reference-Attribute-in--ab60e032e2.md) attribute.

<table class="properties">
  <tbody>
    <tr>
      <th scope="row">Value</th>
      <td>
        <code>SourceGraphic</code> | <code>SourceAlpha</code> |
        <code>BackgroundImage</code> | <code>BackgroundAlpha</code> |
        <code>FillPaint</code> | <code>StrokePaint</code> |
        <code>&#x3C;filter-primitive-reference></code>
      </td>
    </tr>
    <tr>
      <th scope="row">Default value</th>
      <td>
        <code>SourceGraphic</code> for first filter primitive, otherwise result
        of previous filter primitive
      </td>
    </tr>
    <tr>
      <th scope="row">Animatable</th>
      <td>Yes</td>
    </tr>
  </tbody>
</table>

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/in2)
