---
title: 'MDN — ARIA: table role'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Roles/table_role
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: c42d70c2bb41f124087af374ac6611a144d67a152bfbdaaff474fa16d9357aa3
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 1080
---

# MDN — ARIA: table role

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [HTML table basics](../learn_web_development/Learn_web_development-Core-Structuring_content-HTML_table_basics--3e6b0fe439.md) · [HTML table accessibility](../learn_web_development/Learn_web_development-Core-Structuring_content-Table_accessibilit--0dd536a691.md) · [ARIA: aria-colcount attribute](Web-Accessibility-ARIA-Reference-Attributes-aria-colcount--c923bfa27b.md) · [ARIA: aria-colindex attribute](Web-Accessibility-ARIA-Reference-Attributes-aria-colindex--f51cac98fe.md) · [ARIA: aria-colspan attribute](Web-Accessibility-ARIA-Reference-Attributes-aria-colspan--69c2d62d9f.md) · [ARIA: aria-describedby attribute](Web-Accessibility-ARIA-Reference-Attributes-aria-describedby--20de86174b.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Roles/table_role) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/accessibility/aria/reference/roles/table_role/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/accessibility/aria/reference/roles/table_role/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `aria-role`
- spec-urls: `['https://w3c.github.io/aria/#table', 'https://www.w3.org/WAI/ARIA/apg/patterns/table/examples/table/']`

## Reference text

The `table` value of the ARIA `role` attribute identifies the element containing the role as having a non-interactive table structure containing data arranged in rows and columns, similar to the native [table](../web-html/Web-HTML-Reference-Elements-table--70dc05a810.md) HTML element.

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

## Description

An element with `role="table"` is a static tabular structure with rows containing cells. The cells are not focusable or selectable, though widgets within individual cells of the table can be interactive. Using a native HTML [table](../web-html/Web-HTML-Reference-Elements-table--70dc05a810.md) element whenever possible is strongly encouraged.

> [!WARNING]
> If a table maintains a selection state, has two-dimensional navigation, or allows the user to rearrange cell order use [`grid`](Web-Accessibility-ARIA-Reference-Roles-grid_role--d968c0cc6b.md) or [`treegrid`](Web-Accessibility-ARIA-Reference-Roles-treegrid_role--ef6a9d10e6.md) instead.

To create an ARIA table, add `role="table"` to the container element. Within that container, each row has `role="row"` set and contains child cells. Each cell has a role of either `columnheader`, `rowheader`, or `cell`. Rows can be children of the table or within a `rowgroup`.

An accessible name is strongly recommended for the `table` role, although not required by ARIA. Define the accessible name via [`aria-labelledby`](Web-Accessibility-ARIA-Reference-Attributes-aria-labelledby--cc13d9396c.md) or [`aria-label`](Web-Accessibility-ARIA-Reference-Attributes-aria-label--1a94aaa911.md). If a visible caption is present, use `aria-labelledby` to reference it. All other semantic table elements, such as [tbody](../web-html/Web-HTML-Reference-Elements-tbody--2055da80f5.md), [thead](../web-html/Web-HTML-Reference-Elements-thead--39c072ad44.md), [tr](../web-html/Web-HTML-Reference-Elements-tr--dc4f21adb3.md), [th](../web-html/Web-HTML-Reference-Elements-th--70adc90eee.md), and [td](../web-html/Web-HTML-Reference-Elements-td--c2b3782eca.md), need to be added via associated roles, such as `rowgroup`, `row`, `columnheader`, and `cell`.

If the table contains sortable columns or rows, the [`aria-sort`](Web-Accessibility-ARIA-Reference-Attributes-aria-sort--75bff3d5aa.md) attribute should be added on the header cell element (not the table itself). If any rows or columns are hidden, the [`aria-colcount`](Web-Accessibility-ARIA-Reference-Attributes-aria-colcount--c923bfa27b.md) or [`aria-rowcount`](Web-Accessibility-ARIA-Reference-Attributes-aria-rowcount--952aad8895.md) should be included indicating the total number of columns or rows, respectively, along with the [`aria-colindex`](Web-Accessibility-ARIA-Reference-Attributes-aria-colindex--f51cac98fe.md) or [`aria-rowindex`](Web-Accessibility-ARIA-Reference-Attributes-aria-rowindex--55ce69b968.md) on each cell. The [`aria-colindex`](Web-Accessibility-ARIA-Reference-Attributes-aria-colindex--f51cac98fe.md) or [`aria-rowindex`](Web-Accessibility-ARIA-Reference-Attributes-aria-rowindex--55ce69b968.md) is set to the position of a cell within the row or column, respectively. If the table includes cells that span multiple rows or multiple columns, then [`aria-rowspan`](Web-Accessibility-ARIA-Reference-Attributes-aria-rowspan--ddc24ac108.md) or [`aria-colspan`](Web-Accessibility-ARIA-Reference-Attributes-aria-colspan--69c2d62d9f.md) should be included as well. Realize, it is much simpler to use the [table](../web-html/Web-HTML-Reference-Elements-table--70dc05a810.md) element, along with all the related semantic elements and attributes that are all supported by all assistive technologies.

To create an interactive widget that has a tabular structure, use the `grid` pattern instead. If the interaction provides for the selection state of individual cells, if left to right and top to bottom navigation is provided, or if the user interface allows the rearranging of cell order or otherwise changing individual cell order such as through drag and drop, use [`grid`](Web-Accessibility-ARIA-Reference-Roles-grid_role--d968c0cc6b.md) or [`treegrid`](Web-Accessibility-ARIA-Reference-Roles-treegrid_role--ef6a9d10e6.md) instead.

> [!NOTE]
> Using a native HTML table element whenever possible is strongly encouraged.

### Associated WAI-ARIA roles, states, and properties

- `role="rowgroup"`
  - : An optional child of the table, the row group encapsulates a group of rows, similar to [thead](../web-html/Web-HTML-Reference-Elements-thead--39c072ad44.md), [tbody](../web-html/Web-HTML-Reference-Elements-tbody--2055da80f5.md), and [tfoot](../web-html/Web-HTML-Reference-Elements-tfoot--8a0d8d2da3.md).
- [`role="row"`](Web-Accessibility-ARIA-Reference-Roles-row_role--28119c0489.md)
  - : A row within the table, and optionally within a rowgroup that contains one or more cells, column headers, or row headers.
- [`aria-describedby`](Web-Accessibility-ARIA-Reference-Attributes-aria-describedby--20de86174b.md) attribute
  - : Takes as its value the id of the element that serves as a description for the table.
- [`aria-label`](Web-Accessibility-ARIA-Reference-Attributes-aria-label--1a94aaa911.md) attribute
  - : The [`aria-label`](Web-Accessibility-ARIA-Reference-Attributes-aria-label--1a94aaa911.md) provides an accessible name for the table.
- [`aria-colcount`](Web-Accessibility-ARIA-Reference-Attributes-aria-colcount--c923bfa27b.md) attribute
  - : This attribute is only required if the columns are not present in the DOM all the time. It provides an explicit indication of the number of columns in the full table. Set the value to the total number of columns in the full table. If unknown, set `aria-colcount="-1"`.
- [`aria-rowcount`](Web-Accessibility-ARIA-Reference-Attributes-aria-rowcount--952aad8895.md) attribute
  - : This attribute is only required if the rows are not present in the DOM all the time, such as scrollable tables that reuse rows to minimize the number of DOM nodes. It provides an explicit indication of the number of rows in the full table. Set the value to the total number of rows in the full table. If unknown, set `aria-rowcount="-1"`.

### Keyboard interactions

None.

### Required JavaScript features

None. For sortable columns, see the [columnheader](Web-Accessibility-ARIA-Reference-Roles-columnheader_role--ac4bf819f3.md) aria role.

> [!NOTE]
> The first rule of ARIA use is if you can use a native feature with the semantics and behavior you require already built in, instead of re-purposing an element and **adding** an ARIA role, state or property to make it accessible, then do so. Employ the HTML [table](../web-html/Web-HTML-Reference-Elements-table--70dc05a810.md) element instead of the ARIA role of table whenever possible.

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

The above is part of a table. While the full table has 81 entries, as indicated by the [`aria-rowcount`](Web-Accessibility-ARIA-Reference-Attributes-aria-rowcount--952aad8895.md) property, only four are currently visible. The columns are sortable, but not currently sorted, as indicated by the [`aria-sort`](Web-Accessibility-ARIA-Reference-Attributes-aria-sort--75bff3d5aa.md) property on the column headers.

## Best practices

Only use [table](../web-html/Web-HTML-Reference-Elements-table--70dc05a810.md), [tbody](../web-html/Web-HTML-Reference-Elements-tbody--2055da80f5.md), [thead](../web-html/Web-HTML-Reference-Elements-thead--39c072ad44.md), [tr](../web-html/Web-HTML-Reference-Elements-tr--dc4f21adb3.md), [th](../web-html/Web-HTML-Reference-Elements-th--70adc90eee.md), [td](../web-html/Web-HTML-Reference-Elements-td--c2b3782eca.md), etc., for data table structure. You can add these ARIA roles to ensure accessibility should the native semantics of the table be removed, such as with CSS. A relevant use case for the ARIA table role is when CSS's display property overrides the native semantics of a table, such as by `display: grid`. In this case, you can use the ARIA table roles to re-add the semantics.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Roles/table_role)

## See also

- [Learn: HTML table accessibility](../learn_web_development/Learn_web_development-Core-Structuring_content-Table_accessibilit--0dd536a691.md)
- [Learn: HTML table basics](../learn_web_development/Learn_web_development-Core-Structuring_content-HTML_table_basics--3e6b0fe439.md)
- [ARIA: `grid` role](Web-Accessibility-ARIA-Reference-Roles-grid_role--d968c0cc6b.md)
