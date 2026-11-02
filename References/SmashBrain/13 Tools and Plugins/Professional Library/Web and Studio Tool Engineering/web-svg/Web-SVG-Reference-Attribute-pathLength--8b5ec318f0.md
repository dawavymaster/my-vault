---
title: MDN — pathLength
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/pathLength
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 45968c1439b1fc8c28560befb98e5fc8203c948d96b78afb7e2e7de28bb2de7f
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 618
---

# MDN — pathLength

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [`path-length` CSS property](../web-css/Web-CSS-Reference-Properties-path-length--796f6ef227.md) · [Content type](Web-SVG-Guides-Content_type--09af16a30a.md) · [stroke-dasharray](Web-SVG-Reference-Attribute-stroke-dasharray--a127c2df55.md) · [<circle>](Web-SVG-Reference-Element-circle--f7e216ea62.md) · [<ellipse>](Web-SVG-Reference-Element-ellipse--bc63be7a7a.md) · [<line>](Web-SVG-Reference-Element-line--47945d4044.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/pathLength) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/svg/reference/attribute/pathlength/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/svg/reference/attribute/pathlength/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `svg-attribute`
- spec-urls: `https://w3c.github.io/svgwg/svg2-draft/paths.html#PathLengthAttribute`

## Reference text

The **`pathLength`** attribute lets authors specify a total length for the path, in user units. This value is then used to calibrate the browser's distance calculations with those of the author, by scaling all distance computations using the ratio `pathLength` / (_computed value of path length_).

This can affect the actual rendered lengths of paths; including text paths, animation paths, and various stroke operations. Basically, all computations that require the length of the path. [stroke-dasharray](Web-SVG-Reference-Attribute-stroke-dasharray--a127c2df55.md), for example, will assume the start of the path being 0 and the end point the value defined in the `pathLength` attribute.

You can use this attribute with the following SVG elements:

- [circle](Web-SVG-Reference-Element-circle--f7e216ea62.md)
- [ellipse](Web-SVG-Reference-Element-ellipse--bc63be7a7a.md)
- [line](Web-SVG-Reference-Element-line--47945d4044.md)
- [path](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/path)
- [polygon](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/polygon)
- [polyline](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/polyline)
- [rect](Web-SVG-Reference-Element-rect--d2d983ef69.md)

> [!NOTE]
> The `pathLength` attribute also has a CSS property counterpart: [`path-length`](../web-css/Web-CSS-Reference-Properties-path-length--796f6ef227.md). When both are specified, the CSS property takes priority.

## Example

```css hidden
html,
body,
svg {
  height: 100%;
}
```

```html
<svg viewBox="0 0 100 60" xmlns="http://www.w3.org/2000/svg">
  <style>
    path {
      fill: none;
      stroke: black;
      stroke-width: 2;
      stroke-dasharray: 10;
    }
  </style>

  <!-- No pathLength, the real length of the path is used. In that case, 100 user units -->
  <path d="M 0,10 h100" />

  <!-- compute everything like if the path length was 90 user units long -->
  <path d="M 0,20 h100" pathLength="90" />

  <!-- compute everything like if the path length was 50 user units long -->
  <path d="M 0,30 h100" pathLength="50" />

  <!-- compute everything like if the path length was 30 user units long -->
  <path d="M 0,40 h100" pathLength="30" />

  <!-- compute everything like if the path length was 10 user units long -->
  <path d="M 0,50 h100" pathLength="10" />
</svg>
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/pathLength)

## circle

For [circle](Web-SVG-Reference-Element-circle--f7e216ea62.md), `pathLength` lets authors specify a total length for the circle, in user units.

<table class="properties">
  <tbody>
    <tr>
      <th scope="row">Value</th>
      <td>
        <strong
          ><a href="Web-SVG-Guides-Content_type--09af16a30a.md">&#x3C;number></a></strong
        >
      </td>
    </tr>
    <tr>
      <th scope="row">Default value</th>
      <td><em>none</em></td>
    </tr>
    <tr>
      <th scope="row">Animatable</th>
      <td>Yes</td>
    </tr>
  </tbody>
</table>

## ellipse

For [ellipse](Web-SVG-Reference-Element-ellipse--bc63be7a7a.md), `pathLength` lets authors specify a total length for the ellipse, in user units.

<table class="properties">
  <tbody>
    <tr>
      <th scope="row">Value</th>
      <td>
        <strong
          ><a href="Web-SVG-Guides-Content_type--09af16a30a.md">&#x3C;number></a></strong
        >
      </td>
    </tr>
    <tr>
      <th scope="row">Default value</th>
      <td><em>none</em></td>
    </tr>
    <tr>
      <th scope="row">Animatable</th>
      <td>Yes</td>
    </tr>
  </tbody>
</table>

## line

For [line](Web-SVG-Reference-Element-line--47945d4044.md), `pathLength` lets authors specify a total length for the line, in user units.

<table class="properties">
  <tbody>
    <tr>
      <th scope="row">Value</th>
      <td>
        <strong
          ><a href="Web-SVG-Guides-Content_type--09af16a30a.md">&#x3C;number></a></strong
        >
      </td>
    </tr>
    <tr>
      <th scope="row">Default value</th>
      <td><em>none</em></td>
    </tr>
    <tr>
      <th scope="row">Animatable</th>
      <td>Yes</td>
    </tr>
  </tbody>
</table>

## path

For [path](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/path), `pathLength` lets authors specify a total length for the path, in user units.

<table class="properties">
  <tbody>
    <tr>
      <th scope="row">Value</th>
      <td>
        <strong
          ><a href="Web-SVG-Guides-Content_type--09af16a30a.md">&#x3C;number></a></strong
        >
      </td>
    </tr>
    <tr>
      <th scope="row">Default value</th>
      <td><em>none</em></td>
    </tr>
    <tr>
      <th scope="row">Animatable</th>
      <td>Yes</td>
    </tr>
  </tbody>
</table>

## polygon

For [polygon](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/polygon), `pathLength` lets authors specify a total length for the shape, in user units.

<table class="properties">
  <tbody>
    <tr>
      <th scope="row">Value</th>
      <td>
        <strong
          ><a href="Web-SVG-Guides-Content_type--09af16a30a.md">&#x3C;number></a></strong
        >
      </td>
    </tr>
    <tr>
      <th scope="row">Default value</th>
      <td><em>none</em></td>
    </tr>
    <tr>
      <th scope="row">Animatable</th>
      <td>Yes</td>
    </tr>
  </tbody>
</table>

## polyline

For [polyline](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/polyline), `pathLength` lets authors specify a total length for the shape, in user units.

<table class="properties">
  <tbody>
    <tr>
      <th scope="row">Value</th>
      <td>
        <strong
          ><a href="Web-SVG-Guides-Content_type--09af16a30a.md">&#x3C;number></a></strong
        >
      </td>
    </tr>
    <tr>
      <th scope="row">Default value</th>
      <td><em>none</em></td>
    </tr>
    <tr>
      <th scope="row">Animatable</th>
      <td>Yes</td>
    </tr>
  </tbody>
</table>

## rect

For [rect](Web-SVG-Reference-Element-rect--d2d983ef69.md), `pathLength` lets authors specify a total length for the rectangle, in user units.

<table class="properties">
  <tbody>
    <tr>
      <th scope="row">Value</th>
      <td>
        <strong
          ><a href="Web-SVG-Guides-Content_type--09af16a30a.md">&#x3C;number></a></strong
        >
      </td>
    </tr>
    <tr>
      <th scope="row">Default value</th>
      <td><em>none</em></td>
    </tr>
    <tr>
      <th scope="row">Animatable</th>
      <td>Yes</td>
    </tr>
  </tbody>
</table>

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/pathLength)

## See also

- CSS [path-length](../web-css/Web-CSS-Reference-Properties-path-length--796f6ef227.md) property
