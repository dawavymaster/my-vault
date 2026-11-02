---
title: MDN — method
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/method
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 49c145bc6a4c891c284a6538ad8086616938929651e3d26a8b019e96bfa5b999
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 179
---

# MDN — method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [SVGTextPathElement: method property](../web-api/Web-API-SVGTextPathElement-method--2224999780.md) · [<textPath>](Web-SVG-Reference-Element-textPath--757425084c.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/method) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/svg/reference/attribute/method/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/svg/reference/attribute/method/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `svg-attribute`
- browser-compat: `svg.elements.textPath.method`

## Reference text

The **`method`** attribute indicates the method by which text should be rendered along the path of a [textPath](Web-SVG-Reference-Element-textPath--757425084c.md) element.

You can use this attribute with the following SVG elements:

- [textPath](Web-SVG-Reference-Element-textPath--757425084c.md)

## textPath

For [textPath](Web-SVG-Reference-Element-textPath--757425084c.md), `method` indicates the method by which text should be rendered along the path.

<table class="properties">
  <tbody>
    <tr>
      <th scope="row">Value</th>
      <td><code>align</code> | <code>stretch</code></td>
    </tr>
    <tr>
      <th scope="row">Default value</th>
      <td><code>align</code></td>
    </tr>
    <tr>
      <th scope="row">Animatable</th>
      <td>Yes</td>
    </tr>
  </tbody>
</table>

- align
  - : This value indicates that the characters should be rendered so that they are not stretched or warped. The characters are rotated, scaled and translated when they are rendered. As a result, for fonts with connected characters (e.g., cursive fonts), the connections may not align properly when text is rendered along the path.
- stretch
  - : This value indicates that the character outlines will be converted into paths, and then stretched and possibly warped. With this approach, connected characters, such as in cursive fonts, will maintain their connections.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/method)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/method)

## See also

- [SVGTextPathElement.method](../web-api/Web-API-SVGTextPathElement-method--2224999780.md)
