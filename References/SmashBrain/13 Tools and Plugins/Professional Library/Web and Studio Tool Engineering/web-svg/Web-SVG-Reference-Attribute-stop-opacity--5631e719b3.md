---
title: MDN — stop-opacity
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/stop-opacity
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 3b4ad63b638528b5356ba718dc22da68f7fb8180b48c31f961aa5984b1781d34
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 173
---

# MDN — stop-opacity

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [`stop-opacity` CSS property](../web-css/Web-CSS-Reference-Properties-stop-opacity--16f5da1a6e.md) · [`<number>` CSS type](../web-css/Web-CSS-Reference-Values-number--b3ba697ee0.md) · [`<percentage>` CSS type](../web-css/Web-CSS-Reference-Values-percentage--0da59b43b6.md) · [Content type](Web-SVG-Guides-Content_type--09af16a30a.md) · [fill-opacity](Web-SVG-Reference-Attribute-fill-opacity--f91c9ed280.md) · [opacity](Web-SVG-Reference-Attribute-opacity--822809cfc7.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/stop-opacity) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/svg/reference/attribute/stop-opacity/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/svg/reference/attribute/stop-opacity/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `svg-attribute`
- browser-compat: `svg.global_attributes.stop-opacity`

## Reference text

The **`stop-opacity`** attribute defines the opacity of a given color gradient stop.

The opacity value used for the gradient calculation is the product of the value of `stop-opacity` and the opacity of the value of the [stop-color](Web-SVG-Reference-Attribute-stop-color--d73ecf37c8.md) attribute. For `stop-color` values that don't include explicit opacity information, the opacity is treated as `1`.

> [!NOTE]
> As a presentation attribute, `stop-opacity` also has a CSS property counterpart: [stop-opacity](../web-css/Web-CSS-Reference-Properties-stop-opacity--16f5da1a6e.md). When both are specified, the CSS property takes priority.

You can use this attribute with the following SVG elements:

- [stop](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/stop)

## Usage notes

<table class="properties">
  <tbody>
    <tr>
      <th scope="row">Value</th>
      <td>
        <code
          ><a href="Web-SVG-Guides-Content_type--09af16a30a.md"
            >&#x3C;opacity-value></a
          ></code
        >
      </td>
    </tr>
    <tr>
      <th scope="row">Default value</th>
      <td><code>1</code></td>
    </tr>
    <tr>
      <th scope="row">Animatable</th>
      <td>Yes</td>
    </tr>
  </tbody>
</table>

- `<opacity-value>`
  - : This value is either a [number](../web-css/Web-CSS-Reference-Values-number--b3ba697ee0.md) between `0` and `1` or a [percentage](../web-css/Web-CSS-Reference-Values-percentage--0da59b43b6.md) value specifying the opacity of the color gradient stop.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/stop-opacity)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/stop-opacity)

## See also

- CSS [stop-opacity](../web-css/Web-CSS-Reference-Properties-stop-opacity--16f5da1a6e.md) property
- [stop-color](Web-SVG-Reference-Attribute-stop-color--d73ecf37c8.md)
- [opacity](Web-SVG-Reference-Attribute-opacity--822809cfc7.md)
- [fill-opacity](Web-SVG-Reference-Attribute-fill-opacity--f91c9ed280.md)
- [stroke-opacity](Web-SVG-Reference-Attribute-stroke-opacity--abaa601bdc.md)
