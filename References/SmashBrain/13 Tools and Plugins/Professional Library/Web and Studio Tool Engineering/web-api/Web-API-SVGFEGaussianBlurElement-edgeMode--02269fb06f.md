---
title: 'MDN — SVGFEGaussianBlurElement: edgeMode property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/SVGFEGaussianBlurElement/edgeMode
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 547ae8e8ed8f655e9b208c68d3fabe8efb60da1b3a1051fa968d2a86a92c43d0
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 178
---

# MDN — SVGFEGaussianBlurElement: edgeMode property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [SVGFEGaussianBlurElement](Web-API-SVGFEGaussianBlurElement--f3c3902441.md) · [edgeMode](../web-svg/Web-SVG-Reference-Attribute-edgeMode--e97f7f0ff0.md) · [<feGaussianBlur>](../web-svg/Web-SVG-Reference-Element-feGaussianBlur--6b45b2b23b.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/SVGFEGaussianBlurElement/edgeMode) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/svgfegaussianblurelement/edgemode/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/svgfegaussianblurelement/edgemode/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.SVGFEGaussianBlurElement.edgeMode`

## Reference text

The **`edgeMode`** read-only property of the [SVGFEGaussianBlurElement](Web-API-SVGFEGaussianBlurElement--f3c3902441.md) interface determines what color values to use when the blur needs to sample pixels beyond the edge of the input image. It reflects the [edgeMode](../web-svg/Web-SVG-Reference-Attribute-edgeMode--e97f7f0ff0.md) attribute of the given [feGaussianBlur](../web-svg/Web-SVG-Reference-Element-feGaussianBlur--6b45b2b23b.md) element.

Its value is one of the `SVG_EDGEMODE_*` constants defined on the [SVGFEGaussianBlurElement](Web-API-SVGFEGaussianBlurElement--f3c3902441.md) interface.

## Value

An [SVGAnimatedEnumeration](https://developer.mozilla.org/en-US/docs/Web/API/SVGAnimatedEnumeration) object. The `baseVal` property of this object contains one of the following values:

- `0`
  - : Represents `SVG_EDGEMODE_UNKNOWN`, which means that the [edgeMode](../web-svg/Web-SVG-Reference-Attribute-edgeMode--e97f7f0ff0.md) attribute has a value other than the predefined keywords.
- `1`
  - : Represents `SVG_EDGEMODE_DUPLICATE`, which means that the input image is extended along each of its borders as necessary by duplicating the color values at the given edge of the input image.
- `2`
  - : Represents `SVG_EDGEMODE_WRAP`, which means that the input image is extended by taking the color values from the opposite edge of the image.
- `3`
  - : Represents `SVG_EDGEMODE_NONE`, which means that the input image is extended with pixel values of zero for the R, G, B, and A channels.

## Examples

### Accessing the `edgeMode` property

```html
<svg
  viewBox="0 0 200 200"
  width="300"
  height="300"
  xmlns="http://www.w3.org/2000/svg">
  <defs>
    <filter id="blur-filter">
      <feGaussianBlur in="SourceGraphic" stdDeviation="5" />
    </filter>
  </defs>
  <rect
    x="20"
    y="20"
    width="160"
    height="160"
    fill="rebeccapurple"
    filter="url(#blur-filter)" />
</svg>
<output></output>
```

```css hidden
body {
  font-family: system-ui;
}

output {
  display: block;
  font: inherit;
  white-space: pre;
}
```

We can access the `edgeMode` property to read the current value:

```js
const gaussianBlur = document.querySelector("feGaussianBlur");
const log = document.querySelector("output");

if (gaussianBlur.edgeMode) {
  // Default edgeMode for feGaussianBlur is "none" (3)
  log.textContent = `edgeMode.baseVal: ${gaussianBlur.edgeMode.baseVal}`;
} else {
  log.textContent = "edgeMode is not supported in this browser";
}
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/SVGFEGaussianBlurElement/edgeMode)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/SVGFEGaussianBlurElement/edgeMode)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/SVGFEGaussianBlurElement/edgeMode)

## See also

- [edgeMode](../web-svg/Web-SVG-Reference-Attribute-edgeMode--e97f7f0ff0.md)
- [SVGFEConvolveMatrixElement.edgeMode](https://developer.mozilla.org/en-US/docs/Web/API/SVGFEConvolveMatrixElement/edgeMode)
