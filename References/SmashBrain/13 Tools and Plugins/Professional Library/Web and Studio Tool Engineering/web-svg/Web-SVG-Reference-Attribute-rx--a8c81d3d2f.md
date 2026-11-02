---
title: MDN — rx
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/rx
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 853169a46282661321259eb90b6e1eeeddd698190bba9fac50436a937b6b2650
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 370
---

# MDN — rx

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [`rx` CSS property](../web-css/Web-CSS-Reference-Properties-rx--182fe333f5.md) · [Content type](Web-SVG-Guides-Content_type--09af16a30a.md) · [ry](Web-SVG-Reference-Attribute-ry--52c8a3e634.md) · [<ellipse>](Web-SVG-Reference-Element-ellipse--bc63be7a7a.md) · [<rect>](Web-SVG-Reference-Element-rect--d2d983ef69.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/rx) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/svg/reference/attribute/rx/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/svg/reference/attribute/rx/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `svg-attribute`
- spec-urls: `https://w3c.github.io/svgwg/svg2-draft/geometry.html#RX`

## Reference text

The **`rx`** attribute defines a radius on the x-axis.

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
  <ellipse cx="50" cy="50" rx="0" ry="25" />
  <ellipse cx="150" cy="50" rx="25" ry="25" />
  <ellipse cx="250" cy="50" rx="50" ry="25" />

  <rect x="20" y="120" width="60" height="60" rx="0" ry="15" />
  <rect x="120" y="120" width="60" height="60" rx="15" ry="15" />
  <rect x="220" y="120" width="60" height="60" rx="150" ry="15" />
</svg>
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/rx)

## ellipse

For [ellipse](Web-SVG-Reference-Element-ellipse--bc63be7a7a.md), `rx` defines the x-radius of the shape. With a value lower or equal to zero the ellipse won't be drawn at all.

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
> The x-radius of the `<ellipse>` can also be defined with the [rx](../web-css/Web-CSS-Reference-Properties-rx--182fe333f5.md) _geometry property_. If set in CSS, the `rx` property value overrides the `rx` attribute value.

## rect

For [rect](Web-SVG-Reference-Element-rect--d2d983ef69.md), `rx` defines the x-axis radius of the ellipse used to round off the corners of the rectangle.

The way the value of the `rx` attribute is interpreted depend on both the [ry](Web-SVG-Reference-Attribute-ry--52c8a3e634.md) attribute and the width of the rectangle:

- If a properly specified value is provided for `rx` but not for [ry](Web-SVG-Reference-Attribute-ry--52c8a3e634.md) (or the opposite), then the browser will consider the missing value equal to the defined one.
- If neither `rx` nor [ry](Web-SVG-Reference-Attribute-ry--52c8a3e634.md) has a properly specified value, then the browser will draw a rectangle with square corners.
- If `rx` is greater than half of the width of the rectangle, then the browser will consider the value for `rx` as half of the width of the rectangle.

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
> The horizontal curve of the corners of the `<rect>` can also be defined with the [rx](../web-css/Web-CSS-Reference-Properties-rx--182fe333f5.md) _geometry property_. If set in CSS, the `rx` property value overrides the `rx` attribute value.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/rx)

## See also

- CSS [rx](../web-css/Web-CSS-Reference-Properties-rx--182fe333f5.md) property
