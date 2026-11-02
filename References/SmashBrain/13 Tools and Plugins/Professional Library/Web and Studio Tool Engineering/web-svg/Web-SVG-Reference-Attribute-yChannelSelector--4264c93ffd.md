---
title: MDN — yChannelSelector
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/yChannelSelector
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: a8a76b1eae1ad6da6a4dbff75af55add3929fec726e6c4475b5a4ea97157e99d
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 212
---

# MDN — yChannelSelector

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [in](Web-SVG-Reference-Attribute-in--ab60e032e2.md) · [in2](Web-SVG-Reference-Attribute-in2--c9059480d9.md) · [<feDisplacementMap>](Web-SVG-Reference-Element-feDisplacementMap--c97c7eee75.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/yChannelSelector) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/svg/reference/attribute/ychannelselector/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/svg/reference/attribute/ychannelselector/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `svg-attribute`
- browser-compat: `svg.elements.feDisplacementMap.yChannelSelector`

## Reference text

The **`yChannelSelector`** attribute indicates which color channel from [in2](Web-SVG-Reference-Attribute-in2--c9059480d9.md) to use to displace the pixels in [in](Web-SVG-Reference-Attribute-in--ab60e032e2.md) along the y-axis.

## Elements

You can use this attribute with the [feDisplacementMap](Web-SVG-Reference-Element-feDisplacementMap--c97c7eee75.md) SVG element.

## Usage notes

<table class="properties">
  <tbody>
    <tr>
      <th scope="row">Value</th>
      <td><code>R</code> | <code>G</code> | <code>B</code> | <code>A</code></td>
    </tr>
    <tr>
      <th scope="row">Default value</th>
      <td><code>A</code></td>
    </tr>
    <tr>
      <th scope="row">Animatable</th>
      <td>Yes</td>
    </tr>
  </tbody>
</table>

- `R`
  - : This keyword specifies that the red color channel of the input image defined in [in2](Web-SVG-Reference-Attribute-in2--c9059480d9.md) will be used to displace the pixels of the input image defined in [in](Web-SVG-Reference-Attribute-in--ab60e032e2.md) along the y-axis.
- `G`
  - : This keyword specifies that the green color channel of the input image defined in [in2](Web-SVG-Reference-Attribute-in2--c9059480d9.md) will be used to displace the pixels of the input image defined in [in](Web-SVG-Reference-Attribute-in--ab60e032e2.md) along the y-axis.
- `B`
  - : This keyword specifies that the blue color channel of the input image defined in [in2](Web-SVG-Reference-Attribute-in2--c9059480d9.md) will be used to displace the pixels of the input image defined in [in](Web-SVG-Reference-Attribute-in--ab60e032e2.md) along the y-axis.
- `A`
  - : This keyword specifies that the alpha channel of the input image defined in [in2](Web-SVG-Reference-Attribute-in2--c9059480d9.md) will be used to displace the pixels of the input image defined in [in](Web-SVG-Reference-Attribute-in--ab60e032e2.md) along the y-axis.

## Examples

```css hidden
html,
body,
svg {
  height: 100%;
}
```

```html
<svg viewBox="0 0 440 160" xmlns="http://www.w3.org/2000/svg">
  <filter id="displacementFilter">
    <feImage
      href="mdn.svg"
      x="0"
      y="0"
      width="100%"
      height="100%"
      result="abc" />
    <feDisplacementMap
      in2="abc"
      in="SourceGraphic"
      scale="30"
      yChannelSelector="R" />
  </filter>
  <filter id="displacementFilter2">
    <feImage
      href="mdn.svg"
      x="0"
      y="0"
      width="100%"
      height="100%"
      result="abc" />
    <feDisplacementMap
      in2="abc"
      in="SourceGraphic"
      scale="30"
      yChannelSelector="B" />
  </filter>

  <text x="10" y="60" font-size="50" filter="url(#displacementFilter)">
    Some displaced text
  </text>
  <text x="10" y="120" font-size="50" filter="url(#displacementFilter2)">
    Some displaced text
  </text>
</svg>
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/yChannelSelector)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/yChannelSelector)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/yChannelSelector)
