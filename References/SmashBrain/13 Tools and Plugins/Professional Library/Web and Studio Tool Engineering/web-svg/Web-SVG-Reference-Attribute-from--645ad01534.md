---
title: MDN — from
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/from
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: e33db56bf9ffb123b14cd15537ad23af101193aad24a1d17dd30b32038bcea61
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 150
---

# MDN — from

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [to](Web-SVG-Reference-Attribute-to--32e0565c87.md) · [values](Web-SVG-Reference-Attribute-values--1e05383ab9.md) · [<animate>](Web-SVG-Reference-Element-animate--d9c99ed604.md) · [<animateMotion>](Web-SVG-Reference-Element-animateMotion--fffb96c4c9.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/from) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/svg/reference/attribute/from/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/svg/reference/attribute/from/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `svg-attribute`
- browser-compat: `svg.elements.animate.from`

## Reference text

The **`from`** attribute indicates the initial value of the attribute that will be modified during the animation.

When used with the [to](Web-SVG-Reference-Attribute-to--32e0565c87.md) attribute, the animation will change the modified attribute from the `from` value to the `to` value. When used with the [by](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/by) attribute, the animation will change the attribute relatively from the `from` value by the value specified in `by`.

You can use this attribute with the following SVG elements:

- [animate](Web-SVG-Reference-Element-animate--d9c99ed604.md)
- [animateMotion](Web-SVG-Reference-Element-animateMotion--fffb96c4c9.md)
- [animateTransform](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/animateTransform)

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
  <rect x="10" y="10" height="100">
    <animate attributeName="width" fill="freeze" from="100" to="150" dur="3s" />
  </rect>
</svg>
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/from)

## Usage notes

<table class="properties">
  <tbody>
    <tr>
      <th scope="row">Value</th>
      <td><em>See below</em></td>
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

The exact value type for this attribute depends on the value of the attribute that will be animated.

When a list of values is defined via the [values](Web-SVG-Reference-Attribute-values--1e05383ab9.md) attribute, the `from` attribute is ignored.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/from)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/from)
