---
title: MDN — gradientUnits
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/gradientUnits
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 58d7a09dea917a86cdca91b5fa12618b37f786ad74392d4478bdbad04b52e85d
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 577
---

# MDN — gradientUnits

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [cx](Web-SVG-Reference-Attribute-cx--4a27869856.md) · [cy](Web-SVG-Reference-Attribute-cy--3c46bd0b95.md) · [fill](Web-SVG-Reference-Attribute-fill--913823b09f.md) · [fr](Web-SVG-Reference-Attribute-fr--8c159858d4.md) · [gradientTransform](Web-SVG-Reference-Attribute-gradientTransform--bc96e43137.md) · [r](Web-SVG-Reference-Attribute-r--f81fe80790.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/gradientUnits) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/svg/reference/attribute/gradientunits/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/svg/reference/attribute/gradientunits/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `svg-attribute`
- browser-compat: `['svg.elements.linearGradient.gradientUnits', 'svg.elements.radialGradient.gradientUnits']`

## Reference text

The **`gradientUnits`** attribute defines the coordinate system used for attributes specified on the gradient elements.

You can use this attribute with the following SVG elements:

- [linearGradient](Web-SVG-Reference-Element-linearGradient--b644dd0828.md)
- [radialGradient](Web-SVG-Reference-Element-radialGradient--e446ede516.md)

## linearGradient

For [linearGradient](Web-SVG-Reference-Element-linearGradient--b644dd0828.md), `gradientUnits` defines the coordinate system used for the attributes [x1](Web-SVG-Reference-Attribute-x1--018cc78b07.md), [y1](Web-SVG-Reference-Attribute-y1--c395a14be1.md), [x2](Web-SVG-Reference-Attribute-x2--76475efd83.md), and [y2](Web-SVG-Reference-Attribute-y2--80e9e933c4.md).

<table class="properties">
  <tbody>
    <tr>
      <th scope="row">Value</th>
      <td><code>userSpaceOnUse</code> | <code>objectBoundingBox</code></td>
    </tr>
    <tr>
      <th scope="row">Default value</th>
      <td><code>objectBoundingBox</code></td>
    </tr>
    <tr>
      <th scope="row">Animatable</th>
      <td>Yes</td>
    </tr>
  </tbody>
</table>

- `userSpaceOnUse`
  - : This value indicates that the attributes represent values in the coordinate system that results from taking the current user coordinate system in place at the time when the gradient element is referenced (i.e., the user coordinate system for the element referencing the gradient element via a [fill](Web-SVG-Reference-Attribute-fill--913823b09f.md) or [stroke](Web-SVG-Reference-Attribute-stroke--ddfb30d3e1.md) property) and then applying the transform specified by attribute [gradientTransform](Web-SVG-Reference-Attribute-gradientTransform--bc96e43137.md).
    Percentages represent values relative to the current SVG viewport.
- `objectBoundingBox`
  - : This value indicates that the user coordinate system for the attributes is established using the bounding box of the element to which the gradient is applied and then applying the transform specified by attribute `gradientTransform`.

    Percentages represent values relative to the bounding box for the object.

    With this value and `gradientTransform` being the identity matrix, the normal of the linear gradient is perpendicular to the gradient vector in object bounding box space (i.e., the abstract coordinate system where (0,0) is at the top/left of the object bounding box and (1,1) is at the bottom/right of the object bounding box). When the object's bounding box is not square, the gradient normal which is initially perpendicular to the gradient vector within object bounding box space may render non-perpendicular relative to the gradient vector in user space. If the gradient vector is parallel to one of the axes of the bounding box, the gradient normal will remain perpendicular. This transformation is due to application of the non-uniform scaling transformation from bounding box space to user space.

## radialGradient

For [radialGradient](Web-SVG-Reference-Element-radialGradient--e446ede516.md), `gradientUnits` defines the coordinate system used for the attributes [cx](Web-SVG-Reference-Attribute-cx--4a27869856.md), [cy](Web-SVG-Reference-Attribute-cy--3c46bd0b95.md), [r](Web-SVG-Reference-Attribute-r--f81fe80790.md), [fx](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/fx), [fy](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/fy), and [fr](Web-SVG-Reference-Attribute-fr--8c159858d4.md).

<table class="properties">
  <tbody>
    <tr>
      <th scope="row">Value</th>
      <td><code>userSpaceOnUse</code> | <code>objectBoundingBox</code></td>
    </tr>
    <tr>
      <th scope="row">Default value</th>
      <td><code>objectBoundingBox</code></td>
    </tr>
    <tr>
      <th scope="row">Animatable</th>
      <td>Yes</td>
    </tr>
  </tbody>
</table>

- `userSpaceOnUse`
  - : [cx](Web-SVG-Reference-Attribute-cx--4a27869856.md), [cy](Web-SVG-Reference-Attribute-cy--3c46bd0b95.md), [r](Web-SVG-Reference-Attribute-r--f81fe80790.md), [fx](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/fx), [fy](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/fy), and [fr](Web-SVG-Reference-Attribute-fr--8c159858d4.md) represent values in the coordinate system that results from taking the current user coordinate system in place at the time when the gradient element is referenced (i.e., the user coordinate system for the element referencing the gradient element via a [fill](Web-SVG-Reference-Attribute-fill--913823b09f.md) or [stroke](Web-SVG-Reference-Attribute-stroke--ddfb30d3e1.md) property) and then applying the transform specified by attribute [gradientTransform](Web-SVG-Reference-Attribute-gradientTransform--bc96e43137.md).
- `objectBoundingBox`
  - : for [radialGradient](Web-SVG-Reference-Element-radialGradient--e446ede516.md): the user coordinate system for attributes [cx](Web-SVG-Reference-Attribute-cx--4a27869856.md), [cy](Web-SVG-Reference-Attribute-cy--3c46bd0b95.md), [r](Web-SVG-Reference-Attribute-r--f81fe80790.md), [fx](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/fx), [fy](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/fy), and [fr](Web-SVG-Reference-Attribute-fr--8c159858d4.md) is established using the bounding box of the element to which the gradient is applied (see Object bounding box units) and then applying the transform specified by attribute `gradientTransform`.
    With this value and `gradientTransform` being the identity matrix, the rings of the radial gradient are circular with respect to the object bounding box space (i.e., the abstract coordinate system where (0,0) is at the top/left of the object bounding box and (1,1) is at the bottom/right of the object bounding box). When the object's bounding box is not square, the rings that are conceptually circular within object bounding box space will render as elliptical due to application of the non-uniform scaling transformation from bounding box space to user space.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/gradientUnits)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/gradientUnits)
