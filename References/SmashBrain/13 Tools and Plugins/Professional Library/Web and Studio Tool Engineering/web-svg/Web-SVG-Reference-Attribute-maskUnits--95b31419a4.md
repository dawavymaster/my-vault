---
title: MDN — maskUnits
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/maskUnits
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 5a5b065ddfb1544100dc1d49b80bb38e2162d7954f466e58743e180742b275c6
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 165
---

# MDN — maskUnits

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [height](Web-SVG-Reference-Attribute-height--6ea23a439b.md) · [viewBox](Web-SVG-Reference-Attribute-viewBox--287a30fbd3.md) · [width](Web-SVG-Reference-Attribute-width--839b83089b.md) · [x](Web-SVG-Reference-Attribute-x--a348685381.md) · [y](Web-SVG-Reference-Attribute-y--3af3269b37.md) · [<mask>](Web-SVG-Reference-Element-mask--c937f72503.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/maskUnits) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/svg/reference/attribute/maskunits/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/svg/reference/attribute/maskunits/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `svg-attribute`
- browser-compat: `svg.elements.mask.maskUnits`

## Reference text

The **`maskUnits`** attribute indicates which coordinate system to use for the geometry properties of the [mask](Web-SVG-Reference-Element-mask--c937f72503.md) element.

You can use this attribute with the following SVG elements:

- [mask](Web-SVG-Reference-Element-mask--c937f72503.md)

## Example

```css hidden
html,
body,
svg {
  height: 100%;
}
```

```html
<svg viewBox="0 0 100 100" xmlns="http://www.w3.org/2000/svg">
  <mask
    id="myMask1"
    maskUnits="userSpaceOnUse"
    x="20%"
    y="20%"
    width="60%"
    height="60%">
    <rect fill="black" x="0" y="0" width="100%" height="100%" />
    <circle fill="white" cx="50" cy="50" r="35" />
  </mask>

  <mask
    id="myMask2"
    maskUnits="objectBoundingBox"
    x="20%"
    y="20%"
    width="60%"
    height="60%">
    <rect fill="black" x="0" y="0" width="100%" height="100%" />
    <circle fill="white" cx="50" cy="50" r="35" />
  </mask>

  <!-- Some reference rect to materialized the mask -->
  <rect id="r1" x="0" y="0" width="45" height="45" />
  <rect id="r2" x="0" y="55" width="45" height="45" />
  <rect id="r3" x="55" y="55" width="45" height="45" />
  <rect id="r4" x="55" y="0" width="45" height="45" />

  <!-- The first 3 rect are masked with useSpaceOnUse units -->
  <use mask="url(#myMask1)" href="#r1" fill="red" />
  <use mask="url(#myMask1)" href="#r2" fill="red" />
  <use mask="url(#myMask1)" href="#r3" fill="red" />

  <!-- The last rect is masked with objectBoundingBox units -->
  <use mask="url(#myMask2)" href="#r4" fill="red" />
</svg>
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/maskUnits)

## mask

For [mask](Web-SVG-Reference-Element-mask--c937f72503.md), `maskUnits` defines the coordinate system in use for the geometry attributes ([x](Web-SVG-Reference-Attribute-x--a348685381.md), [y](Web-SVG-Reference-Attribute-y--3af3269b37.md), [width](Web-SVG-Reference-Attribute-width--839b83089b.md) and [height](Web-SVG-Reference-Attribute-height--6ea23a439b.md)) of the element.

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
  - : This value indicates that all coordinates for the geometry attributes refer to the user coordinate system as defined when the mask was created.
- `objectBoundingBox`
  - : This value indicates that all coordinates for the geometry attributes represent fractions or percentages of the bounding box of the element to which the mask is applied. A bounding box could be considered the same as if the content of the [mask](Web-SVG-Reference-Element-mask--c937f72503.md) were bound to a `"0 0 1 1"` [viewBox](Web-SVG-Reference-Attribute-viewBox--287a30fbd3.md).

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/maskUnits)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/maskUnits)
