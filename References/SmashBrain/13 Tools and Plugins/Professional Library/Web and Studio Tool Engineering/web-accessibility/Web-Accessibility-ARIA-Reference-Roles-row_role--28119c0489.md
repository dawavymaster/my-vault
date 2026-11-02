---
title: 'MDN — ARIA: row role'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Roles/row_role
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: d707ee89a33cc816d200fc6fc86225228e3b8629acef7c0c68717644b287435b
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 1729
---

# MDN — ARIA: row role

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [ARIA: aria-colindex attribute](Web-Accessibility-ARIA-Reference-Attributes-aria-colindex--f51cac98fe.md) · [ARIA: aria-expanded attribute](Web-Accessibility-ARIA-Reference-Attributes-aria-expanded--f570bf8730.md) · [ARIA: aria-level attribute](Web-Accessibility-ARIA-Reference-Attributes-aria-level--9c26ef0473.md) · [ARIA: aria-rowindex attribute](Web-Accessibility-ARIA-Reference-Attributes-aria-rowindex--55ce69b968.md) · [ARIA: aria-selected attribute](Web-Accessibility-ARIA-Reference-Attributes-aria-selected--8cf81b0548.md) · [ARIA: cell role](Web-Accessibility-ARIA-Reference-Roles-cell_role--950e3274a5.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Roles/row_role) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/accessibility/aria/reference/roles/row_role/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/accessibility/aria/reference/roles/row_role/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `aria-role`
- spec-urls: `['https://w3c.github.io/aria/#row', 'https://www.w3.org/WAI/ARIA/apg/patterns/table/examples/table/']`

## Reference text

An element with `role="row"` is a row of cells within a tabular structure. A row contains one or more cells, grid cells or column headers, and possibly a row header, within a [`grid`](Web-Accessibility-ARIA-Reference-Roles-grid_role--d968c0cc6b.md), [`table`](Web-Accessibility-ARIA-Reference-Roles-table_role--996ec572ff.md) or [`treegrid`](Web-Accessibility-ARIA-Reference-Roles-treegrid_role--ef6a9d10e6.md), and optionally within a [`rowgroup`](Web-Accessibility-ARIA-Reference-Roles-rowgroup_role--5d4de7abf7.md).

```html
<div
  role="table"
  aria-label="Populations"
  aria-describedby="country_population_desc">
  <div id="country_population_desc">World Populations by Country</div>
  <div role="rowgroup">
    <div role="row">
      <span role="columnheader" aria-sort="descending">Country</span>
      <span role="columnheader" aria-sort="none">Population</span>
    </div>
  </div>
  <div role="rowgroup">
    <div role="row">
      <span role="cell">Finland</span>
      <span role="cell">5.5 million</span>
    </div>
    <div role="row">
      <span role="cell">France</span>
      <span role="cell">67 million</span>
    </div>
  </div>
</div>
```

## Description

The element with `role="row"` is a row within a [`grid`](Web-Accessibility-ARIA-Reference-Roles-grid_role--d968c0cc6b.md), [`table`](Web-Accessibility-ARIA-Reference-Roles-table_role--996ec572ff.md), or [`treegrid`](Web-Accessibility-ARIA-Reference-Roles-treegrid_role--ef6a9d10e6.md), and optionally within a [`rowgroup`](Web-Accessibility-ARIA-Reference-Roles-rowgroup_role--5d4de7abf7.md) that contains one or more [`cell`](Web-Accessibility-ARIA-Reference-Roles-cell_role--950e3274a5.md), [`gridcell`](Web-Accessibility-ARIA-Reference-Roles-gridcell_role--9bf391e278.md), [`columnheader`](Web-Accessibility-ARIA-Reference-Roles-columnheader_role--ac4bf819f3.md), or [`rowheader`](Web-Accessibility-ARIA-Reference-Roles-rowheader_role--014615a001.md) elements within a static tabular structure. Using native [HTML `<tr>`](../web-html/Web-HTML-Reference-Elements-tr--dc4f21adb3.md) elements, whenever possible, is strongly encouraged.

To create an ARIA row, add `role="row"` to the container element. That row should be nested within a grid, table or treegrid. A group of rows can be nested within a grid, table or treegrid directly, or within a rowgroup in one of those containers. Each row contains child cells. These cells can be of different types, depending on whether they are column or row headers, or grid or regular cells.

A row can contain a number of attributes clarifying the row's role, including [`aria-colindex`](Web-Accessibility-ARIA-Reference-Attributes-aria-colindex--f51cac98fe.md), [`aria-level`](Web-Accessibility-ARIA-Reference-Attributes-aria-level--9c26ef0473.md), [`aria-rowindex`](Web-Accessibility-ARIA-Reference-Attributes-aria-rowindex--55ce69b968.md), and [`aria-selected`](Web-Accessibility-ARIA-Reference-Attributes-aria-selected--8cf81b0548.md).

If the row is within a treegrid, rows can include the [`aria-expanded`](Web-Accessibility-ARIA-Reference-Attributes-aria-expanded--f570bf8730.md) attribute, using the attribute to indicate the present status. This is not the case for an ordinary table or grid, in which the `aria-expanded` attribute is not present.

To create an interactive widget that has a tabular structure, use the grid pattern instead. If the interaction provides for the selection state of individual cells, if left to right and top to bottom navigation is provided, or if the user interface allows the rearranging of cell order or otherwise changing individual cell order such as through drag and drop, use [grid](Web-Accessibility-ARIA-Reference-Roles-grid_role--d968c0cc6b.md) or [treegrid](Web-Accessibility-ARIA-Reference-Roles-treegrid_role--ef6a9d10e6.md) instead.

> [!NOTE]
> Using the native HTML table element ([table](../web-html/Web-HTML-Reference-Elements-table--70dc05a810.md)) along with the table row element ([tr](../web-html/Web-HTML-Reference-Elements-tr--dc4f21adb3.md)) whenever possible is strongly encouraged.

### Associated WAI-ARIA roles, states, and properties

#### Context roles

- [role="rowgroup"](Web-Accessibility-ARIA-Reference-Roles-rowgroup_role--5d4de7abf7.md)
  - : An optional contextual row parent, it establishes a relationship between descendant rows. It is a structural equivalent to the thead, tfoot, and tbody elements in an HTML table element.
- [role="table"](Web-Accessibility-ARIA-Reference-Roles-table_role--996ec572ff.md)
  - : One of the three possible contexts (along with grid and treegrid) in which you'll find a row, it identifies the row as being part of a non-interactive table structure containing data arranged in rows and columns, similar to the native [table](../web-html/Web-HTML-Reference-Elements-table--70dc05a810.md) HTML element.
- [role="grid"](Web-Accessibility-ARIA-Reference-Roles-grid_role--d968c0cc6b.md)
  - : One of the three possible contexts (along with table and treegrid) in which you'll find a row, it identifies the row as being part of a non-interactive table structure containing data arranged in rows and columns, similar to the native [table](../web-html/Web-HTML-Reference-Elements-table--70dc05a810.md) HTML element.
- [role="treegrid"](Web-Accessibility-ARIA-Reference-Roles-treegrid_role--ef6a9d10e6.md)
  - : Similar to a grid, but with rows that can be expanded and collapsed in the same manner as for a tree.

#### Descendant roles

- [role="cell"](Web-Accessibility-ARIA-Reference-Roles-cell_role--950e3274a5.md)
  - : A cell in a row within a tabular container.
- [role="gridcell"](Web-Accessibility-ARIA-Reference-Roles-gridcell_role--9bf391e278.md)
  - : A cell in a row within a grid or treegrid.
- [role="columnheader"](Web-Accessibility-ARIA-Reference-Roles-columnheader_role--ac4bf819f3.md)
  - : A header cell that is the structural equivalent of the HTML [th](../web-html/Web-HTML-Reference-Elements-th--70adc90eee.md) element with a column scope ([&lt;code&gt;&lt;tr scope="col"&gt;&lt;/code&gt;](../web-html/Web-HTML-Reference-Elements-tr--dc4f21adb3.md)). Unlike a plain cell, the columnheader role establishes a relationship between it and all cells in the corresponding column.
- [role="rowheader"](Web-Accessibility-ARIA-Reference-Roles-rowheader_role--014615a001.md)
  - : A header cell that is the structural equivalent of the HTML [th](../web-html/Web-HTML-Reference-Elements-th--70adc90eee.md) element with a row scope ([&lt;code&gt;&lt;tr scope="row"&gt;&lt;/code&gt;](../web-html/Web-HTML-Reference-Elements-tr--dc4f21adb3.md)). Unlike a plain cell, the rowheader role establishes a relationship between it and all cells in the corresponding row.

#### States and properties

- [`aria-expanded`](Web-Accessibility-ARIA-Reference-Attributes-aria-expanded--f570bf8730.md) state
  - : The `aria-expanded` attribute, which defines the state of the row, can take one of three values, or be omitted:
    - `aria-expanded="true"`: Row is currently expanded.
    - `aria-expanded="false"`: Row is currently collapsed.
    - `aria-expanded="undefined"` or the attribute is missing: The row is neither expandable nor collapsible.

    If the element with the `aria-expanded` attribute controls the expansion of another grouping container that is not 'owned by' the element, the author **should** reference the container by using the `aria-controls` attribute.

- [`aria-selected`](Web-Accessibility-ARIA-Reference-Attributes-aria-selected--8cf81b0548.md) state
  - : Only relevant if the row is in an interactive container, such as a grid or treegrid, but not relevant if the row is in a table. The `aria-selected` attribute can take one of three values, or be omitted:
    - `aria-selected="true"`: Row is currently selected
    - `aria-selected="false"`: Row is not currently selected.
    - `aria-selected="undefined"` or the attribute is missing: The row is not selectable.

- [`aria-colindex`](Web-Accessibility-ARIA-Reference-Attributes-aria-colindex--f51cac98fe.md) attribute
  - : The `aria-colindex` attribute is only needed if columns are hidden from the DOM. It is generally placed on row children, rather than on the row itself. If the columns displayed are contiguous, then it can be placed on the row.

    The attribute takes as its value an integer between 1 and the total number of columns within the table, grid or treegrid. When placed on the row, the `aria-colindex` defines an element's column index or position with respect to the total number of columns within a row. For example, in a table with 15 columns, and columns 4, 5, and 6 are in the DOM, `aria-colindex="4"` could be set on every row.

    If the set of columns which is present in the DOM is **not** contiguous, or if there are cells spanning more than one row or column, put the `aria-colindex` on all of the children of each row instead of on the row itself.

    If all the columns are in the DOM, this attribute is not necessary.

- [`aria-rowindex`](Web-Accessibility-ARIA-Reference-Attributes-aria-rowindex--55ce69b968.md) attribute
  - : The `aria-rowindex` attribute is only needed if rows are hidden from the DOM, to indicate which row, in the list of total rows, is being read. The attribute, placed with a unique value on each row, takes as its value an integer between 1 and the total number of rows within the table, grid or treegrid, indicating the position, or index, of each row. For example, if a table has 1,500 rows, but only the header and rows 47 and 52 are in the DOM, `aria-rowindex="1"` would be set on the header row, and `aria-rowindex="47"` and `aria-rowindex="52"` would be set on the 47th and 52nd row, respectively.

    If all the rows are present in the DOM, this attribute is not necessary.

### Keyboard interactions

None.

### Required JavaScript features

None. For sortable columns, see the [`columnheader`](Web-Accessibility-ARIA-Reference-Roles-columnheader_role--ac4bf819f3.md) aria role.

> [!NOTE]
> The first rule of ARIA use is you can use a native feature with the semantics and behavior you require already built in, instead of re-purposing an element and **adding** an ARIA role, state or property to make it accessible, then do so. Employ the HTML [table](../web-html/Web-HTML-Reference-Elements-table--70dc05a810.md) element instead of the ARIA role of table whenever possible.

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
      <span role="columnheader" aria-sort="none">ARIA Role</span>
      <span role="columnheader" aria-sort="none">Semantic Element</span>
    </div>
  </div>
  <div role="rowgroup">
    <div role="row" aria-rowindex="11">
      <span role="cell">header</span>
      <span role="cell">h1</span>
    </div>
    <div role="row" aria-rowindex="16">
      <span role="cell">header</span>
      <span role="cell">h6</span>
    </div>
    <div role="row" aria-rowindex="18">
      <span role="cell">rowgroup</span>
      <span role="cell">thead</span>
    </div>
    <div role="row" aria-rowindex="24">
      <span role="cell">term</span>
      <span role="cell">dt</span>
    </div>
  </div>
</div>
```

The above is a non-semantic ARIA table with five of 81 rows present in the DOM: One within a table header and four rows within the table body. The header row, alone in a header rowgroup, has two column headers. The columns are sortable, but not currently sorted, as indicated by the `aria-sort` property. The table body is in a separate rowgroup, with four rows currently in the DOM. Because not all the rows are in the DOM, we've included the `aria-rowindex` property on every row.

## Best practices

Only use [table](../web-html/Web-HTML-Reference-Elements-table--70dc05a810.md), [tbody](../web-html/Web-HTML-Reference-Elements-tbody--2055da80f5.md), [thead](../web-html/Web-HTML-Reference-Elements-thead--39c072ad44.md), [tr](../web-html/Web-HTML-Reference-Elements-tr--dc4f21adb3.md), [th](../web-html/Web-HTML-Reference-Elements-th--70adc90eee.md), [td](../web-html/Web-HTML-Reference-Elements-td--c2b3782eca.md), etc., for data table structure. You can add these ARIA roles to ensure accessibility should the native semantics of the table be removed, such as with CSS. A relevant use case for the ARIA table role is when the native semantics of a table are overridden by CSS's display property, such as by display: grid. In this case, you can use the ARIA table roles to add the semantics back in.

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
      <th role="columnheader" aria-sort="none">ARIA Role</th>
      <th role="columnheader" aria-sort="none">Semantic Element</th>
    </tr>
  </thead>
  <tbody role="rowgroup">
    <tr role="row" aria-rowindex="11">
      <td role="cell">header</td>
      <td role="cell">h1</td>
    </tr>
    <tr role="row" aria-rowindex="16">
      <td role="cell">header</td>
      <td role="cell">h6</td>
    </tr>
    <tr role="row" aria-rowindex="18">
      <td role="cell">rowgroup</td>
      <td role="cell">thead</td>
    </tr>
    <tr role="row" aria-rowindex="24">
      <td role="cell">term</td>
      <td role="cell">dt</td>
    </tr>
  </tbody>
</table>
```

Above is the semantic way of writing a table. The ARIA roles are only necessary if the native semantics of the table, and therefore the table rows, are obliterated, such as via setting the [display property to flex or grid](../web-css/Web-CSS-Reference-Properties-display--50b77cc262.md).

### Added benefits

none

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Roles/row_role)

## See also

- The HTML [&lt;code&gt;&lt;tr&gt;&lt;/code&gt; table row](../web-html/Web-HTML-Reference-Elements-tr--dc4f21adb3.md) element
- [table](../web-html/Web-HTML-Reference-Elements-table--70dc05a810.md)
- [The `rowgroup` role](Web-Accessibility-ARIA-Reference-Roles-rowgroup_role--5d4de7abf7.md)
- [The `table` role](Web-Accessibility-ARIA-Reference-Roles-table_role--996ec572ff.md)
- [The `grid` role](Web-Accessibility-ARIA-Reference-Roles-grid_role--d968c0cc6b.md)
- [The `treegrid` role](Web-Accessibility-ARIA-Reference-Roles-treegrid_role--ef6a9d10e6.md)
- [The `cell` role](Web-Accessibility-ARIA-Reference-Roles-cell_role--950e3274a5.md)
- [The `gridcell` role](Web-Accessibility-ARIA-Reference-Roles-gridcell_role--9bf391e278.md)
- [The `columnheader` role](Web-Accessibility-ARIA-Reference-Roles-columnheader_role--ac4bf819f3.md)
- [The `rowheader` role](Web-Accessibility-ARIA-Reference-Roles-rowheader_role--014615a001.md)
