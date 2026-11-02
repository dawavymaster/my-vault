---
title: MDN — mask-type
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/mask-type
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 92cf50c3c67ed8ccf4aa4ea7404e0a9d3658af23c1e26000794acdd5b9ee76b1
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 235
---

# MDN — mask-type

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Introduction to CSS masking](../web-css/Web-CSS-Guides-Masking-Introduction--96d8c23d7a.md) · [`mask-mode` CSS property](../web-css/Web-CSS-Reference-Properties-mask-mode--ff5fb97ab3.md) · [`mask-type` CSS property](../web-css/Web-CSS-Reference-Properties-mask-type--4e6627b665.md) · [<mask>](Web-SVG-Reference-Element-mask--c937f72503.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/mask-type) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/svg/reference/attribute/mask-type/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/svg/reference/attribute/mask-type/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `svg-attribute`
- browser-compat: `svg.elements.mask.mask-type`

## Reference text

The **`mask-type`** attribute indicates which mask mode, _alpha_ or _luminance_, to use for the contents of the [mask](Web-SVG-Reference-Element-mask--c937f72503.md) element when masking.

You can use this attribute with the following SVG elements:

- [mask](Web-SVG-Reference-Element-mask--c937f72503.md)

> [!NOTE]
> This presentation attribute has a CSS property counterpart: [mask-type](../web-css/Web-CSS-Reference-Properties-mask-type--4e6627b665.md). When both are specified, the CSS property takes priority.

## Example

```css hidden
html,
body,
svg {
  height: 100%;
}
```

```html
<svg viewBox="0 0 100 100" xmlns="http://www.w3.org/2000/svg">
  <!-- Two identical masks other than the id and mask-type values -->
  <mask id="myMask1" mask-type="alpha">
    <rect
      fill="rgb(10% 10% 10% / 0.4)"
      x="0"
      y="0"
      width="100%"
      height="100%" />
    <circle fill="rgb(90% 90% 90% / 0.6)" cx="50" cy="50" r="35" />
  </mask>

  <mask id="myMask2" mask-type="luminance">
    <rect
      fill="rgb(10% 10% 10% / 0.4)"
      x="0"
      y="0"
      width="100%"
      height="100%" />
    <circle fill="rgb(90% 90% 90% / 0.6)" cx="50" cy="50" r="35" />
  </mask>

  <!-- The first rect is masked with an alpha mask -->
  <rect x="0" y="0" width="45" height="45" mask="url(#myMask1)" fill="red" />

  <!-- The last rect is masked with a luminance mask -->
  <rect x="55" y="0" width="45" height="45" mask="url(#myMask2)" fill="red" />
</svg>
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/mask-type)

## mask

For [mask](Web-SVG-Reference-Element-mask--c937f72503.md), the `mask-type` defines whether the content of the mask element is treated as a luminance mask or an alpha mask.

<table class="properties">
  <tbody>
    <tr>
      <th scope="row">Value</th>
      <td><code>alpha</code> | <code>luminance</code></td>
    </tr>
    <tr>
      <th scope="row">Default value</th>
      <td><code>luminance</code></td>
    </tr>
    <tr>
      <th scope="row">Animatable</th>
      <td>Discrete</td>
    </tr>
  </tbody>
</table>

- `alpha`
  - : This value indicates that the [mask](Web-SVG-Reference-Element-mask--c937f72503.md) element's alpha values should be used; the pixels of the masked object match the opaqueness of the mask areas, without regard to the luminance of the colors of the mask.
- `luminance`
  - : This value indicates that the [mask](Web-SVG-Reference-Element-mask--c937f72503.md) element's luminance values should be used; the opaqueness of the masked object depends on the opacity and lightness of the mask. The opacity of a `luminance` mask is determined by the `R`, `G`, `B`, and `A` channels of the mask, using the equation `((0.2125 * R) + (0.7154 * G) + (0.0721 * B)) * A`.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/mask-type)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/mask-type)

## See also

- CSS [mask-type](../web-css/Web-CSS-Reference-Properties-mask-type--4e6627b665.md) property
- CSS [mask-mode](../web-css/Web-CSS-Reference-Properties-mask-mode--ff5fb97ab3.md) property
- [Introduction to CSS masking](../web-css/Web-CSS-Guides-Masking-Introduction--96d8c23d7a.md)
