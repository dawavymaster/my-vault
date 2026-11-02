---
title: 'MDN — ARIA: gridcell role'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Roles/gridcell_role
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: c48c07d08553f0faf0a8095477f8162841132367fd57deb929c4f5d5bfc089a3
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 953
---

# MDN — ARIA: gridcell role

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [ARIA: aria-colcount attribute](Web-Accessibility-ARIA-Reference-Attributes-aria-colcount--c923bfa27b.md) · [ARIA: aria-colindex attribute](Web-Accessibility-ARIA-Reference-Attributes-aria-colindex--f51cac98fe.md) · [ARIA: aria-describedby attribute](Web-Accessibility-ARIA-Reference-Attributes-aria-describedby--20de86174b.md) · [ARIA: aria-expanded attribute](Web-Accessibility-ARIA-Reference-Attributes-aria-expanded--f570bf8730.md) · [ARIA: aria-readonly attribute](Web-Accessibility-ARIA-Reference-Attributes-aria-readonly--7bc5c05aac.md) · [ARIA: aria-rowcount attribute](Web-Accessibility-ARIA-Reference-Attributes-aria-rowcount--952aad8895.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Roles/gridcell_role) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/accessibility/aria/reference/roles/gridcell_role/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/accessibility/aria/reference/roles/gridcell_role/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `aria-role`
- spec-urls: `https://w3c.github.io/aria/#gridcell`

## Reference text

The `gridcell` role is used to make a cell in a [grid](Web-Accessibility-ARIA-Reference-Roles-grid_role--d968c0cc6b.md) or [treegrid](Web-Accessibility-ARIA-Reference-Roles-treegrid_role--ef6a9d10e6.md). It is intended to mimic the functionality of the HTML [td](../web-html/Web-HTML-Reference-Elements-td--c2b3782eca.md) element for table-style grouping of information.

```html
<div role="gridcell">Potato</div>
<div role="gridcell">Cabbage</div>
<div role="gridcell">Onion</div>
```

Elements that have `role="gridcell"` applied to them must be the child of an element with a role of [`row`](Web-Accessibility-ARIA-Reference-Roles-row_role--28119c0489.md).

```html
<div role="row">
  <div role="gridcell">Jane</div>
  <div role="gridcell">Smith</div>
  <div role="gridcell">496-619-5098</div>
  …
</div>
```

The first rule of ARIA is if a native HTML element or attribute has the semantics and behavior you require, use it instead of re-purposing an element and adding ARIA. Instead use the HTML [td](../web-html/Web-HTML-Reference-Elements-td--c2b3782eca.md) element:

```html
<td>Potato</td>
<td>Cabbage</td>
<td>Onion</td>
```

## Description

### gridcells with dynamically added, hidden, or removed rows and columns

Any element with a `role="gridcell"` applied to it should use ARIA to describe its order in the table-style grouping, provided the table, grid, or treegrid has the ability to have rows and/or columns dynamically added, hidden, or removed.

Use [`aria-colindex`](Web-Accessibility-ARIA-Reference-Attributes-aria-colindex--f51cac98fe.md) to describe a `gridcell`'s order in the list of columns, and [`aria-rowindex`](Web-Accessibility-ARIA-Reference-Attributes-aria-rowindex--55ce69b968.md) to describe a gridcell's order in the list of rows. Use [`aria-colcount`](Web-Accessibility-ARIA-Reference-Attributes-aria-colcount--c923bfa27b.md) and [`aria-rowcount`](Web-Accessibility-ARIA-Reference-Attributes-aria-rowcount--952aad8895.md) on the parent element with [`role="grid"`](Web-Accessibility-ARIA-Reference-Roles-grid_role--d968c0cc6b.md) applied to it to set the total number of columns or rows.

This sample code demonstrates a table-style grouping of information where the third and fourth columns have been removed. [`aria-colindex`](Web-Accessibility-ARIA-Reference-Attributes-aria-colindex--f51cac98fe.md) is being used to describe the rows' position and allows a person using assistive technology to infer that certain rows have been removed:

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

### Describing the position of gridcells when the overall structure is unknown

In situations where the table-style grouping of content does not provide information about the columns and rows, gridcells must have their positions programmatically described by using [`aria-describedby`](Web-Accessibility-ARIA-Reference-Attributes-aria-describedby--20de86174b.md). The [`id`](../web-html/Web-HTML-Reference-Global_attributes-id--d3003a89cd.md)s provided for `aria-describedby` should correspond to parent elements intended to be the rows and columns.

By referencing the parent elements with roles of [`rowheader`](Web-Accessibility-ARIA-Reference-Roles-rowheader_role--014615a001.md) or [`columnheader`](Web-Accessibility-ARIA-Reference-Roles-columnheader_role--ac4bf819f3.md) applied to them via `aria-describedby`, it allows assistive technology to understand the position and relationship of the `gridcell` element to the rest of the table-style grouping of content.

### Interactive grids and treegrids

#### Editable cells

Both `<td>` elements and elements with a role of `gridcell` applied to them can be made editable, mimicking functionality similar to editing a spreadsheet. This is done by applying the HTML [`contenteditable` attribute](../web-html/Web-HTML-Reference-Global_attributes-contenteditable--8a9e5574e9.md).

```html
<td contenteditable="true">Notes</td>

<div role="gridcell" contenteditable="true">Item cost</div>
```

`contenteditable` will make the element it is applied to focusable via the <kbd>Tab</kbd> key. If a gridcell is conditionally toggled into a state where editing is prohibited, toggle [`aria-readonly`](Web-Accessibility-ARIA-Reference-Attributes-aria-readonly--7bc5c05aac.md) on the gridcell element.

#### Expandable cells

In a [treegrid](Web-Accessibility-ARIA-Reference-Roles-treegrid_role--ef6a9d10e6.md), gridcells may indicate expansion and collapse by toggling the [`aria-expanded`](Web-Accessibility-ARIA-Reference-Attributes-aria-expanded--f570bf8730.md) attribute. Note that if this attribute is provided, it applies only to the individual gridcell, not the container row. The main use case is pivot tables, where you present grouped data in a hierarchical fashion.

### Associated WAI-ARIA roles, states, and properties

- `grid`
  - : Communicates that a parent element is a table or tree style grouping of information.
- `row`
  - : Required to communicate the `gridcell` is part of a row of a table-style grouping of information.
- `columnheader`
  - : Specifies which element is the associated column header.
- [`aria-colindex`](Web-Accessibility-ARIA-Reference-Attributes-aria-colindex--f51cac98fe.md)
  - : Identifies the position of an element in relation to the rest of the table-style grouping of information's columns.
- `rowheader`
  - : Specifies which element is the associated row header.
- [`aria-rowindex`](Web-Accessibility-ARIA-Reference-Attributes-aria-rowindex--55ce69b968.md)
  - : Identifies the position of an element in relation to the rest of the table-style grouping of information's rows.

### Examples

The following example creates a table-style grouping of information:

```html
<h3 id="table-title">Jovian gas giant planets</h3>
<div role="grid" aria-describedby="table-title">
  <div role="rowgroup">
    <div role="row">
      <div role="columnheader">Name</div>
      <div role="columnheader">Diameter (km)</div>
      <div role="columnheader">Length of day (hours)</div>
      <div role="columnheader">Distance from Sun (10<sup>6</sup>km)</div>
      <div role="columnheader">Number of moons</div>
    </div>
  </div>
  <div role="rowgroup">
    <div role="row">
      <div role="gridcell">Jupiter</div>
      <div role="gridcell">142,984</div>
      <div role="gridcell">9.9</div>
      <div role="gridcell">778.6</div>
      <div role="gridcell">67</div>
    </div>
  </div>
  <div role="rowgroup">
    <div role="row">
      <div role="gridcell">Saturn</div>
      <div role="gridcell">120,536</div>
      <div role="gridcell">10.7</div>
      <div role="gridcell">1433.5</div>
      <div role="gridcell">62</div>
    </div>
  </div>
</div>
```

## Accessibility concerns

Support for `gridcell` and certain `gridcell` related ARIA roles and properties have poor support with assistive technologies. If at all possible, use [HTML table markup](../web-html/Web-HTML-Reference-Elements-table--70dc05a810.md) in their place.

## Best practices

The first rule of ARIA is: if a native HTML element or attribute has the semantics and behavior you require, use it instead of re-purposing an element and adding an ARIA role, state or property to make it accessible. As such, it is recommended to use [native HTML table markup](../web-html/Web-HTML-Reference-Elements-table--70dc05a810.md) instead of recreating a table's form and functionality with ARIA and JavaScript.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Roles/gridcell_role)

## See also

- [The Table element](../web-html/Web-HTML-Reference-Elements-table--70dc05a810.md)
- [ARIA: Grid role](Web-Accessibility-ARIA-Reference-Roles-grid_role--d968c0cc6b.md)
- [The Table row element](../web-html/Web-HTML-Reference-Elements-tr--dc4f21adb3.md)
- [ARIA: row role](Web-Accessibility-ARIA-Reference-Roles-row_role--28119c0489.md)
- [ARIA: rowgroup role](Web-Accessibility-ARIA-Reference-Roles-rowgroup_role--5d4de7abf7.md)
- [The Table header element](../web-html/Web-HTML-Reference-Elements-th--70adc90eee.md)
- [The Table Data Cell element](../web-html/Web-HTML-Reference-Elements-td--c2b3782eca.md)
