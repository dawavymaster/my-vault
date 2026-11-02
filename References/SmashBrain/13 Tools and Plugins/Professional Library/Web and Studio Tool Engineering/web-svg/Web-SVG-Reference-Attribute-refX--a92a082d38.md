---
title: MDN — refX
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/refX
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 5f593db4cc04afde9d979ea81d14568e7d65276224aab82cde1cf073ba85c44f
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 473
---

# MDN — refX

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [`<length>` CSS type](../web-css/Web-CSS-Reference-Values-length--3aea6e399e.md) · [`<number>` CSS type](../web-css/Web-CSS-Reference-Values-number--b3ba697ee0.md) · [preserveAspectRatio](Web-SVG-Reference-Attribute-preserveAspectRatio--ca42327817.md) · [refY](Web-SVG-Reference-Attribute-refY--58c37f713e.md) · [viewBox](Web-SVG-Reference-Attribute-viewBox--287a30fbd3.md) · [x](Web-SVG-Reference-Attribute-x--a348685381.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/refX) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/svg/reference/attribute/refx/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/svg/reference/attribute/refx/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `svg-attribute`
- spec-urls: `['https://w3c.github.io/svgwg/svg2-draft/painting.html#MarkerElementRefXAttribute', 'https://w3c.github.io/svgwg/svg2-draft/struct.html#SymbolElementRefXAttribute']`

## Reference text

The **`refX`** attribute defines the x coordinate of an element's reference point.

You can use this attribute with the following SVG elements:

- [marker](Web-SVG-Reference-Element-marker--2d57f05807.md)
- [symbol](Web-SVG-Reference-Element-symbol--144acb750d.md)

## marker

For [marker](Web-SVG-Reference-Element-marker--2d57f05807.md), `refX` defines the x coordinate of the marker's reference point, which is to be placed exactly at the marker's position on the shape.

<table class="properties">
  <tbody>
    <tr>
      <th scope="row">Value</th>
      <td>
        [length-percentage](https://developer.mozilla.org/en-US/docs/Web/CSS/length-percentage) |
        [number](../web-css/Web-CSS-Reference-Values-number--b3ba697ee0.md) | <code>left</code> | <code>center</code> |
        <code>right</code>
      </td>
    </tr>
    <tr>
      <th scope="row">Default value</th>
      <td><code>0</code></td>
    </tr>
    <tr>
      <th scope="row">Animatable</th>
      <td>Yes</td>
    </tr>
  </tbody>
</table>

- `<length-percentage>`
  - : Lengths are interpreted as being in the coordinate system of the marker contents, after application of the [viewBox](Web-SVG-Reference-Attribute-viewBox--287a30fbd3.md) and [preserveAspectRatio](Web-SVG-Reference-Attribute-preserveAspectRatio--ca42327817.md) attributes.

    Percentage values are interpreted as being a percentage of the [viewBox](Web-SVG-Reference-Attribute-viewBox--287a30fbd3.md) width.

- `<number>`
  - : Numbers are interpreted as being in the coordinate system of the marker contents, after application of the [viewBox](Web-SVG-Reference-Attribute-viewBox--287a30fbd3.md) and [preserveAspectRatio](Web-SVG-Reference-Attribute-preserveAspectRatio--ca42327817.md) attributes.
- `left`
  - : The reference point of the marker is placed at the left edge of the shape.
- `center`
  - : The reference point of the marker is placed at the horizontal center of the shape.
- `right`
  - : The reference point of the marker is placed at the right edge of the shape.

## symbol

For [symbol](Web-SVG-Reference-Element-symbol--144acb750d.md), `refX` defines the x coordinate of the symbol, which is defined by the cumulative effect of the [x](Web-SVG-Reference-Attribute-x--a348685381.md) attribute and any transformations on the [symbol](Web-SVG-Reference-Element-symbol--144acb750d.md) and its host [use](Web-SVG-Reference-Element-use--b16e1da4ab.md) element.

Unlike other positioning attributes, `refX` is interpreted as being in the coordinate system of the symbol contents, after application of the [viewBox](Web-SVG-Reference-Attribute-viewBox--287a30fbd3.md) and [preserveAspectRatio](Web-SVG-Reference-Attribute-preserveAspectRatio--ca42327817.md) attributes. If the attribute is not specified, no horizontal adjustment is made, and the left side of the symbol's rectangular viewport region (regardless of the `viewBox` coordinate) is positioned at the x coordinate.

> [!NOTE]
> For backwards compatibility, the behavior when `refX` is not specified on a `<symbol>` element is different from when it is specified with a value of `0`, and therefore different from the behavior when an equivalent attribute is not specified on a [marker](Web-SVG-Reference-Element-marker--2d57f05807.md) element.

<table class="properties">
  <tbody>
    <tr>
      <th scope="row">Value</th>
      <td>
        [length](../web-css/Web-CSS-Reference-Values-length--3aea6e399e.md) | <code>left</code> | <code>center</code> |
        <code>right</code>
      </td>
    </tr>
    <tr>
      <th scope="row">Default value</th>
      <td>None</td>
    </tr>
    <tr>
      <th scope="row">Animatable</th>
      <td>Yes</td>
    </tr>
  </tbody>
</table>

- `<length-percentage>`
  - : Lengths are interpreted as being in the coordinate system of the marker contents, after application of the [viewBox](Web-SVG-Reference-Attribute-viewBox--287a30fbd3.md) and [preserveAspectRatio](Web-SVG-Reference-Attribute-preserveAspectRatio--ca42327817.md) attributes.

    Percentage values are interpreted as being a percentage of the [viewBox](Web-SVG-Reference-Attribute-viewBox--287a30fbd3.md) width.

- `<number>`
  - : Numbers are interpreted as being in the coordinate system of the marker contents, after application of the [viewBox](Web-SVG-Reference-Attribute-viewBox--287a30fbd3.md) and [preserveAspectRatio](Web-SVG-Reference-Attribute-preserveAspectRatio--ca42327817.md) attributes.
- `left`
  - : The reference point of the marker is placed at the left edge of the shape.
- `center`
  - : The reference point of the marker is placed at the horizontal center of the shape.
- `right`
  - : The reference point of the marker is placed at the right edge of the shape.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/refX)

## See also

- [refY](Web-SVG-Reference-Attribute-refY--58c37f713e.md)
