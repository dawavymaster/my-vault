---
title: MDN — patternContentUnits
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/patternContentUnits
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 0afc2be8fdd33d76d4a8138949056e6509da27c7578255c8643f93ac507da8f9
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 197
---

# MDN — patternContentUnits

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [viewBox](Web-SVG-Reference-Attribute-viewBox--287a30fbd3.md) · [<pattern>](Web-SVG-Reference-Element-pattern--5e0d223c5b.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/patternContentUnits) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/svg/reference/attribute/patterncontentunits/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/svg/reference/attribute/patterncontentunits/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `svg-attribute`
- browser-compat: `svg.elements.pattern.patternContentUnits`

## Reference text

The **`patternContentUnits`** attribute indicates which coordinate system to use for the contents of the [pattern](Web-SVG-Reference-Element-pattern--5e0d223c5b.md) element.

> [!NOTE]
> That this attribute has no effect if attribute [viewBox](Web-SVG-Reference-Attribute-viewBox--287a30fbd3.md) is specified on the [pattern](Web-SVG-Reference-Element-pattern--5e0d223c5b.md) element.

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
  <!--
  A pattern tile that content coordinates and values are
  computed against the current coordinate user space.
  Note that the size of the tile is computed against
  the bounding box of the target element
  -->
  <pattern
    id="p1"
    width="20%"
    height="20%"
    patternContentUnits="userSpaceOnUse">
    <circle cx="10" cy="10" r="10" />
  </pattern>

  <!--
  A pattern tile that content coordinates and values are
  computed against the bounding box of the target element.
  Note that the size of the tile is also computed against
  the bounding box of the target element
  -->
  <pattern
    id="p2"
    width="20%"
    height="20%"
    patternContentUnits="objectBoundingBox">
    <circle cx=".1" cy=".1" r=".1" />
  </pattern>

  <!-- Left square with user space tiles -->
  <rect x="10" y="10" width="80" height="80" fill="url(#p1)" />

  <!-- Right square with bounding box tiles -->
  <rect x="110" y="10" width="80" height="80" fill="url(#p2)" />
</svg>
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/patternContentUnits)

## Elements

You can use this attribute with the SVG elements described in the sections below.

### `<pattern>`

For [pattern](Web-SVG-Reference-Element-pattern--5e0d223c5b.md), `patternContentUnits` defines the coordinate system in use for the content of the element.

<table class="properties">
  <tbody>
    <tr>
      <th scope="row">Value</th>
      <td><code>userSpaceOnUse</code> | <code>objectBoundingBox</code></td>
    </tr>
    <tr>
      <th scope="row">Default value</th>
      <td><code>userSpaceOnUse</code></td>
    </tr>
    <tr>
      <th scope="row">Animatable</th>
      <td>Yes</td>
    </tr>
  </tbody>
</table>

- `userSpaceOnUse`
  - : This value indicates that all coordinates inside the [pattern](Web-SVG-Reference-Element-pattern--5e0d223c5b.md) element refer to the user coordinate system as defined when the pattern tile was created.
- `objectBoundingBox`
  - : This value indicates that all coordinates inside the [pattern](Web-SVG-Reference-Element-pattern--5e0d223c5b.md) element are relative to the bounding box of the element the pattern is applied to. A bounding box could be considered the same as if the content of the [pattern](Web-SVG-Reference-Element-pattern--5e0d223c5b.md) were bound to a `"0 0 1 1"` [viewBox](Web-SVG-Reference-Attribute-viewBox--287a30fbd3.md) for a pattern tile of width and height of 100%.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/patternContentUnits)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/patternContentUnits)
