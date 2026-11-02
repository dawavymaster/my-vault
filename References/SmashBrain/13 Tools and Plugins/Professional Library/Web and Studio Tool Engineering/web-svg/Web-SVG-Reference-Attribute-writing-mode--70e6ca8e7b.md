---
title: MDN — writing-mode
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/writing-mode
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 48f4dac18ce180c49788e71465af11567affc1af28b2605126d4db39aaa42124
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 220
---

# MDN — writing-mode

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [`writing-mode` CSS property](../web-css/Web-CSS-Reference-Properties-writing-mode--35c2634f7d.md) · [direction](Web-SVG-Reference-Attribute-direction--fac67e515a.md) · [unicode-bidi](Web-SVG-Reference-Attribute-unicode-bidi--bcbc10537e.md) · [<text>](Web-SVG-Reference-Element-text--d3ea856586.md) · [<textPath>](Web-SVG-Reference-Element-textPath--757425084c.md) · [<tspan>](Web-SVG-Reference-Element-tspan--798788b2ac.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/writing-mode) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/svg/reference/attribute/writing-mode/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/svg/reference/attribute/writing-mode/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `svg-attribute`
- browser-compat: `svg.global_attributes.writing-mode`

## Reference text

The **`writing-mode`** attribute specifies whether the initial inline-progression-direction for a [text](Web-SVG-Reference-Element-text--d3ea856586.md) element shall be left-to-right, right-to-left, or top-to-bottom. The `writing-mode` attribute applies only to [text](Web-SVG-Reference-Element-text--d3ea856586.md) elements; the attribute is ignored for [tspan](Web-SVG-Reference-Element-tspan--798788b2ac.md) and [textPath](Web-SVG-Reference-Element-textPath--757425084c.md) sub-elements. (Note that the inline-progression-direction can change within a [text](Web-SVG-Reference-Element-text--d3ea856586.md) element due to the Unicode bidirectional algorithm and properties [direction](Web-SVG-Reference-Attribute-direction--fac67e515a.md) and [unicode-bidi](Web-SVG-Reference-Attribute-unicode-bidi--bcbc10537e.md).)

> [!NOTE]
> As a presentation attribute, `writing-mode` also has a CSS property counterpart: [writing-mode](../web-css/Web-CSS-Reference-Properties-writing-mode--35c2634f7d.md). When both are specified, the CSS property takes priority.

You can use this attribute with the following SVG elements:

- [text](Web-SVG-Reference-Element-text--d3ea856586.md)
- [textPath](Web-SVG-Reference-Element-textPath--757425084c.md)
- [tspan](Web-SVG-Reference-Element-tspan--798788b2ac.md)

## Usage notes

<table class="properties">
  <tbody>
    <tr>
      <th scope="row">Default value</th>
      <td><code>horizontal-tb</code></td>
    </tr>
    <tr>
      <th scope="row">Value</th>
      <td>
        <code>horizontal-tb</code> | <code>vertical-rl</code> |
        <code>vertical-lr</code>
      </td>
    </tr>
    <tr>
      <th scope="row">Animatable</th>
      <td>Yes</td>
    </tr>
  </tbody>
</table>

- `horizontal-tb`
  - : This value defines a top-to-bottom block flow direction. Both the writing mode and the typographic mode are horizontal.
- `vertical-rl`
  - : This value defines a right-to-left block flow direction. Both the writing mode and the typographic mode are vertical.
- `vertical-lr`
  - : This value defines a left-to-right block flow direction. Both the writing mode and the typographic mode are vertical.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/writing-mode)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/writing-mode)

## See also

- CSS [writing-mode](../web-css/Web-CSS-Reference-Properties-writing-mode--35c2634f7d.md) property
