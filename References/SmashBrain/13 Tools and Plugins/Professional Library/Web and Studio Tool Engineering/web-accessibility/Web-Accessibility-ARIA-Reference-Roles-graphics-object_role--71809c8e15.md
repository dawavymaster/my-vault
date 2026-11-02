---
title: 'MDN — ARIA: graphics-object role'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Roles/graphics-object_role
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: e9795b6d9d642734b3d4600ebdc7a7bb7c9280370e53b6ec3204856c4e47b23e
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 362
---

# MDN — ARIA: graphics-object role

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [ARIA: aria-label attribute](Web-Accessibility-ARIA-Reference-Attributes-aria-label--1a94aaa911.md) · [ARIA: aria-labelledby attribute](Web-Accessibility-ARIA-Reference-Attributes-aria-labelledby--cc13d9396c.md) · [ARIA: graphics-document role](Web-Accessibility-ARIA-Reference-Roles-graphics-document_role--51e00a271a.md) · [ARIA: graphics-symbol role](Web-Accessibility-ARIA-Reference-Roles-graphics-symbol_role--6fe3a8442b.md) · [ARIA: group role](Web-Accessibility-ARIA-Reference-Roles-group_role--654355d62b.md) · [ARIA: list role](Web-Accessibility-ARIA-Reference-Roles-list_role--3743061cbc.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Roles/graphics-object_role) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/accessibility/aria/reference/roles/graphics-object_role/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/accessibility/aria/reference/roles/graphics-object_role/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `aria-role`
- spec-urls: `https://w3c.github.io/graphics-aria/#graphics-object`

## Reference text

The `graphics-object` role identifies a section of a [`graphics-document`](Web-Accessibility-ARIA-Reference-Roles-graphics-document_role--51e00a271a.md) that represents a distinct object or sub-component with semantic meaning.

> [!NOTE]
> The `graphics-object` role is defined in the [WAI-ARIA Graphics Module](https://w3c.github.io/graphics-aria/) specification.
> It's not part of the core [WAI-ARIA](https://w3c.github.io/aria/) specification.

## Description

The `graphics-object` role identifies a distinct part of a larger graphic, such as a region on a map, a bar in a chart, or a node in a diagram. A `graphics-object` may itself contain nested sub-components. Unlike a [`graphics-document`](Web-Accessibility-ARIA-Reference-Roles-graphics-document_role--51e00a271a.md), it does not need to be self-contained and does not introduce a separate navigation context.

### Associated WAI-ARIA roles, states, and properties

- [`aria-labelledby`](Web-Accessibility-ARIA-Reference-Attributes-aria-labelledby--cc13d9396c.md) or [`aria-label`](Web-Accessibility-ARIA-Reference-Attributes-aria-label--1a94aaa911.md)
  - : An accessible name is optional and can also be derived from the element's contents. Use `aria-labelledby` to reference a label or `aria-label` to provide one directly.

## Examples

In this simplified map, each continent is a distinct object containing a shape and a text label. The `graphics-object` role identifies each [g](../web-svg/Web-SVG-Reference-Element-g--49134b8073.md) as a meaningful part of the map while preserving its child content. A group used only to position or style elements would not need this role. The outer [svg](../web-svg/Web-SVG-Reference-Element-svg--60b6fdde87.md) provides the graphical document semantics.

```html
<svg aria-label="World map showing major continents" viewBox="0 0 900 420">
  <title>Simplified world map</title>
  <g role="graphics-object">
    <circle cx="700" cy="130" r="120" fill="#3eca39" stroke="black" />
    <text x="700" y="137" fill="black" text-anchor="middle">Asia</text>
  </g>
  <g role="graphics-object">
    <circle cx="400" cy="70" r="50" fill="#7d39ca" stroke="black" />
    <text x="400" y="77" fill="white" text-anchor="middle">Europe</text>
  </g>
  <g role="graphics-object">
    <circle cx="400" cy="260" r="100" fill="#ca7d39" stroke="black" />
    <text x="400" y="267" fill="black" text-anchor="middle">Africa</text>
  </g>
  <g role="graphics-object">
    <circle cx="120" cy="70" r="65" fill="#ca393e" stroke="black" />
    <text x="120" y="77" fill="white" text-anchor="middle">North America</text>
  </g>
  <g role="graphics-object">
    <circle cx="120" cy="260" r="60" fill="#39ca7d" stroke="black" />
    <text x="120" y="267" fill="black" text-anchor="middle">South America</text>
  </g>
  <g role="graphics-object">
    <circle cx="760" cy="350" r="50" fill="#cac539" stroke="black" />
    <text x="760" y="357" fill="black" text-anchor="middle">Australia</text>
  </g>
</svg>
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Roles/graphics-object_role)

## Best practices

When dealing with container elements that represent a collection of disconnected objects, use [`group`](Web-Accessibility-ARIA-Reference-Roles-group_role--654355d62b.md) or [`list`](Web-Accessibility-ARIA-Reference-Roles-list_role--3743061cbc.md) roles instead.

Avoid assigning this role to grouping elements used purely for styling or layout purposes. In such cases, omit the role or use `none` or `presentation` instead.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Roles/graphics-object_role)

## See also

- The [svg](../web-svg/Web-SVG-Reference-Element-svg--60b6fdde87.md) element
- [ARIA in HTML](https://w3c.github.io/html-aria/)
- [ARIA: `graphics-document` role](Web-Accessibility-ARIA-Reference-Roles-graphics-document_role--51e00a271a.md)
- [ARIA: `graphics-symbol` role](Web-Accessibility-ARIA-Reference-Roles-graphics-symbol_role--6fe3a8442b.md)
- [ARIA: `group` role](Web-Accessibility-ARIA-Reference-Roles-group_role--654355d62b.md)
- [Notes on Using ARIA in HTML](https://w3c.github.io/using-aria/)
