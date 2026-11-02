---
title: MDN — stop-color
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/stop-color
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 2b2e80758cce5b420abbc3007d04b59389fa18aa101d8b23009f96c8eaf7053d
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 161
---

# MDN — stop-color

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [`stop-color` CSS property](../web-css/Web-CSS-Reference-Properties-stop-color--d16b258e21.md) · [`<color>` CSS type](../web-css/Web-CSS-Reference-Values-color_value--d48afe8bad.md) · [Content type](Web-SVG-Guides-Content_type--09af16a30a.md) · [stop-opacity](Web-SVG-Reference-Attribute-stop-opacity--5631e719b3.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/stop-color) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/svg/reference/attribute/stop-color/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/svg/reference/attribute/stop-color/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `svg-attribute`
- browser-compat: `svg.global_attributes.stop-color`

## Reference text

The **`stop-color`** attribute indicates what color to use at a gradient stop.

> [!NOTE]
> With respect to gradients, SVG treats the `transparent` keyword differently than CSS. SVG does not calculate gradients in pre-multiplied space, so `transparent` really means transparent black. So, specifying a `stop-color` with the value `transparent` is equivalent to specifying a `stop-color` with the value `black` and a [stop-opacity](Web-SVG-Reference-Attribute-stop-opacity--5631e719b3.md) with the value `0`.

> [!NOTE]
> As a presentation attribute, `stop-color` also has a CSS property counterpart: [stop-color](../web-css/Web-CSS-Reference-Properties-stop-color--d16b258e21.md). When both are specified, the CSS property takes priority.

You can use this attribute with the following SVG elements:

- [stop](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/stop)

## Usage notes

<table class="properties">
  <tbody>
    <tr>
      <th scope="row">Value</th>
      <td>
        [&lt;color&gt;](../web-css/Web-CSS-Reference-Values-color_value--d48afe8bad.md)
      </td>
    </tr>
    <tr>
      <th scope="row">Default value</th>
      <td><code>black</code></td>
    </tr>
    <tr>
      <th scope="row">Animatable</th>
      <td>Yes</td>
    </tr>
  </tbody>
</table>

- [`<color>`](Web-SVG-Guides-Content_type--09af16a30a.md)
  - : This value indicates a color value.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/stop-color)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/stop-color)

## See also

- CSS [stop-color](../web-css/Web-CSS-Reference-Properties-stop-color--d16b258e21.md) property
- [stop-opacity](Web-SVG-Reference-Attribute-stop-opacity--5631e719b3.md)
