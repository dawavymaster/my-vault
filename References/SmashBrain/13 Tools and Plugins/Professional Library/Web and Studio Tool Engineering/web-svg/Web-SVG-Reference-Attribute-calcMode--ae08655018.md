---
title: MDN — calcMode
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/calcMode
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 6f70b2057cbff8960b69f8d585141986e9707d192c6c9728c9bbbefba9c95b14
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 253
---

# MDN — calcMode

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Interpolation](../glossary/Glossary-Interpolation--ea50b2bff0.md) · [SVG animation with SMIL](Web-SVG-Guides-SVG_animation_with_SMIL--5d93b3b8ff.md) · [keySplines](Web-SVG-Reference-Attribute-keySplines--93fdafaf87.md) · [keyTimes](Web-SVG-Reference-Attribute-keyTimes--979f579b16.md) · [values](Web-SVG-Reference-Attribute-values--1e05383ab9.md) · [<animate>](Web-SVG-Reference-Element-animate--d9c99ed604.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/calcMode) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/svg/reference/attribute/calcmode/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/svg/reference/attribute/calcmode/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `svg-attribute`
- spec-urls: `https://svgwg.org/specs/animations/#CalcModeAttribute`

## Reference text

The **`calcMode`** attribute specifies the [interpolation](../glossary/Glossary-Interpolation--ea50b2bff0.md) mode for the animation.

The default mode is `linear`, however if the attribute does not support linear interpolation (e.g., for strings), the `calcMode` attribute is ignored and discrete interpolation is used.

You can use this attribute with the following SVG elements:

- [animate](Web-SVG-Reference-Element-animate--d9c99ed604.md)
- [animateMotion](Web-SVG-Reference-Element-animateMotion--fffb96c4c9.md)
- [animateTransform](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/animateTransform)

## Usage notes

<table class="properties">
  <tbody>
    <tr>
      <th scope="row">Value</th>
      <td>
        <code>discrete</code> | <code>linear</code> | <code>paced</code> |
        <code>spline</code>
      </td>
    </tr>
    <tr>
      <th scope="row">Default value</th>
      <td><code>linear</code></td>
    </tr>
    <tr>
      <th scope="row">Animatable</th>
      <td>No</td>
    </tr>
  </tbody>
</table>

- `discrete`
  - : This specifies that the animation function will jump from one value to the next without any interpolation.
- `linear`
  - : Simple linear interpolation between values is used to calculate the animation function. Except for [animateMotion](Web-SVG-Reference-Element-animateMotion--fffb96c4c9.md), this is the default value.
- `paced`
  - : Defines interpolation to produce an even pace of change across the animation. This is only supported for values that define a linear numeric range, and for which some notion of "distance" between points can be calculated (e.g., position, width, height, etc.). If paced is specified, any [keyTimes](Web-SVG-Reference-Attribute-keyTimes--979f579b16.md) or [keySplines](Web-SVG-Reference-Attribute-keySplines--93fdafaf87.md) will be ignored. For [animateMotion](Web-SVG-Reference-Element-animateMotion--fffb96c4c9.md), this is the default value.
- `spline`
  - : Interpolates from one value in the [values](Web-SVG-Reference-Attribute-values--1e05383ab9.md) list to the next according to a time function defined by a cubic Bézier spline. The points of the spline are defined in the [keyTimes](Web-SVG-Reference-Attribute-keyTimes--979f579b16.md) attribute, and the control points for each interval are defined in the [keySplines](Web-SVG-Reference-Attribute-keySplines--93fdafaf87.md) attribute.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/calcMode)

## See also

- [SVG animation with SMIL](Web-SVG-Guides-SVG_animation_with_SMIL--5d93b3b8ff.md)
