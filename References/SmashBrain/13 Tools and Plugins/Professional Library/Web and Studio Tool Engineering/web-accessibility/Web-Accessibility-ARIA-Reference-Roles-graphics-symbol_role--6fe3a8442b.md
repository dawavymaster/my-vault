---
title: 'MDN — ARIA: graphics-symbol role'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Roles/graphics-symbol_role
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 966ecf199649ba27408cb6ea9c278b1e6806bcdce547d76e746d8bb99c603b27
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 383
---

# MDN — ARIA: graphics-symbol role

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [ARIA: aria-label attribute](Web-Accessibility-ARIA-Reference-Attributes-aria-label--1a94aaa911.md) · [ARIA: aria-labelledby attribute](Web-Accessibility-ARIA-Reference-Attributes-aria-labelledby--cc13d9396c.md) · [ARIA: aria-roledescription attribute](Web-Accessibility-ARIA-Reference-Attributes-aria-roledescription--a2257bf10b.md) · [ARIA: figure role](Web-Accessibility-ARIA-Reference-Roles-figure_role--0dfe2c19e1.md) · [ARIA: graphics-document role](Web-Accessibility-ARIA-Reference-Roles-graphics-document_role--51e00a271a.md) · [ARIA: graphics-object role](Web-Accessibility-ARIA-Reference-Roles-graphics-object_role--71809c8e15.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Roles/graphics-symbol_role) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/accessibility/aria/reference/roles/graphics-symbol_role/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/accessibility/aria/reference/roles/graphics-symbol_role/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `aria-role`
- spec-urls: `https://w3c.github.io/graphics-aria/#graphics-symbol`

## Reference text

The `graphics-symbol` role identifies a graphical object that conveys a simple meaning or category, where the meaning is more important than the particular visual appearance.

> [!NOTE]
> The `graphics-symbol` role is defined in the [WAI-ARIA Graphics Module](https://w3c.github.io/graphics-aria/) specification.
> It's not part of the core [WAI-ARIA](https://w3c.github.io/aria/) specification.

## Description

The `graphics-symbol` role identifies an element as a meaningful, atomic symbol that functions as a single unit. It may be part of a larger graphical structure, such as a map, chart, or diagram.

The `graphics-symbol` role is a subclass of [`img`](Web-Accessibility-ARIA-Reference-Roles-img_role--01698c8f02.md) for symbols with a simple meaning, whereas an `img` may require a detailed description.

### All descendants are presentational

The children of a `graphics-symbol` are not exposed separately to assistive technologies. Include any meaningful text from its children in the symbol's accessible name.

### Associated WAI-ARIA roles, states, and properties

- [`aria-labelledby`](Web-Accessibility-ARIA-Reference-Attributes-aria-labelledby--cc13d9396c.md) or [`aria-label`](Web-Accessibility-ARIA-Reference-Attributes-aria-label--1a94aaa911.md)
  - : A `graphics-symbol` must have an accessible name. Use `aria-labelledby` to reference a label or `aria-label` to provide one directly.
- [`aria-roledescription`](Web-Accessibility-ARIA-Reference-Attributes-aria-roledescription--a2257bf10b.md)
  - : When used as part of a structured symbolic language, this attribute can name the symbol type separately from the name and description of an individual symbol.

## Examples

Each parking-space symbol combines a rectangle and text into one [g](../web-svg/Web-SVG-Reference-Element-g--49134b8073.md) element. The `graphics-symbol` role makes this combination a single object for assistive technologies, with its meaning supplied by `aria-label`. The outer [svg](../web-svg/Web-SVG-Reference-Element-svg--60b6fdde87.md) provides the graphical document semantics.

```html
<svg aria-label="Parking lot" viewBox="0 0 700 220">
  <title>Parking lot with designated spaces</title>
  <g role="graphics-symbol" aria-label="Available parking space">
    <rect
      x="90"
      y="50"
      width="100"
      height="150"
      fill="#3986ca"
      stroke="black"
      stroke-width="3" />
    <text
      x="140"
      y="135"
      text-anchor="middle"
      fill="black"
      font-size="35"
      font-weight="bold">
      P
    </text>
    <text x="140" y="180" text-anchor="middle" fill="black" font-size="18">
      Available
    </text>
  </g>
  <g role="graphics-symbol" aria-label="Reserved parking space">
    <rect
      x="290"
      y="50"
      width="100"
      height="150"
      fill="#cac539"
      stroke="black"
      stroke-width="3" />
    <text
      x="340"
      y="135"
      text-anchor="middle"
      fill="black"
      font-size="35"
      font-weight="bold">
      P
    </text>
    <text x="340" y="180" text-anchor="middle" fill="black" font-size="18">
      Reserved
    </text>
  </g>
  <g role="graphics-symbol" aria-label="Unavailable parking space">
    <rect
      x="490"
      y="50"
      width="100"
      height="150"
      fill="#b3b3b3"
      stroke="black"
      stroke-width="3" />
    <text
      x="540"
      y="135"
      text-anchor="middle"
      fill="black"
      font-size="35"
      font-weight="bold">
      P
    </text>
    <circle
      cx="540"
      cy="123"
      r="32"
      fill="none"
      stroke="black"
      stroke-width="4" />
    <line x1="517" y1="100" x2="563" y2="146" stroke="black" stroke-width="4" />
    <text x="540" y="180" text-anchor="middle" fill="black" font-size="16">
      Unavailable
    </text>
  </g>
</svg>
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Roles/graphics-symbol_role)

## Best practices

Don't use this role for decorative graphics. Use `aria-hidden="true"` instead.

Avoid this role for complex graphics with internal structure. Use [`graphics-object`](Web-Accessibility-ARIA-Reference-Roles-graphics-object_role--71809c8e15.md) instead.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Roles/graphics-symbol_role)

## See also

- The [svg](../web-svg/Web-SVG-Reference-Element-svg--60b6fdde87.md) element
- [ARIA in HTML](https://w3c.github.io/html-aria/)
- [ARIA: `graphics-document` role](Web-Accessibility-ARIA-Reference-Roles-graphics-document_role--51e00a271a.md)
- [ARIA: `graphics-object` role](Web-Accessibility-ARIA-Reference-Roles-graphics-object_role--71809c8e15.md)
- [ARIA: `figure` role](Web-Accessibility-ARIA-Reference-Roles-figure_role--0dfe2c19e1.md)
- [ARIA: `img` role](Web-Accessibility-ARIA-Reference-Roles-img_role--01698c8f02.md)
- [Notes on Using ARIA in HTML](https://w3c.github.io/using-aria/)
