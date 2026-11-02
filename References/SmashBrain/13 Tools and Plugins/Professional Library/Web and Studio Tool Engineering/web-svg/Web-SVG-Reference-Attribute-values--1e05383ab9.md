---
title: MDN — values
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/values
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 5acd066a61ba2040d5635d09c6bfb137b046b9ac45edd53928fd845e77b5a34c
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 372
---

# MDN — values

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Content type](Web-SVG-Guides-Content_type--09af16a30a.md) · [from](Web-SVG-Reference-Attribute-from--645ad01534.md) · [href](Web-SVG-Reference-Attribute-href--2c62bf6c53.md) · [to](Web-SVG-Reference-Attribute-to--32e0565c87.md) · [type](Web-SVG-Reference-Attribute-type--363e247f95.md) · [<animate>](Web-SVG-Reference-Element-animate--d9c99ed604.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/values) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/svg/reference/attribute/values/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/svg/reference/attribute/values/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `svg-attribute`
- spec-urls: `['https://drafts.csswg.org/filter-effects-1/#element-attrdef-fecolormatrix-values', 'https://svgwg.org/specs/animations/#ValuesAttribute']`

## Reference text

The `values` attribute has different meanings, depending upon the context where it's used, either it defines a sequence of values used over the course of an animation, or it's a list of numbers for a color matrix, which is interpreted differently depending on the type of color change to be performed.

You can use this attribute with the following SVG elements:

- [animate](Web-SVG-Reference-Element-animate--d9c99ed604.md)
- [animateMotion](Web-SVG-Reference-Element-animateMotion--fffb96c4c9.md)
- [animateTransform](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/animateTransform)
- [feColorMatrix](Web-SVG-Reference-Element-feColorMatrix--390ec51ce1.md)

## animate, animateMotion, animateTransform

For [animate](Web-SVG-Reference-Element-animate--d9c99ed604.md), [animateMotion](Web-SVG-Reference-Element-animateMotion--fffb96c4c9.md), and [animateTransform](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/animateTransform), `values` is a list of values defining the sequence of values over the course of the animation. If this attribute is specified, any [from](Web-SVG-Reference-Attribute-from--645ad01534.md), [to](Web-SVG-Reference-Attribute-to--32e0565c87.md), and [by](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/by) attribute values set on the element are ignored.

<table class="properties">
  <tbody>
    <tr>
      <th scope="row">Value</th>
      <td>
        <code
          ><a href="Web-SVG-Guides-Content_type--09af16a30a.md"
            >&#x3C;list-of-values></a
          ></code
        >
      </td>
    </tr>
    <tr>
      <th scope="row">Default value</th>
      <td><em>None</em></td>
    </tr>
    <tr>
      <th scope="row">Animatable</th>
      <td>No</td>
    </tr>
  </tbody>
</table>

- `<list-of-values>`
  - : The value holds a semicolon-separated list of one or more values. The type of the values is defined by the [href](Web-SVG-Reference-Attribute-href--2c62bf6c53.md) and [attributeName](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/attributeName) attributes.

## feColorMatrix

For the [feColorMatrix](Web-SVG-Reference-Element-feColorMatrix--390ec51ce1.md) element, `values` is a list of numbers interpreted differently depending on the value of the [type](Web-SVG-Reference-Attribute-type--363e247f95.md) attribute.

<table class="properties">
  <tbody>
    <tr>
      <th scope="row">Value</th>
      <td>
        <code
          ><a href="Web-SVG-Guides-Content_type--09af16a30a.md"
            >&#x3C;list-of-numbers></a
          ></code
        >
      </td>
    </tr>
    <tr>
      <th scope="row">Default value</th>
      <td>
        <em
          >If <code>type="matrix"</code>, identity matrix,<br />if
          <code>type="saturate"</code>, <code>1</code>, resulting in identity
          matrix,<br />if <code>type="hueRotate"</code>, <code>0</code>,
          resulting in identity matrix</em
        >
      </td>
    </tr>
    <tr>
      <th scope="row">Animatable</th>
      <td>Yes</td>
    </tr>
  </tbody>
</table>

- `<list-of-numbers>`
  - : The value is a list of numbers, which is interpreted differently depending on the value of the `type` attribute:
    - For `type="matrix"`, `values` is a list of 20 matrix values (a00 a01 a02 a03 a04 a10 a11 … a34), separated by whitespace and/or a comma.
    - For `type="saturate"`, `values` is a single real number value (0 to 1).
    - For `type="hueRotate"`, `values` is a single one real number value (degrees).
    - For `type="luminanceToAlpha"`, `values` is not applicable.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/values)
