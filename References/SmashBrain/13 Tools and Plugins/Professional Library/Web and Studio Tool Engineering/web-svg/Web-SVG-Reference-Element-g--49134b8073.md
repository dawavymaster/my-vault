---
title: MDN — <g>
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/g
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 588bd295b9a76ff7358cdebfdd8a7127c0f64f1ecf33bdb7ccf7246f7c650533
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 154
---

# MDN — <g>

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [SVG: Scalable Vector Graphics](Web-SVG--08f1599d21.md) · [SVG Attribute reference](Web-SVG-Reference-Attribute--f1085f013b.md) · [cx](Web-SVG-Reference-Attribute-cx--4a27869856.md) · [cy](Web-SVG-Reference-Attribute-cy--3c46bd0b95.md) · [d](Web-SVG-Reference-Attribute-d--44968ae390.md) · [height](Web-SVG-Reference-Attribute-height--6ea23a439b.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/g) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/svg/reference/element/g/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/svg/reference/element/g/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `svg-element`
- browser-compat: `svg.elements.g`

## Reference text

The **`<g>`** [SVG](Web-SVG--08f1599d21.md) element is a container used to group other SVG elements.

Transformations applied to the `<g>` element are performed on its child elements, and most of its presentation attributes are inherited by its children. It can also group multiple elements to be referenced later with the [use](Web-SVG-Reference-Element-use--b16e1da4ab.md) element.

## Usage context

[MDN svginfo](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/g)

## Attributes

This element only includes global attributes.

Most of the [presentation attributes](Web-SVG-Reference-Attribute--f1085f013b.md) applied to the element are inherited by its children.
However, [geometry properties](Web-SVG-Reference-Attribute--f1085f013b.md) are only valid as presentation attributes on their designated elements — they have no effect on a `<g>` element and are not passed to its children.

These non-inherited attributes include:

- [cx](Web-SVG-Reference-Attribute-cx--4a27869856.md), [cy](Web-SVG-Reference-Attribute-cy--3c46bd0b95.md), [r](Web-SVG-Reference-Attribute-r--f81fe80790.md): [circle](Web-SVG-Reference-Element-circle--f7e216ea62.md), [ellipse](Web-SVG-Reference-Element-ellipse--bc63be7a7a.md)
- [rx](Web-SVG-Reference-Attribute-rx--a8c81d3d2f.md), [ry](Web-SVG-Reference-Attribute-ry--52c8a3e634.md): [ellipse](Web-SVG-Reference-Element-ellipse--bc63be7a7a.md), [rect](Web-SVG-Reference-Element-rect--d2d983ef69.md)
- [d](Web-SVG-Reference-Attribute-d--44968ae390.md): [path](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/path)
- [x](Web-SVG-Reference-Attribute-x--a348685381.md), [y](Web-SVG-Reference-Attribute-y--3af3269b37.md), [width](Web-SVG-Reference-Attribute-width--839b83089b.md), [height](Web-SVG-Reference-Attribute-height--6ea23a439b.md): [foreignObject](Web-SVG-Reference-Element-foreignObject--fac76a5834.md), [image](Web-SVG-Reference-Element-image--eaee3ac2cb.md), [rect](Web-SVG-Reference-Element-rect--d2d983ef69.md), [svg](Web-SVG-Reference-Element-svg--60b6fdde87.md), [symbol](Web-SVG-Reference-Element-symbol--144acb750d.md), [use](Web-SVG-Reference-Element-use--b16e1da4ab.md)

Non-presentation attributes, even those that are valid on `<g>` (such as [id](Web-SVG-Reference-Attribute-id--f062a99cbc.md) or [class](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/class)), are also not inherited.

## DOM Interface

This element implements the [SVGGElement](https://developer.mozilla.org/en-US/docs/Web/API/SVGGElement) interface.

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
  <!-- Using g to inherit presentation attributes -->
  <g fill="white" stroke="green" stroke-width="5">
    <circle cx="40" cy="40" r="25" />
    <circle cx="60" cy="60" r="25" />
  </g>
</svg>
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/g)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/g)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/g)
