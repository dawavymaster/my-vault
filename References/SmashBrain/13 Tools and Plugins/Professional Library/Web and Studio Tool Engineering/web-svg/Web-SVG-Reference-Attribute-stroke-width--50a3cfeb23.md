---
title: MDN — stroke-width
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/stroke-width
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 60bc6d2513919b10fab825c07dac9d7f56a21167a092cc6c8f4323cb4a41d786
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 178
---

# MDN — stroke-width

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [`stroke-width` CSS property](../web-css/Web-CSS-Reference-Properties-stroke-width--f33b619d37.md) · [Content type](Web-SVG-Guides-Content_type--09af16a30a.md) · [viewBox](Web-SVG-Reference-Attribute-viewBox--287a30fbd3.md) · [<circle>](Web-SVG-Reference-Element-circle--f7e216ea62.md) · [<ellipse>](Web-SVG-Reference-Element-ellipse--bc63be7a7a.md) · [<g>](Web-SVG-Reference-Element-g--49134b8073.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/stroke-width) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/svg/reference/attribute/stroke-width/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/svg/reference/attribute/stroke-width/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `svg-attribute`
- browser-compat: `svg.global_attributes.stroke-width`

## Reference text

The **`stroke-width`** attribute is a presentation attribute defining the width of the stroke to be applied to the shape. It applies to any SVG shape or text-content element, but as an inherited property, it may be applied to elements such as [g](Web-SVG-Reference-Element-g--49134b8073.md) and still have the intended effect on descendant elements' strokes.

> [!NOTE]
> As a presentation attribute, `stroke-width` also has a CSS property counterpart: [stroke-width](../web-css/Web-CSS-Reference-Properties-stroke-width--f33b619d37.md). When both are specified, the CSS property takes priority.

You can use this attribute with the following SVG elements:

- [circle](Web-SVG-Reference-Element-circle--f7e216ea62.md)
- [ellipse](Web-SVG-Reference-Element-ellipse--bc63be7a7a.md)
- [line](Web-SVG-Reference-Element-line--47945d4044.md)
- [path](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/path)
- [polygon](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/polygon)
- [polyline](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/polyline)
- [rect](Web-SVG-Reference-Element-rect--d2d983ef69.md)
- [text](Web-SVG-Reference-Element-text--d3ea856586.md)
- [textPath](Web-SVG-Reference-Element-textPath--757425084c.md)
- [tspan](Web-SVG-Reference-Element-tspan--798788b2ac.md)

## Example

```css hidden
html,
body,
svg {
  height: 100%;
}
```

```html
<svg viewBox="0 0 30 10" xmlns="http://www.w3.org/2000/svg">
  <!-- Default stroke width: 1 -->
  <circle cx="5" cy="5" r="3" stroke="green" />

  <!-- Stroke width as a number -->
  <circle cx="15" cy="5" r="3" stroke="green" stroke-width="3" />

  <!-- Stroke width as a percentage -->
  <circle cx="25" cy="5" r="3" stroke="green" stroke-width="2%" />
</svg>
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/stroke-width)

## Usage notes

<table class="properties">
  <tbody>
    <tr>
      <th scope="row">Value</th>
      <td>
        <strong
          ><a href="Web-SVG-Guides-Content_type--09af16a30a.md"
            >&#x3C;length></a
          ></strong
        > |
        <strong
          ><a href="Web-SVG-Guides-Content_type--09af16a30a.md"
            >&#x3C;percentage></a
          ></strong
        >
      </td>
    </tr>
    <tr>
      <th scope="row">Default value</th>
      <td><code>1px</code></td>
    </tr>
    <tr>
      <th scope="row">Animatable</th>
      <td>Yes</td>
    </tr>
  </tbody>
</table>

> [!NOTE]
> A percentage value is always computed as a percentage of the normalized [viewBox](Web-SVG-Reference-Attribute-viewBox--287a30fbd3.md) diagonal length.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/stroke-width)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/stroke-width)

## See also

- CSS [stroke-width](../web-css/Web-CSS-Reference-Properties-stroke-width--f33b619d37.md) property
