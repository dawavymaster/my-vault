---
title: MDN — to
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/to
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 4d6b9b75d7cdb7c4aa7d517716d5cc7080d5a42dc05a62eabd8f2e0aa0c60a9c
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 208
---

# MDN — to

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [from](Web-SVG-Reference-Attribute-from--645ad01534.md) · [values](Web-SVG-Reference-Attribute-values--1e05383ab9.md) · [<animate>](Web-SVG-Reference-Element-animate--d9c99ed604.md) · [<animateMotion>](Web-SVG-Reference-Element-animateMotion--fffb96c4c9.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/to) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/svg/reference/attribute/to/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/svg/reference/attribute/to/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `svg-attribute`
- spec-urls: `['https://svgwg.org/specs/animations/#SetElementToAttribute', 'https://svgwg.org/specs/animations/#ToAttribute']`

## Reference text

The **`to`** attribute indicates the final value of the attribute that will be modified during the animation.

The value of the attribute will change between the [from](Web-SVG-Reference-Attribute-from--645ad01534.md) attribute value and this value.

You can use this attribute with the following SVG elements:

- [animate](Web-SVG-Reference-Element-animate--d9c99ed604.md)
- [animateMotion](Web-SVG-Reference-Element-animateMotion--fffb96c4c9.md)
- [animateTransform](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/animateTransform)
- [set](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/set)

## Example

```css hidden
html,
body,
svg {
  height: 100%;
}
```

```html
<svg viewBox="0 0 200 200" xmlns="http://www.w3.org/2000/svg">
  <rect x="10" y="10" width="100" height="100">
    <animate
      attributeType="XML"
      attributeName="width"
      fill="freeze"
      from="100"
      to="150"
      dur="3s" />
  </rect>
</svg>
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/to)

## animate, animateMotion, animateTransform

For [animate](Web-SVG-Reference-Element-animate--d9c99ed604.md), [animateMotion](Web-SVG-Reference-Element-animateMotion--fffb96c4c9.md), and [animateTransform](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/animateTransform), `to` specifies the ending value of the animation.

<table class="properties">
  <tbody>
    <tr>
      <th scope="row">Value</th>
      <td><code>&#x3C;value></code></td>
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

The exact value type for this attribute depend on the value of the attribute that will be animated.

If a list of values is defined via the [values](Web-SVG-Reference-Attribute-values--1e05383ab9.md) attribute, the `to` attribute is ignored.

## set

For the [set](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/set) element, `to` specifies the value for the attribute during the duration of the element.

<table class="properties">
  <tbody>
    <tr>
      <th scope="row">Value</th>
      <td><code>&#x3C;value></code></td>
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

The exact value type for this attribute depend on the value of the attribute that will be animated.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/to)
