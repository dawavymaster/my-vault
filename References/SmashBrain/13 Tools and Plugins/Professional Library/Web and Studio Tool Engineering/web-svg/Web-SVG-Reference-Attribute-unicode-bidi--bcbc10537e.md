---
title: MDN — unicode-bidi
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/unicode-bidi
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: b27865eacdcc6db8c7f649799b0ce4c78f659ca555c4ff2f77f62b7177aa1dd3
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 157
---

# MDN — unicode-bidi

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [`unicode-bidi` CSS property](../web-css/Web-CSS-Reference-Properties-unicode-bidi--1449b132f7.md) · [direction](Web-SVG-Reference-Attribute-direction--fac67e515a.md) · [<text>](Web-SVG-Reference-Element-text--d3ea856586.md) · [<textPath>](Web-SVG-Reference-Element-textPath--757425084c.md) · [<tspan>](Web-SVG-Reference-Element-tspan--798788b2ac.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/unicode-bidi) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/svg/reference/attribute/unicode-bidi/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/svg/reference/attribute/unicode-bidi/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `svg-attribute`
- browser-compat: `svg.global_attributes.unicode-bidi`

## Reference text

The **`unicode-bidi`** attribute, together with the [direction](Web-SVG-Reference-Attribute-direction--fac67e515a.md) attribute, determines how bidirectional text in a document is handled. For example, if a block of content contains both left-to-right and right-to-left text, the browser uses the Unicode bidirectional algorithm to decide how to display the text. The `unicode-bidi` attribute allows the developer to override this algorithm and control the text embedding.

> [!NOTE]
> As a presentation attribute, `unicode-bidi` also has a CSS property counterpart: [unicode-bidi](../web-css/Web-CSS-Reference-Properties-unicode-bidi--1449b132f7.md). When both are specified, the CSS property takes priority.

## Elements

You can use this attribute with the following SVG elements:

- [textPath](Web-SVG-Reference-Element-textPath--757425084c.md)
- [text](Web-SVG-Reference-Element-text--d3ea856586.md)
- [tspan](Web-SVG-Reference-Element-tspan--798788b2ac.md)

## Usage notes

<table class="properties">
  <tbody>
    <tr>
      <th scope="row">Value</th>
      <td>See [unicode-bidi](../web-css/Web-CSS-Reference-Properties-unicode-bidi--1449b132f7.md)</td>
    </tr>
    <tr>
      <th scope="row">Default value</th>
      <td><code>normal</code></td>
    </tr>
    <tr>
      <th scope="row">Animatable</th>
      <td>No</td>
    </tr>
  </tbody>
</table>

For a description of the values, please refer to the CSS [unicode-bidi](../web-css/Web-CSS-Reference-Properties-unicode-bidi--1449b132f7.md) property.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/unicode-bidi)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/unicode-bidi)

## See also

- CSS [unicode-bidi](../web-css/Web-CSS-Reference-Properties-unicode-bidi--1449b132f7.md) property
