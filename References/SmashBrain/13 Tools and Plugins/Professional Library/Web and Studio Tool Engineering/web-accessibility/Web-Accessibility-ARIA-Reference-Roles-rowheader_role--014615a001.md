---
title: 'MDN — ARIA: rowheader role'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Roles/rowheader_role
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 5222f6f753cbb1033467ac7d05e22ce92ef0ff434ce7ada34b63d2cc48d27aac
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 649
---

# MDN — ARIA: rowheader role

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [HTML table basics](../learn_web_development/Learn_web_development-Core-Structuring_content-HTML_table_basics--3e6b0fe439.md) · [ARIA: aria-rowindex attribute](Web-Accessibility-ARIA-Reference-Attributes-aria-rowindex--55ce69b968.md) · [ARIA: aria-sort attribute](Web-Accessibility-ARIA-Reference-Attributes-aria-sort--75bff3d5aa.md) · [ARIA: cell role](Web-Accessibility-ARIA-Reference-Roles-cell_role--950e3274a5.md) · [ARIA: grid role](Web-Accessibility-ARIA-Reference-Roles-grid_role--d968c0cc6b.md) · [ARIA: gridcell role](Web-Accessibility-ARIA-Reference-Roles-gridcell_role--9bf391e278.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Roles/rowheader_role) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/accessibility/aria/reference/roles/rowheader_role/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/accessibility/aria/reference/roles/rowheader_role/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `aria-role`
- spec-urls: `https://w3c.github.io/aria/#rowheader`

## Reference text

An element with `role="rowheader"` is a [cell](Web-Accessibility-ARIA-Reference-Roles-cell_role--950e3274a5.md) containing header information for a [row](Web-Accessibility-ARIA-Reference-Roles-row_role--28119c0489.md) within a tabular structure of a [`grid`](Web-Accessibility-ARIA-Reference-Roles-grid_role--d968c0cc6b.md), [`table`](Web-Accessibility-ARIA-Reference-Roles-table_role--996ec572ff.md) or [`treegrid`](Web-Accessibility-ARIA-Reference-Roles-treegrid_role--ef6a9d10e6.md).

## Description

`Rowheader` is the header [`cell`](Web-Accessibility-ARIA-Reference-Roles-cell_role--950e3274a5.md) for a row, establishing a relationship between it and the other cells in the same [`row`](Web-Accessibility-ARIA-Reference-Roles-row_role--28119c0489.md).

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
      <span role="rowheader">Finland</span>
      <span role="cell">5.5 million</span>
    </div>
    <div role="row">
      <span role="rowheader">France</span>
      <span role="cell">67 million</span>
    </div>
  </div>
</div>
```

It is a structural equivalent to the [th](../web-html/Web-HTML-Reference-Elements-th--70adc90eee.md) element with a scope of `row`, `<th scope="row">`. Using the native [th](../web-html/Web-HTML-Reference-Elements-th--70adc90eee.md) HTML element is strongly encouraged.

To create an ARIA row header, add `role="rowheader"` to the element. That row header must be nested within a `row`, which, in turn, is nested within a `rowgroup`, or directly within a `grid`, `table` or `treegrid`.

> [!NOTE]
> Using the native [table elements](../learn_web_development/Learn_web_development-Core-Structuring_content-HTML_table_basics--3e6b0fe439.md) whenever possible, is strongly encouraged.

### Associated WAI-ARIA roles, states, and properties

#### Context roles

- [role="row"](Web-Accessibility-ARIA-Reference-Roles-row_role--28119c0489.md)
  - : The only context in which you will find a row. It encompasses a cell or group of cells row, of which only one should be of rowheader type. Similar to the native [tr](../web-html/Web-HTML-Reference-Elements-tr--dc4f21adb3.md) HTML element.

### Keyboard interactions

None.

### Required JavaScript features

None.

> [!NOTE]
> The first rule of ARIA use is if you can use a native feature with the semantics and behavior you require already built in, instead of re-purposing an element and **adding** an ARIA role, state or property to make it accessible, then do so. Employ the HTML `<table>`, `<tr>`, `<th>`, `<td>`, and other [table elements](../learn_web_development/Learn_web_development-Core-Structuring_content-HTML_table_basics--3e6b0fe439.md) instead of the ARIA table roles whenever possible.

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
      <span role="rowheader">header</span>
      <span role="cell">h1</span>
    </div>
    <div role="row" aria-rowindex="16">
      <span role="rowheader">header</span>
      <span role="cell">h6</span>
    </div>
    <div role="row" aria-rowindex="18">
      <span role="rowheader">rowgroup</span>
      <span role="cell">thead</span>
    </div>
    <div role="row" aria-rowindex="24">
      <span role="rowheader">term</span>
      <span role="cell">dt</span>
    </div>
  </div>
</div>
```

The above is a non-semantic ARIA table with a table header and table body, with five of 81 rows present in the DOM: one within a table header and four rows within the table body. The header row, alone in a header rowgroup, has two column headers. The columns are sortable, but not currently sorted, as indicated by the [`aria-sort`](Web-Accessibility-ARIA-Reference-Attributes-aria-sort--75bff3d5aa.md) property. The table body is a separate rowgroup, with four rows currently in the DOM. Each data table row has a row header. Because not all the rows are in the DOM, we've included the [`aria-rowindex`](Web-Accessibility-ARIA-Reference-Attributes-aria-rowindex--55ce69b968.md) property on every row.

## Best practices

Only use [table](../web-html/Web-HTML-Reference-Elements-table--70dc05a810.md), [tbody](../web-html/Web-HTML-Reference-Elements-tbody--2055da80f5.md), [thead](../web-html/Web-HTML-Reference-Elements-thead--39c072ad44.md), [tr](../web-html/Web-HTML-Reference-Elements-tr--dc4f21adb3.md), [th](../web-html/Web-HTML-Reference-Elements-th--70adc90eee.md), [td](../web-html/Web-HTML-Reference-Elements-td--c2b3782eca.md), and so on for data table structure. You can add these ARIA roles to ensure accessibility should the native semantics of the table be removed, such as with CSS. A relevant use case for all the ARIA table roles is when the CSS's `display` property overrides the native semantics of a table, such as by `display: grid`. In this case, you can use the ARIA table roles to add in the semantics.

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
      <th role="rowheader">header</th>
      <td role="cell">h1</td>
    </tr>
    <tr role="row" aria-rowindex="16">
      <th role="rowheader">header</th>
      <td role="cell">h6</td>
    </tr>
  </tbody>
</table>
```

Above is the semantic way of writing a table. The ARIA roles are only necessary if the native semantics of the table, and therefore the table row headers, are obliterated, such as by setting the [display property to flex or grid](../web-css/Web-CSS-Reference-Properties-display--50b77cc262.md).

### Added benefits

none

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Roles/rowheader_role)

## See also

- [The HTML `<table>` element](../web-html/Web-HTML-Reference-Elements-table--70dc05a810.md)
- [The HTML `<th>` element](../web-html/Web-HTML-Reference-Elements-th--70adc90eee.md)
- [HTML table tutorial](../learn_web_development/Learn_web_development-Core-Structuring_content-HTML_table_basics--3e6b0fe439.md)
- [ARIA `cell` role](Web-Accessibility-ARIA-Reference-Roles-cell_role--950e3274a5.md)
- [ARIA `row` role](Web-Accessibility-ARIA-Reference-Roles-row_role--28119c0489.md)
- [ARIA `gridcell` role](Web-Accessibility-ARIA-Reference-Roles-gridcell_role--9bf391e278.md)
