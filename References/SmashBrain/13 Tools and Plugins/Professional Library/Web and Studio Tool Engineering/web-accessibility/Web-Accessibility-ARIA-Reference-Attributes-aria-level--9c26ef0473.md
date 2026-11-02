---
title: 'MDN — ARIA: aria-level attribute'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Attributes/aria-level
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: a9102b96aa8795aa617a461d204e185c9391141e844029d20c82879d98796884
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 606
---

# MDN — ARIA: aria-level attribute

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Element](../web-api/Web-API-Element--269bf6482f.md) · [ElementInternals](../web-api/Web-API-ElementInternals--16e3c71127.md) · [ARIA: aria-posinset attribute](Web-Accessibility-ARIA-Reference-Attributes-aria-posinset--05815a6bd8.md) · [ARIA: aria-setsize attribute](Web-Accessibility-ARIA-Reference-Attributes-aria-setsize--6561efd702.md) · [ARIA: comment role](Web-Accessibility-ARIA-Reference-Roles-comment_role--68a7f28e7c.md) · [ARIA: gridcell role](Web-Accessibility-ARIA-Reference-Roles-gridcell_role--9bf391e278.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Attributes/aria-level) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/accessibility/aria/reference/attributes/aria-level/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/accessibility/aria/reference/attributes/aria-level/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `aria-attribute`
- spec-urls: `https://w3c.github.io/aria/#aria-level`

## Reference text

The `aria-level` attribute defines the hierarchical level of an element within a structure.

## Description

Levels of hierarchy appear in headings, trees, nested grid, nested tablists, and more. If the DOM ancestry does not accurately represent the level, the `aria-level` attribute should be used to define the hierarchical level elements within their hierarchical structures. Levels increase with depth. The value for aria-level is an integer greater than or equal to `1`.

When it comes to the headings in a document structure, you can have first-level headings, second-level headings, third-level headings, etc. In trees, you have the root element, its children, the children's children (or grandchildren), and so on.

The `aria-level` attribute exposes hierarchy to assistive technologies so it can be communicated to the users. Like all ARIA attributes, it has no impact on the user agent and therefore no impact on the user agent's determination of the document structure.

If the DOM ancestry accurately represents the level, the user agent can calculate the level of an item from the document structure, making `aria-level` not only redundant but a risk of creating misinformation. `aria-level` should really only be used to provide an explicit indication of level when it is not possible to calculate from the document structure. Test to see if this attribute is needed. If the user agent can calculate the level, it is best to omit the `aria-level` attribute.

### With `heading` role

The `aria-level` attribute is a required attribute of the [`heading`](Web-Accessibility-ARIA-Reference-Roles-heading_role--4d9b789773.md) role which indicates to assistive technologies that the element should be treated as a heading. `<div role="heading" aria-level="1">` defines the `<div>` as being the main heading of the page. A level 2 heading, defined with `aria-level="2"` would be the first subsection, a level 3 is a subsection of that, and so on.

```html
<div role="heading" aria-level="3">Heading for this sub section</div>
```

Opt for using the [h1](../web-html/Web-HTML-Reference-Elements-Heading_Elements--6534e8f235.md) through [h6](../web-html/Web-HTML-Reference-Elements-Heading_Elements--6534e8f235.md) elements instead.

### Within `treegrid` role

In the case of a [`treegrid`](Web-Accessibility-ARIA-Reference-Roles-treegrid_role--ef6a9d10e6.md), `aria-level` is supported on elements with the role [`row`](Web-Accessibility-ARIA-Reference-Roles-row_role--28119c0489.md), not elements with role [`gridcell`](Web-Accessibility-ARIA-Reference-Roles-gridcell_role--9bf391e278.md). Rows act as leaf nodes within the vertical orientation of the grid. Gridcells are leaf nodes within the horizontal orientation of each row. `Aria-level` is not supported on cells within rows. So, in treegrids, the `aria-level` attribute is applied to the element with the role `row`.

If a complete set of available nodes is not present in the DOM due to dynamic loading as the user moves focus in or scrolls the tree, each node has `aria-level`, [`aria-setsize`](Web-Accessibility-ARIA-Reference-Attributes-aria-setsize--6561efd702.md), and [`aria-posinset`](Web-Accessibility-ARIA-Reference-Attributes-aria-posinset--05815a6bd8.md) included.

## Values

- `<integer>`
  - : An integer greater than or equal to 1

## Associated interfaces

- [Element.ariaLevel](https://developer.mozilla.org/en-US/docs/Web/API/Element/ariaLevel)
  - : The [`ariaLevel`](https://developer.mozilla.org/en-US/docs/Web/API/Element/ariaLevel) property, part of the [Element](../web-api/Web-API-Element--269bf6482f.md) interface, reflects the value of the `aria-level` attribute.
- [ElementInternals.ariaLevel](https://developer.mozilla.org/en-US/docs/Web/API/ElementInternals/ariaLevel)
  - : The [`ariaLevel`](https://developer.mozilla.org/en-US/docs/Web/API/ElementInternals/ariaLevel) property, part of the [ElementInternals](../web-api/Web-API-ElementInternals--16e3c71127.md) interface, reflects the value of the `aria-level` attribute.

## Associated roles

Used in roles:

- [`associationlistitemkey`](Web-Accessibility-ARIA-Reference-Roles-structural_roles--00f00fa109.md)
- [`comment`](Web-Accessibility-ARIA-Reference-Roles-comment_role--68a7f28e7c.md)
- [`heading`](Web-Accessibility-ARIA-Reference-Roles-heading_role--4d9b789773.md)
- [`row`](Web-Accessibility-ARIA-Reference-Roles-row_role--28119c0489.md)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Attributes/aria-level)

## See also

- [`<h1>` through `<h6>`: The HTML Section Heading elements](../web-html/Web-HTML-Reference-Elements-Heading_Elements--6534e8f235.md) ([h1](../web-html/Web-HTML-Reference-Elements-Heading_Elements--6534e8f235.md), [h2](../web-html/Web-HTML-Reference-Elements-Heading_Elements--6534e8f235.md), [h3](../web-html/Web-HTML-Reference-Elements-Heading_Elements--6534e8f235.md), [h4](../web-html/Web-HTML-Reference-Elements-Heading_Elements--6534e8f235.md), [h5](../web-html/Web-HTML-Reference-Elements-Heading_Elements--6534e8f235.md), and [h6](../web-html/Web-HTML-Reference-Elements-Heading_Elements--6534e8f235.md))
