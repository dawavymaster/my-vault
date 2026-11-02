---
title: MDN — patternUnits
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/patternUnits
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: f19cd0feb083c0c4fd35c8bd6ec150f4dbdf2d366a8a6e44777d0a087cd6b9ed
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 180
---

# MDN — patternUnits

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [height](Web-SVG-Reference-Attribute-height--6ea23a439b.md) · [viewBox](Web-SVG-Reference-Attribute-viewBox--287a30fbd3.md) · [width](Web-SVG-Reference-Attribute-width--839b83089b.md) · [x](Web-SVG-Reference-Attribute-x--a348685381.md) · [y](Web-SVG-Reference-Attribute-y--3af3269b37.md) · [<pattern>](Web-SVG-Reference-Element-pattern--5e0d223c5b.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/patternUnits) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/svg/reference/attribute/patternunits/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/svg/reference/attribute/patternunits/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `svg-attribute`
- browser-compat: `svg.elements.pattern.patternUnits`

## Reference text

The **`patternUnits`** attribute indicates which coordinate system to use for the geometry properties of the [pattern](Web-SVG-Reference-Element-pattern--5e0d223c5b.md) element.

You can use this attribute with the following SVG elements:

- [pattern](Web-SVG-Reference-Element-pattern--5e0d223c5b.md)

## Examples

```css hidden
html,
body,
svg {
  height: 100%;
}
```

```html
<svg viewBox="0 0 200 100" xmlns="http://www.w3.org/2000/svg">
  <!-- All geometry properties are relative to the current user space -->
  <pattern
    id="p1"
    x="12.5"
    y="12.5"
    width="25"
    height="25"
    patternUnits="userSpaceOnUse">
    <circle cx="10" cy="10" r="10" />
  </pattern>

  <!-- All geometry properties are relative to the target bounding box -->
  <pattern
    id="p2"
    x=".125"
    y=".125"
    width=".25"
    height=".25"
    patternUnits="objectBoundingBox">
    <circle cx="10" cy="10" r="10" />
  </pattern>

  <!-- Left square with user space tiles -->
  <rect x="10" y="10" width="80" height="80" fill="url(#p1)" />

  <!-- Right square with bounding box tiles -->
  <rect x="110" y="10" width="80" height="80" fill="url(#p2)" />
</svg>
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/patternUnits)

## Elements

You can use this attribute with the SVG elements described in the sections below.

### `<pattern>`

For [pattern](Web-SVG-Reference-Element-pattern--5e0d223c5b.md), `patternUnits` defines the coordinate system in use for the geometry properties ([x](Web-SVG-Reference-Attribute-x--a348685381.md), [y](Web-SVG-Reference-Attribute-y--3af3269b37.md), [width](Web-SVG-Reference-Attribute-width--839b83089b.md) and [height](Web-SVG-Reference-Attribute-height--6ea23a439b.md)) of the element.

<table class="properties">
  <tbody>
    <tr>
      <th scope="row">Value</th>
      <td><code>userSpaceOnUse</code> | <code>objectBoundingBox</code></td>
    </tr>
    <tr>
      <th scope="row">Default value</th>
      <td><code>objectBoundingBox</code></td>
    </tr>
    <tr>
      <th scope="row">Animatable</th>
      <td>Yes</td>
    </tr>
  </tbody>
</table>

- `userSpaceOnUse`
  - : This value indicates that all coordinates for the geometry properties refer to the user coordinate system as defined when the pattern was applied.
- `objectBoundingBox`
  - : This value indicates that all coordinates for the geometry properties represent fractions or percentages of the bounding box of the element to which the pattern is applied. A bounding box could be considered the same as if the content of the [pattern](Web-SVG-Reference-Element-pattern--5e0d223c5b.md) were bound to a `"0 0 1 1"` [viewBox](Web-SVG-Reference-Attribute-viewBox--287a30fbd3.md).

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/patternUnits)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/patternUnits)
