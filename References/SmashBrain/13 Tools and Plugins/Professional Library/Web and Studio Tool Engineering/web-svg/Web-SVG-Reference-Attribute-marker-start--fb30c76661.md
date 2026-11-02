---
title: MDN — marker-start
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/marker-start
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 1e321390feca53ffc429995b1607338f1f11bc8b331449b3b5e9caaf79cb8dd7
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 239
---

# MDN — marker-start

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [`marker-start` CSS property](../web-css/Web-CSS-Reference-Properties-marker-start--fd20c1d2a9.md) · [d](Web-SVG-Reference-Attribute-d--44968ae390.md) · [marker-end](Web-SVG-Reference-Attribute-marker-end--f3dbb0185d.md) · [marker-mid](Web-SVG-Reference-Attribute-marker-mid--0d9ffbed6f.md) · [<circle>](Web-SVG-Reference-Element-circle--f7e216ea62.md) · [<ellipse>](Web-SVG-Reference-Element-ellipse--bc63be7a7a.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/marker-start) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/svg/reference/attribute/marker-start/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/svg/reference/attribute/marker-start/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `svg-attribute`
- browser-compat: `svg.global_attributes.marker-start`

## Reference text

The **`marker-start`** attribute defines the arrowhead or polymarker that will be drawn at the first vertex of the given [shape](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element#shape_elements).

For all shape elements, except [polyline](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/polyline) and [path](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/path), the last vertex is the same as the first vertex. In this case, if the value of `marker-start` and [marker-end](Web-SVG-Reference-Attribute-marker-end--f3dbb0185d.md) are both not `none`, then two markers will be rendered on that final vertex. For `<path>` elements, for each closed subpath, the last vertex is the same as the first vertex. `marker-start` is only rendered on the first vertex of the [path data](Web-SVG-Reference-Attribute-d--44968ae390.md).

> [!NOTE]
> As a presentation attribute, `marker-start` also has a CSS property counterpart: [marker-start](../web-css/Web-CSS-Reference-Properties-marker-start--fd20c1d2a9.md). When both are specified, the CSS property takes priority.

You can use this attribute with the following SVG elements:

- [circle](Web-SVG-Reference-Element-circle--f7e216ea62.md)
- [ellipse](Web-SVG-Reference-Element-ellipse--bc63be7a7a.md)
- [line](Web-SVG-Reference-Element-line--47945d4044.md)
- [path](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/path)
- [polygon](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/polygon)
- [polyline](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/polyline)
- [rect](Web-SVG-Reference-Element-rect--d2d983ef69.md)

## Example

```css hidden
html,
body,
svg {
  height: 100%;
}
```

```html
<svg viewBox="0 0 120 120" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <marker
      id="triangle"
      viewBox="0 0 10 10"
      refX="1"
      refY="5"
      markerUnits="strokeWidth"
      markerWidth="10"
      markerHeight="10"
      orient="auto">
      <path d="M 0 0 L 10 5 L 0 10 z" fill="red" />
    </marker>
  </defs>
  <polyline
    fill="none"
    stroke="black"
    points="20,100 40,60 70,80 100,20"
    marker-start="url(#triangle)" />
</svg>
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/marker-start)

## Usage notes

<table class="properties">
  <tbody>
    <tr>
      <th scope="row">Value</th>
      <td><code>none</code> | <code>&#x3C;marker-ref></code></td>
    </tr>
    <tr>
      <th scope="row">Default value</th>
      <td><code>none</code></td>
    </tr>
    <tr>
      <th scope="row">Animatable</th>
      <td>discrete</td>
    </tr>
  </tbody>
</table>

- `none`
  - : Indicates that no marker symbol shall be drawn at the first vertex.
- `<marker-ref>`
  - : This value is a reference to a [marker](Web-SVG-Reference-Element-marker--2d57f05807.md) element, which will be drawn at the first vertex. If the reference is not valid, then no marker will be drawn.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/marker-start)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/marker-start)

## See also

- [marker](Web-SVG-Reference-Element-marker--2d57f05807.md)
- [marker-end](Web-SVG-Reference-Attribute-marker-end--f3dbb0185d.md)
- [marker-mid](Web-SVG-Reference-Attribute-marker-mid--0d9ffbed6f.md)
- CSS [marker-start](../web-css/Web-CSS-Reference-Properties-marker-start--fd20c1d2a9.md) property
