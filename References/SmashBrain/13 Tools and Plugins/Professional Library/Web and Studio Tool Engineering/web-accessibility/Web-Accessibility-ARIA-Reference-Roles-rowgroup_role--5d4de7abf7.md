---
title: 'MDN — ARIA: rowgroup role'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Roles/rowgroup_role
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 8480c3da023ede2a07d9680c26cc3b795fdb91f2eaf7fbfc263ebca489a217e9
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 852
---

# MDN — ARIA: rowgroup role

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [ARIA: aria-rowindex attribute](Web-Accessibility-ARIA-Reference-Attributes-aria-rowindex--55ce69b968.md) · [ARIA: aria-sort attribute](Web-Accessibility-ARIA-Reference-Attributes-aria-sort--75bff3d5aa.md) · [ARIA: cell role](Web-Accessibility-ARIA-Reference-Roles-cell_role--950e3274a5.md) · [ARIA: columnheader role](Web-Accessibility-ARIA-Reference-Roles-columnheader_role--ac4bf819f3.md) · [ARIA: grid role](Web-Accessibility-ARIA-Reference-Roles-grid_role--d968c0cc6b.md) · [ARIA: gridcell role](Web-Accessibility-ARIA-Reference-Roles-gridcell_role--9bf391e278.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Roles/rowgroup_role) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/accessibility/aria/reference/roles/rowgroup_role/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/accessibility/aria/reference/roles/rowgroup_role/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `aria-role`
- spec-urls: `https://w3c.github.io/aria/#rowgroup`

## Reference text

An element with `role="rowgroup"` is a group of [rows](Web-Accessibility-ARIA-Reference-Roles-row_role--28119c0489.md) within a tabular structure. A `rowgroup` contains one or more rows of [cells](Web-Accessibility-ARIA-Reference-Roles-cell_role--950e3274a5.md), [grid cells](Web-Accessibility-ARIA-Reference-Roles-gridcell_role--9bf391e278.md), [column headers](Web-Accessibility-ARIA-Reference-Roles-columnheader_role--ac4bf819f3.md), or [row headers](Web-Accessibility-ARIA-Reference-Roles-rowheader_role--014615a001.md) within a [`grid`](Web-Accessibility-ARIA-Reference-Roles-grid_role--d968c0cc6b.md), [`table`](Web-Accessibility-ARIA-Reference-Roles-table_role--996ec572ff.md) or [`treegrid`](Web-Accessibility-ARIA-Reference-Roles-treegrid_role--ef6a9d10e6.md).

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

`Rowgroup` establishes a relationship between owned row elements and is a structural equivalent to the [thead](../web-html/Web-HTML-Reference-Elements-thead--39c072ad44.md), [tfoot](../web-html/Web-HTML-Reference-Elements-tfoot--8a0d8d2da3.md) and [tbody](../web-html/Web-HTML-Reference-Elements-tbody--2055da80f5.md) elements in HTML. There is, however, no differentiation between different types of row groups. Their elements must be contained in, or owned by, elements with either the [table](Web-Accessibility-ARIA-Reference-Roles-table_role--996ec572ff.md) or [grid](Web-Accessibility-ARIA-Reference-Roles-grid_role--d968c0cc6b.md) role. Using the native [thead](../web-html/Web-HTML-Reference-Elements-thead--39c072ad44.md), [tfoot](../web-html/Web-HTML-Reference-Elements-tfoot--8a0d8d2da3.md) and [tbody](../web-html/Web-HTML-Reference-Elements-tbody--2055da80f5.md) HTML elements, whenever possible, is strongly encouraged.

To create an ARIA table header, table footer or table body, add `role="rowgroup"` to the element. That rowgroup should be nested within a grid, table or treegrid, encompassing a group of one or more rows. Each row, in turn, contains child cells. These cells can be of different types, depending on whether they are column or row headers, or plain or grid cells.

> [!NOTE]
> Using the native HTML table element ([table](../web-html/Web-HTML-Reference-Elements-table--70dc05a810.md)) along with the table header ([thead](../web-html/Web-HTML-Reference-Elements-thead--39c072ad44.md)), footer ([tfoot](../web-html/Web-HTML-Reference-Elements-tfoot--8a0d8d2da3.md)), and body ([tbody](../web-html/Web-HTML-Reference-Elements-tbody--2055da80f5.md)) elements whenever possible is strongly encouraged.

### Associated WAI-ARIA roles, states, and properties

#### Context roles

- [role="table"](Web-Accessibility-ARIA-Reference-Roles-table_role--996ec572ff.md)
  - : One of the three possible contexts (along with grid and treegrid) in which you'll find a row. It identifies the row as being part of a non-interactive table structure containing data arranged in rows and columns, similar to the native [table](../web-html/Web-HTML-Reference-Elements-table--70dc05a810.md) HTML element.
- [role="grid"](Web-Accessibility-ARIA-Reference-Roles-grid_role--d968c0cc6b.md)
  - : One of the three possible contexts (along with table and treegrid) in which you'll find a row. It identifies the row as being part of a non-interactive table structure containing data arranged in rows and columns, similar to the native [table](../web-html/Web-HTML-Reference-Elements-table--70dc05a810.md) HTML element.
- [role="treegrid"](Web-Accessibility-ARIA-Reference-Roles-treegrid_role--ef6a9d10e6.md)
  - : Similar to a grid, but with rows that can be expanded and collapsed in the same manner as for a tree.

#### Descendant roles

- [role="row"](Web-Accessibility-ARIA-Reference-Roles-row_role--28119c0489.md)
  - : A row of cells within a tabular structure. A row contains one or more [cells](Web-Accessibility-ARIA-Reference-Roles-cell_role--950e3274a5.md), [gridcell](Web-Accessibility-ARIA-Reference-Roles-gridcell_role--9bf391e278.md), or [column headers](Web-Accessibility-ARIA-Reference-Roles-columnheader_role--ac4bf819f3.md), and sometimes a [row header](Web-Accessibility-ARIA-Reference-Roles-rowheader_role--014615a001.md).

### Keyboard interactions

None.

### Required JavaScript features

None.

> [!NOTE]
> The first rule of ARIA use is if you can use a native feature with the semantics and behavior you require already built in, instead of re-purposing an element and **adding** an ARIA role, state or property to make it accessible, then do so. Employ the HTML `<table>` element instead of the ARIA role of table whenever possible.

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

The above is a non-semantic ARIA table with a table header and table body, with five of 81 rows present in the DOM: one within a table header and four rows within the table body. The header row, alone in a header rowgroup, has two column headers. The columns are sortable, but not currently sorted, as indicated by the [`aria-sort`](Web-Accessibility-ARIA-Reference-Attributes-aria-sort--75bff3d5aa.md) property. The table body is a separate rowgroup, with four rows currently in the DOM. Because not all the rows are in the DOM, we've included the [`aria-rowindex`](Web-Accessibility-ARIA-Reference-Attributes-aria-rowindex--55ce69b968.md) property on every row.

## Best practices

Only use [table](../web-html/Web-HTML-Reference-Elements-table--70dc05a810.md), [tbody](../web-html/Web-HTML-Reference-Elements-tbody--2055da80f5.md), [thead](../web-html/Web-HTML-Reference-Elements-thead--39c072ad44.md), [tr](../web-html/Web-HTML-Reference-Elements-tr--dc4f21adb3.md), [th](../web-html/Web-HTML-Reference-Elements-th--70adc90eee.md), [td](../web-html/Web-HTML-Reference-Elements-td--c2b3782eca.md), and so on for data table structure. You can add these ARIA roles to ensure accessibility should the native semantics of the table be removed, such as with CSS. A relevant use case for the ARIA table role is when the CSS's display property overrides the native semantics of a table, such as by `display: grid`. In this case, you can use the ARIA table roles to add in the semantics.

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
  </tbody>
</table>
```

Above is the semantic way of writing a table. The ARIA roles are only necessary if the native semantics of the table, and therefore the table rows, are obliterated, such as by setting the [display property to flex or grid](../web-css/Web-CSS-Reference-Properties-display--50b77cc262.md).

### Added benefits

none

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Roles/rowgroup_role)

## See also

- [HTML table](../web-html/Web-HTML-Reference-Elements-table--70dc05a810.md)
- [HTML table body](../web-html/Web-HTML-Reference-Elements-tbody--2055da80f5.md)
- [HTML table footer](../web-html/Web-HTML-Reference-Elements-tfoot--8a0d8d2da3.md)
- [HTML table header](../web-html/Web-HTML-Reference-Elements-thead--39c072ad44.md)
