---
title: MDN — image-rendering
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/image-rendering
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: cf1e7d4363e3378c9769f44b0629c3d43084fa0a942a215d292ebe4d8c8d8911
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 187
---

# MDN — image-rendering

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [`image-rendering` CSS property](../web-css/Web-CSS-Reference-Properties-image-rendering--8d1481c0b7.md) · [<image>](Web-SVG-Reference-Element-image--eaee3ac2cb.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/image-rendering) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/svg/reference/attribute/image-rendering/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/svg/reference/attribute/image-rendering/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `svg-attribute`
- browser-compat: `svg.global_attributes.image-rendering`

## Reference text

The **`image-rendering`** attribute provides a hint to the browser about how to make speed vs. quality tradeoffs as it performs image processing.

The resampling is always done in a true color (e.g., 24-bit) color space even if the original data and/or the target device is indexed color.

> [!NOTE]
> As a presentation attribute, `image-rendering` also has a CSS property counterpart: [image-rendering](../web-css/Web-CSS-Reference-Properties-image-rendering--8d1481c0b7.md). When both are specified, the CSS property takes priority.

You can use this attribute with the following SVG elements:

- [image](Web-SVG-Reference-Element-image--eaee3ac2cb.md)

## Usage notes

<table class="properties">
  <tbody>
    <tr>
      <th scope="row">Value</th>
      <td>
        <code>auto</code> | <code>optimizeSpeed</code> |
        <code>optimizeQuality</code>
      </td>
    </tr>
    <tr>
      <th scope="row">Default value</th>
      <td><code>auto</code></td>
    </tr>
    <tr>
      <th scope="row">Animatable</th>
      <td>Yes</td>
    </tr>
  </tbody>
</table>

- `auto`
  - : Indicates that the user agent shall make appropriate tradeoffs to balance speed and quality, but quality shall be given more importance than speed.
- `optimizeSpeed`
  - : Indicates that the user agent shall emphasize rendering speed over quality.
- `optimizeQuality`
  - : Indicates that the user agent shall emphasize quality over rendering speed.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/image-rendering)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/image-rendering)

## See also

- CSS [image-rendering](../web-css/Web-CSS-Reference-Properties-image-rendering--8d1481c0b7.md) property
