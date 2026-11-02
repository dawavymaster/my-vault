---
title: MDN — clip-path
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/clip-path
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: cc3e142cd41a3bf6b44eca401efaac793519693f4d654508ed2bc63f9c3c9971
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 182
---

# MDN — clip-path

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Introduction to CSS clipping](../web-css/Web-CSS-Guides-Masking-Clipping--121feb673d.md) · [`clip-path` CSS property](../web-css/Web-CSS-Reference-Properties-clip-path--9a10446fa0.md) · [`<basic-shape>` CSS type](../web-css/Web-CSS-Reference-Values-basic-shape--66ab761de4.md) · [`<url>` CSS type](../web-css/Web-CSS-Reference-Values-url_value--400b4d5840.md) · [<a>](Web-SVG-Reference-Element-a--808a2fe716.md) · [<circle>](Web-SVG-Reference-Element-circle--f7e216ea62.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/clip-path) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/svg/reference/attribute/clip-path/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/svg/reference/attribute/clip-path/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `svg-attribute`
- browser-compat: `svg.global_attributes.clip-path`

## Reference text

The **`clip-path`** presentation attribute defines or associates a clipping path with the element it is related to.

> [!NOTE]
> As a presentation attribute, `clip-path` also has a CSS property counterpart: [clip-path](../web-css/Web-CSS-Reference-Properties-clip-path--9a10446fa0.md). When both are specified, the CSS property takes priority.

You can use this attribute with the following SVG elements:

- [a](Web-SVG-Reference-Element-a--808a2fe716.md)
- [circle](Web-SVG-Reference-Element-circle--f7e216ea62.md)
- [clipPath](Web-SVG-Reference-Element-clipPath--cae613e8c3.md)
- [ellipse](Web-SVG-Reference-Element-ellipse--bc63be7a7a.md)
- [g](Web-SVG-Reference-Element-g--49134b8073.md)
- [image](Web-SVG-Reference-Element-image--eaee3ac2cb.md)
- [line](Web-SVG-Reference-Element-line--47945d4044.md)
- [marker](Web-SVG-Reference-Element-marker--2d57f05807.md)
- [mask](Web-SVG-Reference-Element-mask--c937f72503.md)
- [path](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/path)
- [pattern](Web-SVG-Reference-Element-pattern--5e0d223c5b.md)
- [polygon](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/polygon)
- [polyline](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/polyline)
- [rect](Web-SVG-Reference-Element-rect--d2d983ef69.md)
- [svg](Web-SVG-Reference-Element-svg--60b6fdde87.md)
- [symbol](Web-SVG-Reference-Element-symbol--144acb750d.md)
- [text](Web-SVG-Reference-Element-text--d3ea856586.md)
- [use](Web-SVG-Reference-Element-use--b16e1da4ab.md)

## Example

```css hidden
html,
body,
svg {
  height: 100%;
}
```

```html
<svg viewBox="0 0 20 20" xmlns="http://www.w3.org/2000/svg">
  <clipPath id="myClip" clipPathUnits="objectBoundingBox">
    <circle cx=".5" cy=".5" r=".5" />
  </clipPath>

  <!-- Top-left: Apply a custom defined clipping path -->
  <rect
    x="1"
    y="1"
    width="8"
    height="8"
    stroke="green"
    clip-path="url(#myClip)" />

  <!-- Top-right: Apply a CSS basic shape on a fill-box
       geometry. This is the same as having a custom clipping
       path with a clipPathUnits set to objectBoundingBox -->
  <rect
    x="11"
    y="1"
    width="8"
    height="8"
    stroke="green"
    clip-path="circle() fill-box" />

  <!-- Bottom-left -->
  <rect
    x="1"
    y="11"
    width="8"
    height="8"
    stroke="green"
    clip-path="circle() stroke-box" />

  <!-- Bottom-right: Apply a CSS basic shape on a view-box
       geometry. This is the same as having a custom clipping
       path with a clipPathUnits set to userSpaceOnUse -->
  <rect
    x="11"
    y="11"
    width="8"
    height="8"
    stroke="green"
    clip-path="circle() view-box" />
</svg>
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/clip-path)

## Usage notes

<table class="properties">
  <tbody>
    <tr>
      <th scope="row">Value</th>
      <td>
        [&lt;url&gt;](../web-css/Web-CSS-Reference-Values-url_value--400b4d5840.md) | [ [basic-shape](../web-css/Web-CSS-Reference-Values-basic-shape--66ab761de4.md) ||
        <code>&#x3C;geometry-box></code> ] | <code>none</code>
      </td>
    </tr>
    <tr>
      <th scope="row">Default value</th>
      <td><code>none</code></td>
    </tr>
    <tr>
      <th scope="row">Animatable</th>
      <td>Yes</td>
    </tr>
  </tbody>
</table>

- \<geometry-box>
  - : An extra information to tell how a [basic-shape](../web-css/Web-CSS-Reference-Values-basic-shape--66ab761de4.md) is applied to an element: `fill-box` indicates to use the object bounding box; `stroke-box` indicates to use the object bounding box extended with the stroke; `view-box` indicates to use the nearest SVG viewport as the reference box.

> [!NOTE]
> For more details on the clip-path syntax, see the CSS property [clip-path](../web-css/Web-CSS-Reference-Properties-clip-path--9a10446fa0.md) reference page.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/clip-path)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/clip-path)

## See also

- CSS [clip-path](../web-css/Web-CSS-Reference-Properties-clip-path--9a10446fa0.md) property
- [Introduction to CSS clipping](../web-css/Web-CSS-Guides-Masking-Clipping--121feb673d.md)
