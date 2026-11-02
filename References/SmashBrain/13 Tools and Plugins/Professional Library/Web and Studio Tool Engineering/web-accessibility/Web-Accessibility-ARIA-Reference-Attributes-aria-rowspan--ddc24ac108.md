---
title: 'MDN — ARIA: aria-rowspan attribute'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Attributes/aria-rowspan
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: fd0fb39ad82221dc2822b31e7873b2c78c0eeb0bafe11d084d2d1d8028ec07de
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 389
---

# MDN — ARIA: aria-rowspan attribute

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Element](../web-api/Web-API-Element--269bf6482f.md) · [ElementInternals](../web-api/Web-API-ElementInternals--16e3c71127.md) · [ARIA: aria-colspan attribute](Web-Accessibility-ARIA-Reference-Attributes-aria-colspan--69c2d62d9f.md) · [ARIA: aria-rowindex attribute](Web-Accessibility-ARIA-Reference-Attributes-aria-rowindex--55ce69b968.md) · [ARIA: cell role](Web-Accessibility-ARIA-Reference-Roles-cell_role--950e3274a5.md) · [ARIA: columnheader role](Web-Accessibility-ARIA-Reference-Roles-columnheader_role--ac4bf819f3.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Attributes/aria-rowspan) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/accessibility/aria/reference/attributes/aria-rowspan/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/accessibility/aria/reference/attributes/aria-rowspan/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `aria-attribute`
- spec-urls: `https://w3c.github.io/aria/#aria-rowspan`

## Reference text

The `aria-rowspan` attribute defines the number of rows spanned by a cell or gridcell within a table, grid, or treegrid.

## Description

Similar to the `rowspan` attribute of the [td](../web-html/Web-HTML-Reference-Elements-td--c2b3782eca.md) and [th](../web-html/Web-HTML-Reference-Elements-th--70adc90eee.md) elements, but for cells and gridcells which are not contained in a native table, the `aria-rowspan` attribute defines the number of rows spanned by a `cell` or `gridcell` within a `table`, `grid`, or `treegrid`.

This attribute is intended for cells and gridcells which are **not** part of an HTML [table](../web-html/Web-HTML-Reference-Elements-table--70dc05a810.md). When a cell is nested in a semantic `<table>`, the `rowspan` attribute should be used when a <td> or <th> spans more than one row. If both are present, `rowspan` takes precedence over `aria-rowspan`. But, like all ARIA attributes, `aria-rowspan` only impacts the accessibility tree. It doesn't change your layout.

> [!NOTE]
> ARIA modifies the accessibility tree and how assistive technology presents content to your users. ARIA doesn't change anything about an element's function, behavior, or appearance. When using non-semantic elements, you must use CSS to manage layout and appearance.

The value of `aria-rowspan` is an integer greater than or equal to 0 and less than the value which would cause the cell or gridcell to overlap the next cell or gridcell in the same column. Setting the value to `0` indicates that the cell or gridcell is to span all the remaining rows in the row group. The default value is `1`.

## Values

- `<integer>`
  - : An integer greater than or equal to `0` and less than would cause a cell to overlap the next cell in the same column.

## Associated interfaces

- [Element.ariaRowSpan](https://developer.mozilla.org/en-US/docs/Web/API/Element/ariaRowSpan)
  - : The [`ariaRowSpan`](https://developer.mozilla.org/en-US/docs/Web/API/Element/ariaRowSpan) property, part of the [Element](../web-api/Web-API-Element--269bf6482f.md) interface, reflects the value of the `aria-rowspan` attribute.
- [ElementInternals.ariaRowSpan](https://developer.mozilla.org/en-US/docs/Web/API/ElementInternals/ariaRowSpan)
  - : The [`ariaRowSpan`](https://developer.mozilla.org/en-US/docs/Web/API/ElementInternals/ariaRowSpan) property, part of the [ElementInternals](../web-api/Web-API-ElementInternals--16e3c71127.md) interface, reflects the value of the `aria-rowspan` attribute.

## Associated roles

Used in roles:

- [`cell`](Web-Accessibility-ARIA-Reference-Roles-cell_role--950e3274a5.md)

Inherited into roles:

- [`columnheader`](Web-Accessibility-ARIA-Reference-Roles-columnheader_role--ac4bf819f3.md)
- [`rowheader`](Web-Accessibility-ARIA-Reference-Roles-rowheader_role--014615a001.md)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Attributes/aria-rowspan)

## See also

- The [`rowspan`](../web-html/Web-HTML-Reference-Elements-td--c2b3782eca.md) attribute on [td](../web-html/Web-HTML-Reference-Elements-td--c2b3782eca.md)
- [`aria-rowindex`](Web-Accessibility-ARIA-Reference-Attributes-aria-rowindex--55ce69b968.md)
- [`aria-colspan`](Web-Accessibility-ARIA-Reference-Attributes-aria-colspan--69c2d62d9f.md)
