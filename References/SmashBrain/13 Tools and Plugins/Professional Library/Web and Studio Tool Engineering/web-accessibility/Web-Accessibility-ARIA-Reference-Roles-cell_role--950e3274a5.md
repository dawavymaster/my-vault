---
title: 'MDN — ARIA: cell role'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Roles/cell_role
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 7602629b04061aed5021dcfb4894546f0cb3cb56f2e29db1a2694921f1013d97
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 1510
---

# MDN — ARIA: cell role

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [HTML table basics](../learn_web_development/Learn_web_development-Core-Structuring_content-HTML_table_basics--3e6b0fe439.md) · [HTML table accessibility](../learn_web_development/Learn_web_development-Core-Structuring_content-Table_accessibilit--0dd536a691.md) · [ARIA: aria-colindex attribute](Web-Accessibility-ARIA-Reference-Attributes-aria-colindex--f51cac98fe.md) · [ARIA: aria-colspan attribute](Web-Accessibility-ARIA-Reference-Attributes-aria-colspan--69c2d62d9f.md) · [ARIA: aria-rowindex attribute](Web-Accessibility-ARIA-Reference-Attributes-aria-rowindex--55ce69b968.md) · [ARIA: aria-rowspan attribute](Web-Accessibility-ARIA-Reference-Attributes-aria-rowspan--ddc24ac108.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Roles/cell_role) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/accessibility/aria/reference/roles/cell_role/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/accessibility/aria/reference/roles/cell_role/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `aria-role`
- spec-urls: `['https://w3c.github.io/aria/#cell', 'https://www.w3.org/WAI/ARIA/apg/patterns/table/examples/table/']`

## Reference text

The `cell` value of the ARIA _role_ attribute identifies an element as being a cell in a tabular container that does not contain column or row header information. To be supported, the cell must be nested in an element with the role of `row`.

```html
<div role="row">
  <span role="cell">France</span>
  <span role="cell">67 million</span>
</div>
```

A better, more semantic way of writing the cells above would be to use the semantic [`<td>`](../web-html/Web-HTML-Reference-Elements-td--c2b3782eca.md) element.

```html
<tr role="row">
  <td role="cell">France</td>
  <td role="cell">67 million</td>
</tr>
```

## Description

The element with `role="cell"` is a cell within a row, optionally within a [`rowgroup`](Web-Accessibility-ARIA-Reference-Roles-rowgroup_role--5d4de7abf7.md), within a [`table`](Web-Accessibility-ARIA-Reference-Roles-table_role--996ec572ff.md). If the cell is in a [`grid`](Web-Accessibility-ARIA-Reference-Roles-grid_role--d968c0cc6b.md) or [`treegrid`](Web-Accessibility-ARIA-Reference-Roles-treegrid_role--ef6a9d10e6.md), opt for [`gridcell`](Web-Accessibility-ARIA-Reference-Roles-gridcell_role--9bf391e278.md). Using native HTML [td](../web-html/Web-HTML-Reference-Elements-td--c2b3782eca.md) elements, whenever possible, is strongly encouraged.

Each element with `role="cell"` MUST be nested in a container element with [`role="row"`](Web-Accessibility-ARIA-Reference-Roles-row_role--28119c0489.md). That row, in turn, can be nested within an element with [`role="rowgroup"`](Web-Accessibility-ARIA-Reference-Roles-rowgroup_role--5d4de7abf7.md), and should be nested within a `grid`, `table` or `treegrid`. If a cell contains column or row header information, use the `columnheader` or `rowheader` roles, respectively. If the cell does not contain header information and is nested in a `grid` or `treegrid`, the role of `gridcell` may be more appropriate.

A cell can contain a number of property attributes clarifying the cell's position within the tabular data structure, including [`aria-colindex`](Web-Accessibility-ARIA-Reference-Attributes-aria-colindex--f51cac98fe.md), [`aria-colspan`](Web-Accessibility-ARIA-Reference-Attributes-aria-colspan--69c2d62d9f.md), [`aria-rowindex`](Web-Accessibility-ARIA-Reference-Attributes-aria-rowindex--55ce69b968.md), and [`aria-rowspan`](Web-Accessibility-ARIA-Reference-Attributes-aria-rowspan--ddc24ac108.md).

> [!NOTE]
> Using the native HTML table element ([table](../web-html/Web-HTML-Reference-Elements-table--70dc05a810.md)) element, along with the table row element ([tr](../web-html/Web-HTML-Reference-Elements-tr--dc4f21adb3.md)), and table cell element ([td](../web-html/Web-HTML-Reference-Elements-td--c2b3782eca.md)), whenever possible, is strongly encouraged.

### Associated WAI-ARIA roles, states, and properties

#### Context roles

- [role="row"](Web-Accessibility-ARIA-Reference-Roles-row_role--28119c0489.md)
  - : An element with `role="row"` is a row of cells within a tabular structure. A row contains one or more cells, grid cells, column headers, or row headers within a [`grid`](Web-Accessibility-ARIA-Reference-Roles-grid_role--d968c0cc6b.md), [`table`](Web-Accessibility-ARIA-Reference-Roles-table_role--996ec572ff.md) or `treegrid`, and optionally within a [`rowgroup`](Web-Accessibility-ARIA-Reference-Roles-rowgroup_role--5d4de7abf7.md).
- [role="rowgroup"](Web-Accessibility-ARIA-Reference-Roles-rowgroup_role--5d4de7abf7.md)
  - : `Row` is a required cell parent. `Rowgroup` is an optional contextual row parent. It establishes a relationship between descendant rows. It is a structural equivalent to the [`thead`](../web-html/Web-HTML-Reference-Elements-thead--39c072ad44.md), [`tfoot`](../web-html/Web-HTML-Reference-Elements-tfoot--8a0d8d2da3.md), and [`tbody`](../web-html/Web-HTML-Reference-Elements-tbody--2055da80f5.md) elements in an [HTML `table`](../learn_web_development/Learn_web_development-Core-Structuring_content-HTML_table_basics--3e6b0fe439.md) element.
- [role="table"](Web-Accessibility-ARIA-Reference-Roles-table_role--996ec572ff.md)
  - : One of the three possible contexts (along with `grid` and `treegrid`) in which you'll find a row containing cells. Table identifies the cell as being part of a non-interactive table structure containing data arranged in rows and columns, similar to the native HTML [`<table>`](../web-html/Web-HTML-Reference-Elements-table--70dc05a810.md) element.
- [role="grid"](Web-Accessibility-ARIA-Reference-Roles-grid_role--d968c0cc6b.md)
  - : One of the three possible contexts (along with `table` and `treegrid`) in which you'll find a row containing `cells` and `gridcells`. `Grid` identifies a cell as being part of a possibly interactive table structure containing data arranged in rows and columns, similar to the native [`<table>`](../web-html/Web-HTML-Reference-Elements-table--70dc05a810.md) HTML element.
- [role="treegrid"](Web-Accessibility-ARIA-Reference-Roles-treegrid_role--ef6a9d10e6.md)
  - : Similar to a grid, but with rows that can be expanded and collapsed in the same manner as for a tree.

#### Subclass roles

- [role="gridcell"](Web-Accessibility-ARIA-Reference-Roles-gridcell_role--9bf391e278.md)
  - : A cell in a row within a `grid` or `treegrid`.
- [role="columnheader"](Web-Accessibility-ARIA-Reference-Roles-columnheader_role--ac4bf819f3.md)
  - : A header cell that is the structural equivalent of the HTML [`<th>`](../web-html/Web-HTML-Reference-Elements-th--70adc90eee.md) element with a column scope. Unlike a plain cell, the `columnheader` role establishes a relationship between it and all cells in the corresponding column.
- [role="rowheader"](Web-Accessibility-ARIA-Reference-Roles-rowheader_role--014615a001.md)
  - : A header cell that is the structural equivalent of the HTML [`<th>`](../web-html/Web-HTML-Reference-Elements-th--70adc90eee.md) element with a row scope. Unlike a plain cell, the `rowheader` role establishes a relationship between it and all cells in the corresponding row.

#### States and properties

- [`aria-colspan`](Web-Accessibility-ARIA-Reference-Attributes-aria-colspan--69c2d62d9f.md)
  - : Similar to the HTML [`<th>`](../web-html/Web-HTML-Reference-Elements-th--70adc90eee.md) and [`<td>` colspan attribute](../web-html/Web-HTML-Reference-Elements-td--c2b3782eca.md), it defines the number of columns spanned by the cell.
- [`aria-rowspan`](Web-Accessibility-ARIA-Reference-Attributes-aria-rowspan--ddc24ac108.md)
  - : Similar to the HTML [`<th>`](../web-html/Web-HTML-Reference-Elements-th--70adc90eee.md) and [`<td>` rowspan attribute](../web-html/Web-HTML-Reference-Elements-td--c2b3782eca.md), it defines the number of rows spanned by the cell.
- [`aria-colindex`](Web-Accessibility-ARIA-Reference-Attributes-aria-colindex--f51cac98fe.md) attribute
  - : The `aria-colindex` attribute is only needed if columns are hidden from the DOM. The attribute takes as its value an integer between 1 and the total number of columns within the `table`, `grid` or `treegrid`. The `aria-colindex` defines an element's column index or position with respect to the total number of columns within a row. If all the columns are in the DOM, this attribute is not necessary.
- [`aria-rowindex`](Web-Accessibility-ARIA-Reference-Attributes-aria-rowindex--55ce69b968.md) attribute
  - : The `aria-rowindex` attribute is only needed if rows are hidden from the DOM, to indicate which row, in the list of total rows, the current cell is in. The attribute, takes as its value an integer between 1 and the total number of rows within the table, grid, or treegrid, indicating the position, or index, of the cell. For example, a cell in the first row of the first header would likely have `aria-rowindex="1"` set, and cells in row 47 would have `aria-rowindex="47"`, if `aria-rowindex` were needed due to not all rows being in the DOM. If the rows that are visible are contiguous, and there are no cells with a `colspan` or `rowspan` greater than one, this property can be added to the parent rows instead of all the rows' cells.

### Keyboard interactions

None.

### Required JavaScript features

The first rule of ARIA use is if you can use a native feature with the semantics and behavior you require already built in, instead of repurposing an element and **adding** an ARIA role, state or property to make it accessible, then do so. Employ the HTML [`<td>`](../web-html/Web-HTML-Reference-Elements-td--c2b3782eca.md) element instead of the ARIA role of `cell` whenever possible.

## Examples

```html
<div
  role="table"
  aria-label="Semantic Elements"
  aria-describedby="semantic_elements_table_desc"
  aria-rowcount="81">
  <div id="semantic_elements_table_desc">
    Semantic Elements to use instead of ARIA's roles
  </div>
  <div role="rowgroup">
    <div role="row">
      <span role="columnheader" aria-sort="none" aria-rowindex="1"
        >ARIA Role</span
      >
      <span role="columnheader" aria-sort="none" aria-rowindex="1"
        >Semantic Element</span
      >
    </div>
  </div>
  <div role="rowgroup">
    <div role="row">
      <span role="cell" aria-rowindex="11">header</span>
      <span role="cell" aria-rowindex="11">h1</span>
    </div>
    <div role="row">
      <span role="cell" aria-rowindex="16">header</span>
      <span role="cell" aria-rowindex="16">h6</span>
    </div>
    <div role="row">
      <span role="cell" aria-rowindex="18">rowgroup</span>
      <span role="cell" aria-rowindex="18">thead</span>
    </div>
    <div role="row">
      <span role="cell" aria-rowindex="24">term</span>
      <span role="cell" aria-rowindex="24">dt</span>
    </div>
  </div>
</div>
```

The above is a non-semantic ARIA table with five of 81 rows present in the DOM: one within a table header and four rows within the table body. Because not all the rows are in the DOM, we've included the `aria-rowindex` property on every cell. If no cells spanned more than one row or column, the `aria-rowindex` could have been placed on the row rather than the row's individual cells.

## Best practices

Only use [table](../web-html/Web-HTML-Reference-Elements-table--70dc05a810.md), [tbody](../web-html/Web-HTML-Reference-Elements-tbody--2055da80f5.md), [thead](../web-html/Web-HTML-Reference-Elements-thead--39c072ad44.md), [tr](../web-html/Web-HTML-Reference-Elements-tr--dc4f21adb3.md), [th](../web-html/Web-HTML-Reference-Elements-th--70adc90eee.md), [td](../web-html/Web-HTML-Reference-Elements-td--c2b3782eca.md), etc., for data table structure. You can add ARIA roles to ensure accessibility should the native semantics of the table be removed, such as with CSS. A relevant use case for the ARIA table role is when the native semantics of a table are overridden by [CSS's display property, such as by display: grid](../web-css/Web-CSS-Reference-Properties-display--50b77cc262.md). In this case, you can use the ARIA table roles to add the semantics back in.

```html
<table
  role="table"
  aria-label="Semantic Elements"
  aria-describedby="semantic_elements_table_desc"
  aria-rowcount="81">
  <caption id="semantic_elements_table_desc">
    Semantic Elements to use instead of ARIA's roles
  </caption>
  <thead role="rowgroup">
    <tr role="row">
      <th role="columnheader" aria-sort="none" aria-rowindex="1">ARIA Role</th>
      <th role="columnheader" aria-sort="none" aria-rowindex="1">
        Semantic Element
      </th>
    </tr>
  </thead>
  <tbody role="rowgroup">
    <tr role="row">
      <td role="cell" aria-rowindex="11">header</td>
      <td role="cell" aria-rowindex="11">h1</td>
    </tr>
    <tr role="row">
      <td role="cell" aria-rowindex="16">header</td>
      <td role="cell" aria-rowindex="16">h6</td>
    </tr>
    <tr role="row">
      <td role="cell" aria-rowindex="18">rowgroup</td>
      <td role="cell" aria-rowindex="18">thead</td>
    </tr>
    <tr role="row">
      <td role="cell" aria-rowindex="24">term</td>
      <td role="cell" aria-rowindex="24">dt</td>
    </tr>
  </tbody>
</table>
```

Above is the semantic way of writing a table. The ARIA roles are not necessary if the native semantics of the table, and therefore the table rows, have not been altered, such as through [the display property](../web-css/Web-CSS-Reference-Properties-display--50b77cc262.md).

### Added benefits

When applied to a [td](../web-html/Web-HTML-Reference-Elements-td--c2b3782eca.md), it returns cell semantics to the element in case the semantics were removed, such as with `display: grid;`.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Roles/cell_role)

## See also

- [`role="row"`](Web-Accessibility-ARIA-Reference-Roles-row_role--28119c0489.md)
- [`role="gridcell"`](Web-Accessibility-ARIA-Reference-Roles-gridcell_role--9bf391e278.md)
- [HTML `<td>` element](../web-html/Web-HTML-Reference-Elements-td--c2b3782eca.md)
- [HTML `<th>` element](../web-html/Web-HTML-Reference-Elements-th--70adc90eee.md)
- [Learn: HTML table accessibility](../learn_web_development/Learn_web_development-Core-Structuring_content-Table_accessibilit--0dd536a691.md)
- [Learn: HTML table basics](../learn_web_development/Learn_web_development-Core-Structuring_content-HTML_table_basics--3e6b0fe439.md)
