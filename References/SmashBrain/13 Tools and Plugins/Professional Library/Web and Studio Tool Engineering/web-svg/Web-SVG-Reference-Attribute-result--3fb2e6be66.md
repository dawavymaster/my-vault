---
title: MDN — result
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/result
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 0da89bdb838710a72bb81ea7f49a6f1aec9a3c14ece76e9bdad57bb0cf0c081c
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 191
---

# MDN — result

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [`<custom-ident>` CSS type](../web-css/Web-CSS-Reference-Values-custom-ident--632ccc44ab.md) · [in](Web-SVG-Reference-Attribute-in--ab60e032e2.md) · [<feColorMatrix>](Web-SVG-Reference-Element-feColorMatrix--390ec51ce1.md) · [<feComponentTransfer>](Web-SVG-Reference-Element-feComponentTransfer--243c1b4185.md) · [<feComposite>](Web-SVG-Reference-Element-feComposite--dadac4b47f.md) · [<feConvolveMatrix>](Web-SVG-Reference-Element-feConvolveMatrix--d7e3ad2428.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/result) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/svg/reference/attribute/result/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/svg/reference/attribute/result/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `svg-attribute`
- spec-urls: `https://drafts.csswg.org/filter-effects-1/#element-attrdef-filter-primitive-result`

## Reference text

The **`result`** attribute defines the assigned name for this filter primitive. If supplied, then graphics that result from processing this filter primitive can be referenced by an [in](Web-SVG-Reference-Attribute-in--ab60e032e2.md) attribute on a subsequent filter primitive within the same [filter](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/filter) element. If no value is provided, the output will only be available for re-use as the implicit input into the next filter primitive if that filter primitive provides no value for its `in` attribute.

You can use this attribute with the following SVG elements:

- [feBlend](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/feBlend)
- [feColorMatrix](Web-SVG-Reference-Element-feColorMatrix--390ec51ce1.md)
- [feComponentTransfer](Web-SVG-Reference-Element-feComponentTransfer--243c1b4185.md)
- [feComposite](Web-SVG-Reference-Element-feComposite--dadac4b47f.md)
- [feConvolveMatrix](Web-SVG-Reference-Element-feConvolveMatrix--d7e3ad2428.md)
- [feDiffuseLighting](Web-SVG-Reference-Element-feDiffuseLighting--4d791ee2b4.md)
- [feDisplacementMap](Web-SVG-Reference-Element-feDisplacementMap--c97c7eee75.md)
- [feDropShadow](Web-SVG-Reference-Element-feDropShadow--2723564776.md)
- [feFlood](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/feFlood)
- [feGaussianBlur](Web-SVG-Reference-Element-feGaussianBlur--6b45b2b23b.md)
- [feImage](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/feImage)
- [feMerge](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/feMerge)
- [feMorphology](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/feMorphology)
- [feOffset](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/feOffset)
- [feSpecularLighting](Web-SVG-Reference-Element-feSpecularLighting--02b7e511c9.md)
- [feTile](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/feTile)
- [feTurbulence](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/feTurbulence)

## Example

```css hidden
html,
body,
svg {
  height: 100%;
}
```

```html
<svg viewBox="0 0 220 220" xmlns="http://www.w3.org/2000/svg">
  <filter id="displacementFilter">
    <feTurbulence
      type="turbulence"
      baseFrequency="0.05"
      numOctaves="2"
      result="turbulence" />
    <feDisplacementMap
      in2="turbulence"
      in="SourceGraphic"
      scale="50"
      xChannelSelector="R"
      yChannelSelector="G" />
  </filter>

  <circle cx="100" cy="100" r="100" filter="url(#displacementFilter)" />
</svg>
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/result)

## Usage notes

<table class="properties">
  <tbody>
    <tr>
      <th scope="row">Value</th>
      <td><code>&#x3C;filter-primitive-reference></code></td>
    </tr>
    <tr>
      <th scope="row">Default value</th>
      <td><em>None</em></td>
    </tr>
    <tr>
      <th scope="row">Animatable</th>
      <td>Yes</td>
    </tr>
  </tbody>
</table>

- `<filter-primitive-reference>`
  - : This value is a [custom-ident](../web-css/Web-CSS-Reference-Values-custom-ident--632ccc44ab.md) and defines the name for the filter primitive. It is only meaningful within a given [filter](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/filter) element and thus has only local scope. It is legal for the same `<filter-primitive-reference>` to appear multiple times within the same `<filter>` element. When referenced, this value will use the closest preceding filter primitive with the given result.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/result)
