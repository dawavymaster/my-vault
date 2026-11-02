---
title: MDN — opacity
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/opacity
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: de2d3b45afec6d9669381f706ca186cfb28aedb123351f93d0496c013bd6259d
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 219
---

# MDN — opacity

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [`<number>` CSS type](../web-css/Web-CSS-Reference-Values-number--b3ba697ee0.md) · [fill-opacity](Web-SVG-Reference-Attribute-fill-opacity--f91c9ed280.md) · [stop-opacity](Web-SVG-Reference-Attribute-stop-opacity--5631e719b3.md) · [stroke-opacity](Web-SVG-Reference-Attribute-stroke-opacity--abaa601bdc.md) · [<a>](Web-SVG-Reference-Element-a--808a2fe716.md) · [<circle>](Web-SVG-Reference-Element-circle--f7e216ea62.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/opacity) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/svg/reference/attribute/opacity/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/svg/reference/attribute/opacity/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `svg-attribute`
- browser-compat: `svg.global_attributes.opacity`

## Reference text

The **`opacity`** attribute specifies the transparency of an object or of a group of objects, that is, the degree to which the background behind the element is overlaid.

> [!NOTE]
> As a presentation attribute, `opacity` also has a CSS property counterpart: [opacity](https://developer.mozilla.org/en-US/docs/Web/CSS/opacity). When both are specified, the CSS property takes priority.

You can use this attribute with the following SVG elements:

- [a](Web-SVG-Reference-Element-a--808a2fe716.md)
- [circle](Web-SVG-Reference-Element-circle--f7e216ea62.md)
- [ellipse](Web-SVG-Reference-Element-ellipse--bc63be7a7a.md)
- [foreignObject](Web-SVG-Reference-Element-foreignObject--fac76a5834.md)
- [g](Web-SVG-Reference-Element-g--49134b8073.md)
- [image](Web-SVG-Reference-Element-image--eaee3ac2cb.md)
- [line](Web-SVG-Reference-Element-line--47945d4044.md)
- [marker](Web-SVG-Reference-Element-marker--2d57f05807.md)
- [path](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/path)
- [polygon](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/polygon)
- [polyline](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/polyline)
- [rect](Web-SVG-Reference-Element-rect--d2d983ef69.md)
- [svg](Web-SVG-Reference-Element-svg--60b6fdde87.md)
- [switch](Web-SVG-Reference-Element-switch--8e8b2f5916.md)
- [symbol](Web-SVG-Reference-Element-symbol--144acb750d.md)
- [text](Web-SVG-Reference-Element-text--d3ea856586.md)
- [textPath](Web-SVG-Reference-Element-textPath--757425084c.md)
- [tspan](Web-SVG-Reference-Element-tspan--798788b2ac.md)
- [use](Web-SVG-Reference-Element-use--b16e1da4ab.md)

Unlike [fill-opacity](Web-SVG-Reference-Attribute-fill-opacity--f91c9ed280.md), [stroke-opacity](Web-SVG-Reference-Attribute-stroke-opacity--abaa601bdc.md), and [stop-opacity](Web-SVG-Reference-Attribute-stop-opacity--5631e719b3.md), which are applied to individual operations and are rendered _when_ the element is rendered, `opacity` is applied to whole objects or groups, and is more like a post-processing operation on the rendered image of the object or group. Therefore, when you have both `opacity` and the other opacity attributes in the same area, they will be overlaid on top of each other and cause the opacity to be multiplied.

## Example

```css hidden
html,
body,
svg {
  height: 100%;
}
```

```html
<svg viewBox="0 0 200 100" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <linearGradient id="gradient" x1="0%" y1="0%" x2="0" y2="100%">
      <stop offset="0%" stop-color="skyblue" />
      <stop offset="100%" stop-color="seagreen" />
    </linearGradient>
  </defs>
  <rect x="0" y="0" width="100%" height="100%" fill="url(#gradient)" />
  <circle cx="50" cy="50" r="40" fill="black" />
  <circle cx="150" cy="50" r="40" fill="black" opacity="0.3" />
</svg>
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/opacity)

## Usage notes

<table class="properties">
  <tbody>
    <tr>
      <th scope="row">Default value</th>
      <td><code>1</code></td>
    </tr>
    <tr>
      <th scope="row">Value</th>
      <td><code>&#x3C;alpha-value></code></td>
    </tr>
    <tr>
      <th scope="row">Animatable</th>
      <td>Yes</td>
    </tr>
  </tbody>
</table>

- `<alpha-value>`
  - : The uniform opacity setting to be applied across an entire object, as a [number](../web-css/Web-CSS-Reference-Values-number--b3ba697ee0.md). Any values outside the range 0.0 (fully transparent) to 1.0 (fully opaque) will be clamped to this range.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/opacity)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/opacity)

## See also

- CSS [opacity](https://developer.mozilla.org/en-US/docs/Web/CSS/opacity) property
- [fill-opacity](Web-SVG-Reference-Attribute-fill-opacity--f91c9ed280.md)
- [stop-opacity](Web-SVG-Reference-Attribute-stop-opacity--5631e719b3.md)
- [stroke-opacity](Web-SVG-Reference-Attribute-stroke-opacity--abaa601bdc.md)
