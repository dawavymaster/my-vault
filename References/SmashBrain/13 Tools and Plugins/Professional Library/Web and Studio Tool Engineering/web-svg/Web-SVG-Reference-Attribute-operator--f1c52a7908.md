---
title: MDN — operator
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/operator
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 613869a9ad054164ca7a9959516d5b1cf380f6737e4bba931d19655da16f6de6
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 444
---

# MDN — operator

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [in](Web-SVG-Reference-Attribute-in--ab60e032e2.md) · [in2](Web-SVG-Reference-Attribute-in2--c9059480d9.md) · [<feComposite>](Web-SVG-Reference-Element-feComposite--dadac4b47f.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/operator) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/svg/reference/attribute/operator/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/svg/reference/attribute/operator/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `svg-attribute`
- spec-urls: `['https://drafts.csswg.org/filter-effects-1/#element-attrdef-femorphology-operator', 'https://drafts.csswg.org/filter-effects-1/#element-attrdef-fecomposite-operator']`

## Reference text

The **`operator`** attribute has two meanings based on the context it's used in. Either it defines the compositing or morphing operation to be performed.

You can use this attribute with the following SVG elements:

- [feComposite](Web-SVG-Reference-Element-feComposite--dadac4b47f.md)
- [feMorphology](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/feMorphology)

## Example

```css hidden
html,
body,
svg {
  height: 100%;
  font:
    20px "Helvetica",
    "Arial",
    sans-serif;
}
```

```html
<svg viewBox="0 0 120 70" xmlns="http://www.w3.org/2000/svg">
  <filter id="erode">
    <feMorphology operator="erode" radius="0.4" />
  </filter>
  <filter id="dilate">
    <feMorphology operator="dilate" radius="0.8" />
  </filter>

  <text x="0" y="15">Normal text</text>
  <text x="0" y="40" filter="url(#erode)">Thin text</text>
  <text x="0" y="65" filter="url(#dilate)">Fat text</text>
</svg>
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/operator)

## feComposite

For [feComposite](Web-SVG-Reference-Element-feComposite--dadac4b47f.md), `operator` defines the compositing operation that is to be performed.

<table class="properties">
  <tbody>
    <tr>
      <th scope="row">Value</th>
      <td>
        <code>over</code> | <code>in</code> | <code>out</code> |
        <code>atop</code> | <code>xor</code> | <code>lighter</code> |
        <code>arithmetic</code>
      </td>
    </tr>
    <tr>
      <th scope="row">Default value</th>
      <td><code>over</code></td>
    </tr>
    <tr>
      <th scope="row">Animatable</th>
      <td>Yes</td>
    </tr>
  </tbody>
</table>

- `over`
  - : This value indicates that the source graphic defined in the [in](Web-SVG-Reference-Attribute-in--ab60e032e2.md) attribute is placed over the destination graphic defined in the [in2](Web-SVG-Reference-Attribute-in2--c9059480d9.md) attribute.
- `in`
  - : This value indicates that the parts of the source graphic defined in the `in` attribute that overlap the destination graphic defined in the `in2` attribute, replace the destination graphic.
- `out`
  - : This value indicates that the parts of the source graphic defined in the `in` attribute that fall outside the destination graphic defined in the `in2` attribute, are displayed.
- `atop`
  - : This value indicates that the parts of the source graphic defined in the `in` attribute, which overlap the destination graphic defined in the `in2` attribute, replace the destination graphic. The parts of the destination graphic that do not overlap with the source graphic stay untouched.
- `xor`
  - : This value indicates that the non-overlapping regions of the source graphic defined in the `in` attribute and the destination graphic defined in the `in2` attribute are combined.
- `lighter`
  - : This value indicates that the sum of the source graphic defined in the `in` attribute and the destination graphic defined in the `in2` attribute is displayed.
- `arithmetic`
  - : This value indicates that the source graphic defined in the `in` attribute and the destination graphic defined in the `in2` attribute are combined using the following formula:

    `result = k1*i1*i2 + k2*i1 + k3*i2 + k4`

    where:
    `i1` and `i2` indicate the corresponding pixel channel values of the input image, which map to `in` and `in2` respectively, and [k1](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/k1), [k2](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/k2), [k3](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/k3), and [k4](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/k4) indicate the values of the attributes with the same name.

## feMorphology

For [feMorphology](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/feMorphology), `operator` defines whether to erode (i.e., thin) or dilate (fatten) the source graphic.

<table class="properties">
  <tbody>
    <tr>
      <th scope="row">Value</th>
      <td><code>erode</code> | <code>dilate</code></td>
    </tr>
    <tr>
      <th scope="row">Default value</th>
      <td><code>erode</code></td>
    </tr>
    <tr>
      <th scope="row">Animatable</th>
      <td>Yes</td>
    </tr>
  </tbody>
</table>

- `erode`
  - : This value thins the source graphic defined in the [in](Web-SVG-Reference-Attribute-in--ab60e032e2.md) attribute.
- `dilate`
  - : This value fattens the source graphic defined in the `in` attribute.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/operator)
