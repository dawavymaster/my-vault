---
title: 'MDN — ARIA: aria-colindex attribute'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Attributes/aria-colindex
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 99f3ebf1df7b36543832e5ad6c109adb710a32f292d5bb876ecf33a6006d32ec
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 804
---

# MDN — ARIA: aria-colindex attribute

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Element](../web-api/Web-API-Element--269bf6482f.md) · [ElementInternals](../web-api/Web-API-ElementInternals--16e3c71127.md) · [ARIA: aria-colcount attribute](Web-Accessibility-ARIA-Reference-Attributes-aria-colcount--c923bfa27b.md) · [ARIA: aria-colindextext attribute](Web-Accessibility-ARIA-Reference-Attributes-aria-colindextext--9992781240.md) · [ARIA: aria-colspan attribute](Web-Accessibility-ARIA-Reference-Attributes-aria-colspan--69c2d62d9f.md) · [ARIA: cell role](Web-Accessibility-ARIA-Reference-Roles-cell_role--950e3274a5.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Attributes/aria-colindex) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/accessibility/aria/reference/attributes/aria-colindex/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/accessibility/aria/reference/attributes/aria-colindex/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `aria-attribute`
- spec-urls: `https://w3c.github.io/aria/#aria-colindex`

## Reference text

The `aria-colindex` attribute defines an element's column index or position with respect to the total number of columns within a `table`, `grid`, or `treegrid`.

## Description

Some tables are very large, and as a result have only a portion of its content is initially displayed. While loading only a subsection of the columns may improve user experience, you need to let all users know what portions of the content are being displayed, and that all the table's content is not present.

ARIA provides several attributes to provide information about `table`, `grid`, and `treegrid` structures. The `aria-colindex` attribute defines the substructure, an element's column index or position with respect to the total number of columns, within such structures.

Used in conjunction with the [`aria-colcount`](Web-Accessibility-ARIA-Reference-Attributes-aria-colcount--c923bfa27b.md) attribute, which informs assistive technologies how many columns the table would have if all columns were present, the `aria-colindex` is used an element's column index or position with respect to that total number of columns.

If all of the columns are present in the DOM, including `aria-colindex` is not necessary as user agents can calculate the column index of each cell or gridcell. However, if any of the columns are left out of the DOM at any time, use `aria-colindex` to indicate the column of each cell or gridcell with respect to the full table.

The value for `aria-colindex` is an integer greater than or equal to 1. Each value should be greater than the previous column's `aria-colindex` and less than or equal to the number of columns in the full table.

If a cell or gridcell spans multiple columns, set [`aria-colspan`](Web-Accessibility-ARIA-Reference-Attributes-aria-colspan--69c2d62d9f.md) to the number of columns it spans if not using [td](../web-html/Web-HTML-Reference-Elements-td--c2b3782eca.md) and [th](../web-html/Web-HTML-Reference-Elements-th--70adc90eee.md) HTML elements, and set `aria-colindex` to the value of the start of the span; the value it would have had if it was only one column wide spanning only the first of its columns.

If the set of columns which is present in the DOM is contiguous, and if there are no cells which span more than one row or column in that set, you only have to put the `aria-colindex` once on each row on the first column of the set. If the columns are not contiguous, include the `aria-colindex` value on all of the children or owned elements of each row.

The following example shows a grid with 6 columns, of which columns 1, 2, 5, and 6 are displayed to the user. The total number of columns that make up the table is set as `aria-colcount="6"` on the table itself. As the columns aren't contiguous, every [`cell`](Web-Accessibility-ARIA-Reference-Roles-cell_role--950e3274a5.md) - in this case [`columnheader`](Web-Accessibility-ARIA-Reference-Roles-columnheader_role--ac4bf819f3.md) and [`gridcell`](Web-Accessibility-ARIA-Reference-Roles-gridcell_role--9bf391e278.md) elements - have the `aria-colindex` attribute set.

```html
<div role="grid" aria-colcount="6">
  <div role="rowgroup">
    <div role="row">
      <div role="columnheader" aria-colindex="1">First name</div>
      <div role="columnheader" aria-colindex="2">Last name</div>
      <div role="columnheader" aria-colindex="5">City</div>
      <div role="columnheader" aria-colindex="6">Zip</div>
    </div>
  </div>
  <div role="rowgroup">
    <div role="row">
      <div role="gridcell" aria-colindex="1">Debra</div>
      <div role="gridcell" aria-colindex="2">Burks</div>
      <div role="gridcell" aria-colindex="5">New York</div>
      <div role="gridcell" aria-colindex="6">14127</div>
    </div>
  </div>
  …
</div>
```

The first rule of ARIA use is "if you can use a native feature with the semantics and behavior you require already built in, instead of repurposing an element and **adding** an ARIA role, state or property to make it accessible, then do so." If we employ native HTML semantics with [table](../web-html/Web-HTML-Reference-Elements-table--70dc05a810.md), [th](../web-html/Web-HTML-Reference-Elements-th--70adc90eee.md), [td](../web-html/Web-HTML-Reference-Elements-td--c2b3782eca.md), etc., and only display a subsection of columns, the `aria-colcount` and `aria-colindex` attribute are still necessary, but the mark up is not as verbose.

When using semantic table header elements and not all columns are in the DOM, the `aria-colindex` attribute only needs to be defined once per column in the column header [th](../web-html/Web-HTML-Reference-Elements-th--70adc90eee.md).

```html
<table aria-colcount="6">
  <thead>
    <tr>
      <th aria-colindex="1" scope="col">First name</th>
      <th aria-colindex="2" scope="col">Last name</th>
      <th aria-colindex="5" scope="col">City</th>
      <th aria-colindex="6" scope="col">Zip</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>Debra</td>
      <td>Burks</td>
      <td>New York</td>
      <td>14127</td>
    </tr>
    …
  </tbody>
</table>
```

If all the columns are in the DOM, neither `aria-colcount` nor `aria-colindex` are necessary.

## Values

- `<integer>`
  - : Integer greater than or equal to 1 and less than or equal to the total number of columns if all were present.

## Associated interfaces

- [Element.ariaColIndex](https://developer.mozilla.org/en-US/docs/Web/API/Element/ariaColIndex)
  - : The [`ariaColIndex`](https://developer.mozilla.org/en-US/docs/Web/API/Element/ariaColIndex) property, part of the [Element](../web-api/Web-API-Element--269bf6482f.md) interface, reflects the value of the `aria-colindex` attribute.
- [ElementInternals.ariaColIndex](https://developer.mozilla.org/en-US/docs/Web/API/ElementInternals/ariaColIndex)
  - : The [`ariaColIndex`](https://developer.mozilla.org/en-US/docs/Web/API/ElementInternals/ariaColIndex) property, part of the [ElementInternals](../web-api/Web-API-ElementInternals--16e3c71127.md) interface, reflects the value of the `aria-colindex` attribute.

## Associated roles

Used in roles:

- [`cell`](Web-Accessibility-ARIA-Reference-Roles-cell_role--950e3274a5.md)
- [`row`](Web-Accessibility-ARIA-Reference-Roles-row_role--28119c0489.md)

Inherits into roles:

- [`columnheader`](Web-Accessibility-ARIA-Reference-Roles-columnheader_role--ac4bf819f3.md)
- [`gridcell`](Web-Accessibility-ARIA-Reference-Roles-gridcell_role--9bf391e278.md)
- [`rowheader`](Web-Accessibility-ARIA-Reference-Roles-rowheader_role--014615a001.md)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Attributes/aria-colindex)

## See also

- [`aria-colindextext`](Web-Accessibility-ARIA-Reference-Attributes-aria-colindextext--9992781240.md) attribute
- [`aria-colcount`](Web-Accessibility-ARIA-Reference-Attributes-aria-colcount--c923bfa27b.md) attribute
- [`aria-colspan`](Web-Accessibility-ARIA-Reference-Attributes-aria-colspan--69c2d62d9f.md) attribute
- HTML [table](../web-html/Web-HTML-Reference-Elements-table--70dc05a810.md) element
- HTML [th](../web-html/Web-HTML-Reference-Elements-th--70adc90eee.md) element
- HTML [td](../web-html/Web-HTML-Reference-Elements-td--c2b3782eca.md) element
