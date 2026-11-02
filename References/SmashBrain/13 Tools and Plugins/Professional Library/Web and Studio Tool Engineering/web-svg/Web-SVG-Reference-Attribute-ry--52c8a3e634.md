---
title: MDN — ry
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/ry
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: e65ecebdf20cf27e576b81c2b44e520367c71cff91e3de7c587c2631b18da4be
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 370
---

# MDN — ry

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [`ry` CSS property](../web-css/Web-CSS-Reference-Properties-ry--20b84b7394.md) · [Content type](Web-SVG-Guides-Content_type--09af16a30a.md) · [rx](Web-SVG-Reference-Attribute-rx--a8c81d3d2f.md) · [<ellipse>](Web-SVG-Reference-Element-ellipse--bc63be7a7a.md) · [<rect>](Web-SVG-Reference-Element-rect--d2d983ef69.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/ry) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/svg/reference/attribute/ry/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/svg/reference/attribute/ry/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `svg-attribute`
- spec-urls: `https://w3c.github.io/svgwg/svg2-draft/geometry.html#RY`

## Reference text

The **`ry`** attribute defines a radius on the y-axis.

You can use this attribute with the following SVG elements:

- [ellipse](Web-SVG-Reference-Element-ellipse--bc63be7a7a.md)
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
<svg viewBox="0 0 300 200" xmlns="http://www.w3.org/2000/svg">
  <ellipse cx="50" cy="50" ry="0" rx="25" />
  <ellipse cx="150" cy="50" ry="25" rx="25" />
  <ellipse cx="250" cy="50" ry="50" rx="25" />

  <rect x="20" y="120" width="60" height="60" ry="0" rx="15" />
  <rect x="120" y="120" width="60" height="60" ry="15" rx="15" />
  <rect x="220" y="120" width="60" height="60" ry="150" rx="15" />
</svg>
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/ry)

## ellipse

For [ellipse](Web-SVG-Reference-Element-ellipse--bc63be7a7a.md), `ry` defines the y-radius of the shape. With a value lower or equal to zero the ellipse won't be drawn at all.

<table class="properties">
  <tbody>
    <tr>
      <th scope="row">Value</th>
      <td>
        <strong
          ><a href="Web-SVG-Guides-Content_type--09af16a30a.md"
            >&#x3C;length></a
          ></strong
        >
        |
        <strong
          ><a href="Web-SVG-Guides-Content_type--09af16a30a.md"
            >&#x3C;percentage></a
          ></strong
        >
        | <code>auto</code>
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

> [!NOTE]
> The y-radius of the `<ellipse>` can also be defined with the [ry](../web-css/Web-CSS-Reference-Properties-ry--20b84b7394.md) _geometry property_. If set in CSS, the `ry` property value overrides the `ry` attribute value.

## rect

For [rect](Web-SVG-Reference-Element-rect--d2d983ef69.md), `ry` defines the y-axis radius of the ellipse used to round off the corners of the rectangle.

The way the value of the `ry` attribute is interpreted depend on both the [rx](Web-SVG-Reference-Attribute-rx--a8c81d3d2f.md) attribute and the width of the rectangle:

- If a properly specified value is provided for `ry` but not for [rx](Web-SVG-Reference-Attribute-rx--a8c81d3d2f.md) (or the opposite), then the browser will consider the missing value equal to the defined one.
- If neither `ry` nor [rx](Web-SVG-Reference-Attribute-rx--a8c81d3d2f.md) has a properly specified value, then the browser will draw a rectangle with square corners.
- If `ry` is greater than half of the width of the rectangle, then the browser will consider the value for `ry` as half of the width of the rectangle.

<table class="properties">
  <tbody>
    <tr>
      <th scope="row">Value</th>
      <td>
        <strong
          ><a href="Web-SVG-Guides-Content_type--09af16a30a.md"
            >&#x3C;length></a
          ></strong
        >
        |
        <strong
          ><a href="Web-SVG-Guides-Content_type--09af16a30a.md"
            >&#x3C;percentage></a
          ></strong
        >
        | <code>auto</code>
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

> [!NOTE]
> The vertical curve of the corners of the `<rect>` can also be defined with the [ry](../web-css/Web-CSS-Reference-Properties-ry--20b84b7394.md) _geometry property_. If set in CSS, the `ry` property value overrides the `ry` attribute value.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/ry)

## See also

- CSS [ry](../web-css/Web-CSS-Reference-Properties-ry--20b84b7394.md) property
