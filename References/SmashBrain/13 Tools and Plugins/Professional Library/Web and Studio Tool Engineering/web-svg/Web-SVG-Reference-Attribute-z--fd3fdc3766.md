---
title: MDN — z
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/z
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: e571c56fe773f29c3580e14b691aaa5d167b33b5463e8ecf6ca33600f54ebaa8
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 203
---

# MDN — z

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [`<number>` CSS type](../web-css/Web-CSS-Reference-Values-number--b3ba697ee0.md) · [primitiveUnits](Web-SVG-Reference-Attribute-primitiveUnits--5a93a0ad8c.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/z) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/svg/reference/attribute/z/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/svg/reference/attribute/z/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `svg-attribute`
- spec-urls: `['https://drafts.csswg.org/filter-effects-1/#element-attrdef-fepointlight-z', 'https://drafts.csswg.org/filter-effects-1/#element-attrdef-fespotlight-z']`

## Reference text

The **`z`** attribute defines the location along the z-axis for a light source in the coordinate system established by the [primitiveUnits](Web-SVG-Reference-Attribute-primitiveUnits--5a93a0ad8c.md) attribute on the [filter](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/filter) element, assuming that, in the initial coordinate system, the positive z-axis comes out towards the person viewing the content and assuming that one unit along the z-axis equals one unit in x and y.

## Elements

You can use this attribute with the SVG elements described in the sections below.

### `<fePointLight>`

For [fePointLight](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/fePointLight), `z` defines the location along the z-axis for the light source in the coordinate system established by the [primitiveUnits](Web-SVG-Reference-Attribute-primitiveUnits--5a93a0ad8c.md) attribute on the [filter](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/filter) element.

<table class="properties">
  <tbody>
    <tr>
      <th scope="row">Value</th>
      <td>[number](../web-css/Web-CSS-Reference-Values-number--b3ba697ee0.md)</td>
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

### `<feSpotLight>`

For [feSpotLight](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/feSpotLight), `z` defines the location along the z-axis for the light source in the coordinate system established by the [primitiveUnits](Web-SVG-Reference-Attribute-primitiveUnits--5a93a0ad8c.md) attribute on the [filter](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/filter) element.

<table class="properties">
  <tbody>
    <tr>
      <th scope="row">Value</th>
      <td>[number](../web-css/Web-CSS-Reference-Values-number--b3ba697ee0.md)</td>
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

## Examples

```css hidden
html,
body,
svg {
  height: 100%;
}
```

```html
<svg viewBox="0 0 420 200" xmlns="http://www.w3.org/2000/svg">
  <filter id="diffuseLighting1" x="0" y="0" width="100%" height="100%">
    <feDiffuseLighting in="SourceGraphic">
      <fePointLight x="60" y="60" z="10" />
    </feDiffuseLighting>
  </filter>
  <filter id="diffuseLighting2" x="0" y="0" width="100%" height="100%">
    <feDiffuseLighting in="SourceGraphic">
      <fePointLight x="340" y="60" z="50" />
    </feDiffuseLighting>
  </filter>

  <rect x="0" y="0" width="200" height="200" filter="url(#diffuseLighting1)" />
  <rect
    x="200"
    y="0"
    width="200"
    height="200"
    filter="url(#diffuseLighting2)" />
</svg>
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/z)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/z)
