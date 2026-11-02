---
title: MDN — cx
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/cx
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 0a76be3c791e015ef6d97c7ad9d8cf871f4a11b19267a0276e204bb40c7052bb
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 284
---

# MDN — cx

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [`cx` CSS property](../web-css/Web-CSS-Reference-Properties-cx--e1fdf4c767.md) · [`cy` CSS property](../web-css/Web-CSS-Reference-Properties-cy--58d58ed69e.md) · [`height` CSS property](../web-css/Web-CSS-Reference-Properties-height--40f535d07f.md) · [`r` CSS property](../web-css/Web-CSS-Reference-Properties-r--4544ff017e.md) · [`rx` CSS property](../web-css/Web-CSS-Reference-Properties-rx--182fe333f5.md) · [`ry` CSS property](../web-css/Web-CSS-Reference-Properties-ry--20b84b7394.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/cx) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/svg/reference/attribute/cx/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/svg/reference/attribute/cx/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `svg-attribute`
- browser-compat: `['svg.elements.circle.cx', 'svg.elements.ellipse.cx', 'svg.elements.radialGradient.cx']`

## Reference text

The **`cx`** attribute defines the x-axis coordinate of a center point.

You can use this attribute with the following SVG elements:

- [circle](Web-SVG-Reference-Element-circle--f7e216ea62.md)
- [ellipse](Web-SVG-Reference-Element-ellipse--bc63be7a7a.md)
- [radialGradient](Web-SVG-Reference-Element-radialGradient--e446ede516.md)

> [!NOTE]
> As a _geometry property_, [cx](../web-css/Web-CSS-Reference-Properties-cx--e1fdf4c767.md) can also be used as CSS property for `<circle>` and `<ellipse>`.

## Example

```css hidden
html,
body,
svg {
  height: 100%;
}
```

```html
<svg viewBox="0 0 300 100" xmlns="http://www.w3.org/2000/svg">
  <radialGradient cx="25%" id="myGradient">
    <stop offset="0" stop-color="white" />
    <stop offset="100%" stop-color="black" />
  </radialGradient>

  <circle cx="50" cy="50" r="45" />
  <ellipse cx="150" cy="50" rx="45" ry="25" />
  <rect x="205" y="5" width="90" height="90" fill="url(#myGradient)" />
</svg>
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/cx)

## circle

For [circle](Web-SVG-Reference-Element-circle--f7e216ea62.md), `cx` defines the x-axis coordinate of the center of the shape.

<table class="properties">
  <tbody>
    <tr>
      <th scope="row">Value</th>
      <td>[length-percentage](https://developer.mozilla.org/en-US/docs/Web/CSS/length-percentage)</td>
    </tr>
    <tr>
      <th scope="row">Default value</th>
      <td><code>0</code></td>
    </tr>
    <tr>
      <th scope="row">Animatable</th>
      <td>Yes</td>
    </tr>
  </tbody>
</table>

> [!NOTE]
> The x-axis coordinate of the center of the `<circle>` can also be defined with the [cx](../web-css/Web-CSS-Reference-Properties-cx--e1fdf4c767.md) _geometry property_. If set in CSS, the `cx` property value overrides the `cx` attribute value.

## ellipse

For [ellipse](Web-SVG-Reference-Element-ellipse--bc63be7a7a.md), `cx` defines the x-axis coordinate of the center of the shape.

<table class="properties">
  <tbody>
    <tr>
      <th scope="row">Value</th>
      <td>[length-percentage](https://developer.mozilla.org/en-US/docs/Web/CSS/length-percentage)</td>
    </tr>
    <tr>
      <th scope="row">Default value</th>
      <td><code>0</code></td>
    </tr>
    <tr>
      <th scope="row">Animatable</th>
      <td>Yes</td>
    </tr>
  </tbody>
</table>

> [!NOTE]
> The x-axis coordinate of the center of the `<ellipse>` can also be defined with the [cx](../web-css/Web-CSS-Reference-Properties-cx--e1fdf4c767.md) _geometry property_. If set in CSS, the `cx` property value overrides the `cx` attribute value.

## radialGradient

For [radialGradient](Web-SVG-Reference-Element-radialGradient--e446ede516.md), `cx` defines the x-axis coordinate of the end circle for the radial gradient.

<table class="properties">
  <tbody>
    <tr>
      <th scope="row">Value</th>
      <td>
        <strong><a href="Web-SVG-Guides-Content_type--09af16a30a.md">&#x3C;length></a></strong>
      </td>
    </tr>
    <tr>
      <th scope="row">Default value</th>
      <td><code>50%</code></td>
    </tr>
    <tr>
      <th scope="row">Animatable</th>
      <td>Yes</td>
    </tr>
  </tbody>
</table>

### Example

```css hidden
html,
body,
svg {
  height: 100%;
}
```

```html
<svg viewBox="0 0 34 10" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <radialGradient cx="0" id="myGradient000">
      <stop offset="0%" stop-color="gold" />
      <stop offset="50%" stop-color="green" />
      <stop offset="100%" stop-color="white" />
    </radialGradient>

    <radialGradient cx="50%" id="myGradient050">
      <stop offset="0%" stop-color="gold" />
      <stop offset="50%" stop-color="green" />
      <stop offset="100%" stop-color="white" />
    </radialGradient>

    <radialGradient cx="100%" id="myGradient100">
      <stop offset="0%" stop-color="gold" />
      <stop offset="50%" stop-color="green" />
      <stop offset="100%" stop-color="white" />
    </radialGradient>
  </defs>

  <rect
    x="1"
    y="1"
    width="8"
    height="8"
    fill="url(#myGradient000)"
    stroke="black" />
  <rect
    x="13"
    y="1"
    width="8"
    height="8"
    fill="url(#myGradient050)"
    stroke="black" />
  <rect
    x="25"
    y="1"
    width="8"
    height="8"
    fill="url(#myGradient100)"
    stroke="black" />
</svg>
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/cx)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/cx)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/cx)

## See also

- [cy](Web-SVG-Reference-Attribute-cy--3c46bd0b95.md)
- [r](Web-SVG-Reference-Attribute-r--f81fe80790.md)
- [rx](Web-SVG-Reference-Attribute-rx--a8c81d3d2f.md)
- [ry](Web-SVG-Reference-Attribute-ry--52c8a3e634.md)
- Geometry properties: [cx](../web-css/Web-CSS-Reference-Properties-cx--e1fdf4c767.md), [cy](../web-css/Web-CSS-Reference-Properties-cy--58d58ed69e.md), [r](../web-css/Web-CSS-Reference-Properties-r--4544ff017e.md), [rx](../web-css/Web-CSS-Reference-Properties-rx--182fe333f5.md), [ry](../web-css/Web-CSS-Reference-Properties-ry--20b84b7394.md), [x](../web-css/Web-CSS-Reference-Properties-x--6a1601bb89.md), [y](../web-css/Web-CSS-Reference-Properties-y--9453ddcb17.md), [width](../web-css/Web-CSS-Reference-Properties-width--b5ceaed3be.md), [height](../web-css/Web-CSS-Reference-Properties-height--40f535d07f.md)
