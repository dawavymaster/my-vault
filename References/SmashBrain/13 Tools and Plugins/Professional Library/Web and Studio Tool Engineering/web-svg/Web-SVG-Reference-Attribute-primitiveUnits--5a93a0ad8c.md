---
title: MDN — primitiveUnits
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/primitiveUnits
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 2b8e66efa5338215cc467bdae830ab75317c765115e43f883785013b7df2503e
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 154
---

# MDN — primitiveUnits

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [filter](Web-SVG-Reference-Attribute-filter--60f9c522d5.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/primitiveUnits) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/svg/reference/attribute/primitiveunits/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/svg/reference/attribute/primitiveunits/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `svg-attribute`
- browser-compat: `svg.elements.filter.primitiveUnits`

## Reference text

The **`primitiveUnits`** attribute specifies the coordinate system for the various length values within the filter primitives and for the attributes that define the filter primitive subregion.

You can use this attribute with the following SVG elements:

- [filter](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/filter)

## Usage notes

<table class="properties">
  <tbody>
    <tr>
      <th scope="row">Value</th>
      <td><code>userSpaceOnUse</code> | <code>objectBoundingBox</code></td>
    </tr>
    <tr>
      <th scope="row">Default value</th>
      <td><code>userSpaceOnUse</code></td>
    </tr>
    <tr>
      <th scope="row">Animatable</th>
      <td>Yes</td>
    </tr>
  </tbody>
</table>

- userSpaceOnUse
  - : This value indicates that any length values within the filter definitions represent values in the current user coordinate system in place at the time when the [filter](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/filter) element is referenced (i.e., the user coordinate system for the element referencing the [filter](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/filter) element via a [filter](Web-SVG-Reference-Attribute-filter--60f9c522d5.md) attribute).
- objectBoundingBox
  - : This value indicates that any length values within the filter definitions represent fractions or percentages of the bounding box on the referencing element.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/primitiveUnits)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/primitiveUnits)
