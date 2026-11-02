---
title: MDN — display
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/display
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: f2d39e4c747e5dc3dbc0863f337a935aa8c79d5ffae2d6b0d672e30c3d8dda82
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 436
---

# MDN — display

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [visibility](Web-SVG-Reference-Attribute-visibility--20422bd285.md) · [<clipPath>](Web-SVG-Reference-Element-clipPath--cae613e8c3.md) · [<mask>](Web-SVG-Reference-Element-mask--c937f72503.md) · [<textPath>](Web-SVG-Reference-Element-textPath--757425084c.md) · [<tspan>](Web-SVG-Reference-Element-tspan--798788b2ac.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/display) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/svg/reference/attribute/display/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/svg/reference/attribute/display/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `svg-attribute`
- browser-compat: `svg.global_attributes.display`

## Reference text

The **`display`** attribute lets you control the rendering of graphical or container elements.

A value of `display="none"` indicates that the given element and its children will not be rendered. Any value other than `none` or `inherit` indicates that the given element will be rendered by the browser.

When applied to a container element, setting `display` to `none` causes the container and all of its children to be invisible; thus, it acts on groups of elements as a group. This means that any child of an element with `display="none"` will never be rendered even if the child has a value for `display` other than `none`.

When the `display` attribute is set to `none`, then the given element does not become part of the rendering tree. It has implications for the [tspan](Web-SVG-Reference-Element-tspan--798788b2ac.md) elements, event processing, for bounding box calculations and for calculation of clipping paths:

- If `display` is set to `none` on a [tspan](Web-SVG-Reference-Element-tspan--798788b2ac.md) element, then the text string is ignored for the purposes of text layout.
- Regarding events, if `display` is set to `none`, the element receives no events.
- The geometry of a [graphics element](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element#graphics_elements) with `display` set to `none` is not included in bounding box and clipping paths calculations.

The `display` attribute only affects the direct rendering of a given element, whereas it does not prevent elements from being referenced by other elements. For example, setting it to `none` on a [path](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/path) element will prevent that element from getting rendered directly onto the canvas, but the [path](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/path) element can still be referenced by a [textPath](Web-SVG-Reference-Element-textPath--757425084c.md) element; furthermore, its geometry will be used in text-on-a-path processing even if the [path](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/path) has a `display` value of `none`.

This attribute also affects direct rendering into offscreen canvases, such as occurs with masks or clip paths. Thus, setting `display="none"` on a child of a [mask](Web-SVG-Reference-Element-mask--c937f72503.md) will prevent the given child element from being rendered as part of the mask. Similarly, setting `display="none"` on a child of a [clipPath](Web-SVG-Reference-Element-clipPath--cae613e8c3.md) element will prevent the given child element from contributing to the clipping path.

> [!NOTE]
> As a presentation attribute, `display` also has a CSS property counterpart: [display](https://developer.mozilla.org/en-US/docs/Web/CSS/display). When both are specified, the CSS property takes priority.

You can use this attribute with any SVG element.

## Example

```css hidden
html,
body,
svg {
  height: 100%;
}
```

```html
<svg viewBox="0 0 220 100" xmlns="http://www.w3.org/2000/svg">
  <!-- Here the yellow rectangle is displayed -->
  <rect x="0" y="0" width="100" height="100" fill="skyblue"></rect>
  <rect x="20" y="20" width="60" height="60" fill="yellow"></rect>

  <!-- Here the yellow rectangle is not displayed -->
  <rect x="120" y="0" width="100" height="100" fill="skyblue"></rect>
  <rect
    x="140"
    y="20"
    width="60"
    height="60"
    fill="yellow"
    display="none"></rect>
</svg>
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/display)

## Usage notes

<table class="properties">
  <tbody>
    <tr>
      <th scope="row">Default value</th>
      <td><code>inline</code></td>
    </tr>
    <tr>
      <th scope="row">Value</th>
      <td>See [display](https://developer.mozilla.org/en-US/docs/Web/CSS/display)</td>
    </tr>
    <tr>
      <th scope="row">Animatable</th>
      <td>Yes</td>
    </tr>
  </tbody>
</table>

For a description of the values, please refer to the CSS [display](https://developer.mozilla.org/en-US/docs/Web/CSS/display) property.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/display)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/display)

## See also

- [visibility](Web-SVG-Reference-Attribute-visibility--20422bd285.md) attribute
- CSS [display](https://developer.mozilla.org/en-US/docs/Web/CSS/display) property
