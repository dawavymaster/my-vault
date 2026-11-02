---
title: MDN — transform-origin
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/transform-origin
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 91d21ed8709fca81ce2aaf2182ca7de375631e2ff6930cbb47aa12b298459ef7
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 395
---

# MDN — transform-origin

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [`transform-box` CSS property](../web-css/Web-CSS-Reference-Properties-transform-box--46fa0d1cea.md) · [`transform-origin` CSS property](../web-css/Web-CSS-Reference-Properties-transform-origin--61efa842a8.md) · [<foreignObject>](Web-SVG-Reference-Element-foreignObject--fac76a5834.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/transform-origin) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/svg/reference/attribute/transform-origin/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/svg/reference/attribute/transform-origin/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `svg-attribute`
- browser-compat: `svg.global_attributes.transform-origin`

## Reference text

The **`transform-origin`** SVG attribute sets the origin for an item's transformations.

You can use this attribute with any SVG element.

> [!NOTE]
> As a presentation attribute, `transform-origin` also has a CSS property counterpart: [transform-origin](../web-css/Web-CSS-Reference-Properties-transform-origin--61efa842a8.md). When both are specified, the CSS property takes priority.

## Usage notes

<table class="properties">
  <tbody>
    <tr>
      <td><strong>Values</strong></td>
      <td>See [transform-origin](../web-css/Web-CSS-Reference-Properties-transform-origin--61efa842a8.md)</td>
    </tr>
    <tr>
      <td><strong>Default value</strong></td>
      <td><code>0 0</code></td>
    </tr>
    <tr>
      <td><strong>Animatable</strong></td>
      <td>Yes</td>
    </tr>
  </tbody>
</table>

> [!NOTE]
> The default value of `transform-origin` is `0 0` for all SVG elements except for root `<svg>` elements and `<svg>` elements that are a direct child of a [`foreignObject`](Web-SVG-Reference-Element-foreignObject--fac76a5834.md). These elements have `transform-origin: 50% 50%`, as in normal CSS.

Specified lengths, percentages, and keywords (`left`, `center`, `right`, `top`, and `bottom`) are all relative to the [reference box](../web-css/Web-CSS-Reference-Properties-transform-box--46fa0d1cea.md). Because the default value for `transform-box` is `view-box`, the transform origin coordinates are relative to the `viewBox` of the SVG element, unless the element itself has an associated CSS layout box.

## Examples

The following examples demonstrate the rotation of a rectangular box 30° around a number of different `transform-origin`s.
The SVG is declared in each case with the original box drawn with a dashed red outline, followed by the rotated box drawn in lime, and then the `transform-origin` drawn as a red crosshair marker.

### Default transform-origin

By default, `transform-origin` has a value of `0 0`, which places it at the origin of the `viewBox`. Below, we extend the `viewBox` to negative values, so you can see the full crosshair marker, and also note that it may not always be the top-left corner of the `<svg>` element.

```html
<svg
  viewBox="-10 -10 300 300"
  xmlns="http://www.w3.org/2000/svg"
  width="310"
  height="310">
  <rect
    x="60"
    y="10"
    width="180"
    height="180"
    fill="none"
    stroke="red"
    stroke-width="3"
    stroke-dasharray="3 3" />
  <rect
    x="60"
    y="10"
    width="180"
    height="180"
    fill="lime"
    opacity="0.5"
    transform="rotate(30)" />
  <g transform="translate(0 0)">
    <circle cx="0" cy="0" r="3" fill="red" opacity="0.5" />
    <path d="M -8 0 h 16 m -8 -8 v 16" fill="none" stroke="red" />
    <circle cx="0" cy="0" r="6" fill="none" stroke="red" />
  </g>
</svg>
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/transform-origin)

### Center transform-origin

Below, we set `transform-origin` to `center`, which places the origin at the center of the `viewBox`, but not the center of the element that's being transformed.

```html
<svg
  viewBox="-10 -10 300 300"
  xmlns="http://www.w3.org/2000/svg"
  width="310"
  height="310">
  <rect
    x="60"
    y="10"
    width="180"
    height="180"
    fill="none"
    stroke="red"
    stroke-width="3"
    stroke-dasharray="3 3" />
  <rect
    x="60"
    y="10"
    width="180"
    height="180"
    fill="lime"
    opacity="0.5"
    transform="rotate(30)"
    transform-origin="center" />
  <g transform="translate(150 150)">
    <circle cx="0" cy="0" r="3" fill="red" opacity="0.5" />
    <path d="M -8 0 h 16 m -8 -8 v 16" fill="none" stroke="red" />
    <circle cx="0" cy="0" r="6" fill="none" stroke="red" />
  </g>
</svg>
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/transform-origin)

### transform-origin relative to the transformed element

To make `transform-origin` relative to the transformed element, you can use the `transform-box` property. Below, we set `transform-box` to `fill-box`, which makes the `transform-origin` relative to the bounding box of the element being transformed.

```html
<svg
  viewBox="-10 -10 300 300"
  xmlns="http://www.w3.org/2000/svg"
  width="310"
  height="310">
  <rect
    x="60"
    y="10"
    width="180"
    height="180"
    fill="none"
    stroke="red"
    stroke-width="3"
    stroke-dasharray="3 3" />
  <rect
    class="transformed-elem"
    x="60"
    y="10"
    width="180"
    height="180"
    fill="lime"
    opacity="0.5"
    transform="rotate(30)"
    transform-origin="center" />
  <g transform="translate(150 100)">
    <circle cx="0" cy="0" r="3" fill="red" opacity="0.5" />
    <path d="M -8 0 h 16 m -8 -8 v 16" fill="none" stroke="red" />
    <circle cx="0" cy="0" r="6" fill="none" stroke="red" />
  </g>
</svg>
```

```css
.transformed-elem {
  transform-box: fill-box;
}
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/transform-origin)

See CSS [transform-origin](../web-css/Web-CSS-Reference-Properties-transform-origin--61efa842a8.md) for more examples.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/transform-origin)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/transform-origin)

## See also

- CSS [transform-origin](../web-css/Web-CSS-Reference-Properties-transform-origin--61efa842a8.md) property
