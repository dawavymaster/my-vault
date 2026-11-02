---
title: MDN — kernelUnitLength
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/kernelUnitLength
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 1521753c074ec239bc058cbc21bd64002bab207786ecca188af3d4e34f2b1587
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 642
---

# MDN — kernelUnitLength

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Content type](Web-SVG-Guides-Content_type--09af16a30a.md) · [kernelMatrix](Web-SVG-Reference-Attribute-kernelMatrix--0cca34decf.md) · [primitiveUnits](Web-SVG-Reference-Attribute-primitiveUnits--5a93a0ad8c.md) · [<feConvolveMatrix>](Web-SVG-Reference-Element-feConvolveMatrix--d7e3ad2428.md) · [<feDiffuseLighting>](Web-SVG-Reference-Element-feDiffuseLighting--4d791ee2b4.md) · [<feSpecularLighting>](Web-SVG-Reference-Element-feSpecularLighting--02b7e511c9.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/kernelUnitLength) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/svg/reference/attribute/kernelunitlength/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/svg/reference/attribute/kernelunitlength/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `svg-attribute`
- spec-urls: `['https://drafts.csswg.org/filter-effects-1/#element-attrdef-fespecularlighting-kernelunitlength', 'https://drafts.csswg.org/filter-effects-1/#element-attrdef-fediffuselighting-kernelunitlength', 'https://drafts.csswg.org/filter-effects-1/#element-attrdef-feconvolvematrix-kernelunitlength']`

## Reference text

The **`kernelUnitLength`** attribute has two meanings based on the context it's used in. For lighting filter primitives, it indicates the intended distance for the x and y coordinates, for [feConvolveMatrix](Web-SVG-Reference-Element-feConvolveMatrix--d7e3ad2428.md), it indicates the intended distance between successive columns and rows in the kernel matrix.

You can use this attribute with the following SVG elements:

- [feConvolveMatrix](Web-SVG-Reference-Element-feConvolveMatrix--d7e3ad2428.md)
- [feDiffuseLighting](Web-SVG-Reference-Element-feDiffuseLighting--4d791ee2b4.md)
- [feSpecularLighting](Web-SVG-Reference-Element-feSpecularLighting--02b7e511c9.md)

## feConvolveMatrix

For the [feConvolveMatrix](Web-SVG-Reference-Element-feConvolveMatrix--d7e3ad2428.md), `kernelUnitLength` indicates the intended distance in current filter units (i.e., units as determined by the value of [primitiveUnits](Web-SVG-Reference-Attribute-primitiveUnits--5a93a0ad8c.md) attribute) between successive columns and rows, respectively, in the [kernelMatrix](Web-SVG-Reference-Attribute-kernelMatrix--0cca34decf.md). By specifying value(s) for `kernelUnitLength`, the kernel becomes defined in a scalable, abstract coordinate system. If the attribute is not specified, the default value is one pixel in the offscreen bitmap, which is a pixel-based coordinate system, and thus potentially not scalable.

If a negative or zero value is specified the default value will be used instead.

<table class="properties">
  <tbody>
    <tr>
      <th scope="row">Value</th>
      <td>
        <code
          ><a href="Web-SVG-Guides-Content_type--09af16a30a.md"
            >&#x3C;number-optional-number></a
          ></code
        >
      </td>
    </tr>
    <tr>
      <th scope="row">Default value</th>
      <td><em>Pixel in offscreen bitmap</em></td>
    </tr>
    <tr>
      <th scope="row">Animatable</th>
      <td>Yes</td>
    </tr>
  </tbody>
</table>

- `<number-optional-number>`
  - : The first number is the x value. The second number is the y value. If the x value is not specified, it defaults to the same value as x.

## feDiffuseLighting

For the [feDiffuseLighting](Web-SVG-Reference-Element-feDiffuseLighting--4d791ee2b4.md), `kernelUnitLength` indicates the intended distance in current filter units (i.e., units as determined by the value of attribute [primitiveUnits](Web-SVG-Reference-Attribute-primitiveUnits--5a93a0ad8c.md)) for the x and y coordinate, respectively, in the surface normal calculation formulas.

The first number is the x value. The second number is the y value. If the y value is not specified, it defaults to the same value as x. By specifying value(s) for `kernelUnitLength`, the kernel becomes defined in a scalable, abstract coordinate system. If the attribute is not specified, the x and y values represent very small deltas relative to a given position, which might be implemented in some cases as one pixel in the intermediate image offscreen bitmap, which is a pixel-based coordinate system, and thus potentially not scalable.

If a negative or zero value is specified the default value will be used instead.

<table class="properties">
  <tbody>
    <tr>
      <th scope="row">Value</th>
      <td>
        <code
          ><a href="Web-SVG-Guides-Content_type--09af16a30a.md"
            >&#x3C;number-optional-number></a
          ></code
        >
      </td>
    </tr>
    <tr>
      <th scope="row">Default value</th>
      <td><em>Pixel in offscreen bitmap</em></td>
    </tr>
    <tr>
      <th scope="row">Animatable</th>
      <td>Yes</td>
    </tr>
  </tbody>
</table>

## feSpecularLighting

For the [feSpecularLighting](Web-SVG-Reference-Element-feSpecularLighting--02b7e511c9.md), `kernelUnitLength` indicates the intended distance in current filter units (i.e., units as determined by the value of attribute [primitiveUnits](Web-SVG-Reference-Attribute-primitiveUnits--5a93a0ad8c.md)) for the x and y coordinate, respectively, in the surface normal calculation formulas.

The first number is the x value. The second number is the y value. If the y value is not specified, it defaults to the same value as x. By specifying value(s) for `kernelUnitLength`, the kernel becomes defined in a scalable, abstract coordinate system. If the attribute is not specified, the x and y values represent very small deltas relative to a given position, which might be implemented in some cases as one pixel in the intermediate image offscreen bitmap, which is a pixel-based coordinate system, and thus potentially not scalable.

If a negative or zero value is specified the default value will be used instead.

<table class="properties">
  <tbody>
    <tr>
      <th scope="row">Value</th>
      <td>
        <code
          ><a href="Web-SVG-Guides-Content_type--09af16a30a.md"
            >&#x3C;number-optional-number></a
          ></code
        >
      </td>
    </tr>
    <tr>
      <th scope="row">Default value</th>
      <td><em>Pixel in offscreen bitmap</em></td>
    </tr>
    <tr>
      <th scope="row">Animatable</th>
      <td>Yes</td>
    </tr>
  </tbody>
</table>

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/kernelUnitLength)
