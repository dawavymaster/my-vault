---
title: 'MDN — ARIA: columnheader role'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Roles/columnheader_role
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: b72513f394810d03db67e2fd5f05c8fb7629f91d7238d61852c141e0de56aca7
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 511
---

# MDN — ARIA: columnheader role

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [ARIA: aria-sort attribute](Web-Accessibility-ARIA-Reference-Attributes-aria-sort--75bff3d5aa.md) · [ARIA: grid role](Web-Accessibility-ARIA-Reference-Roles-grid_role--d968c0cc6b.md) · [ARIA: row role](Web-Accessibility-ARIA-Reference-Roles-row_role--28119c0489.md) · [ARIA: rowgroup role](Web-Accessibility-ARIA-Reference-Roles-rowgroup_role--5d4de7abf7.md) · [ARIA: table role](Web-Accessibility-ARIA-Reference-Roles-table_role--996ec572ff.md) · [`<table>` HTML table element](../web-html/Web-HTML-Reference-Elements-table--70dc05a810.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Roles/columnheader_role) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/accessibility/aria/reference/roles/columnheader_role/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/accessibility/aria/reference/roles/columnheader_role/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `aria-role`
- spec-urls: `['https://w3c.github.io/aria/#columnheader', 'https://www.w3.org/WAI/ARIA/apg/patterns/table/examples/table/']`

## Reference text

The `columnheader` value of the ARIA role attribute identifies an element as being a cell in a row contains header information for a column, similar to the native [th](../web-html/Web-HTML-Reference-Elements-th--70adc90eee.md) element with column scope.

## Description

An element with `role="columnheader"` nested as a descendant for an element with `role="row"`, is a static tabular structure of a column header cell in a tabular container, either a table or grid, or other chart that needs to show data relationships. To be supported, the columnheader must be nested in an element with the [role of `row`](Web-Accessibility-ARIA-Reference-Roles-row_role--28119c0489.md).

### Associated WAI-ARIA roles, states, and properties

All column headers should be nested within a [row](Web-Accessibility-ARIA-Reference-Roles-row_role--28119c0489.md). Every row, in turn, should be nested within a [grid](Web-Accessibility-ARIA-Reference-Roles-grid_role--d968c0cc6b.md), [table](Web-Accessibility-ARIA-Reference-Roles-table_role--996ec572ff.md), or [treegrid](Web-Accessibility-ARIA-Reference-Roles-row_role--28119c0489.md), alternatively within a [rowgroup](Web-Accessibility-ARIA-Reference-Roles-rowgroup_role--5d4de7abf7.md) nested within one of the above.

- [`aria-sort`](Web-Accessibility-ARIA-Reference-Attributes-aria-sort--75bff3d5aa.md)
  - : Only applied to one column header at a time, if any, the `aria-sort` attribute indicates if a column is sorted in the three values of `ascending` or `descending` order, or `none` for not sorted.

### Keyboard interactions

This role does not support any specific keyboard interaction.

### Required JavaScript features

JavaScript is only required if the `aria-sort` attribute is used.

## Examples

```html
<table>
  <thead>
    <tr role="row">
      <th role="columnheader" scope="col">
        <button>First Name</button>
      </th>
      <th role="columnheader" scope="col">
        <button>Last Name</button>
      </th>
      <th role="columnheader" scope="col" aria-sort="ascending">
        <button>Company Name</button>
      </th>
      <th role="columnheader" scope="col">
        <button>Job Title</button>
      </th>
    </tr>
  </thead>
  <tbody>
    …
  </tbody>
</table>
```

## Best practices

Column headers should contain a title or header information for the column.

The first rule of ARIA is: if a native HTML element or attribute has the semantics and behavior you require, use it instead of re-purposing an element and adding an ARIA role, state or property to make it accessible. It is recommended to use the native HTML `<th>` element with the `scope` attribute set `<th scope="col">` instead of a `<div>` or other element. If you use semantic HTML's `<th scope="col">` the role attribute is not required, but can be included as a backup to ensure the table retains its semantics should the default semantics be removed with a CSS display property value.

The `aria-sort` attribute can be added to a `<th scope="col">` even when the ARIA role attribute is not specified.

### Prefer HTML

Columnheader has the same semantics `<th scope="col">`.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Roles/columnheader_role)

## See also

- [`table` role](Web-Accessibility-ARIA-Reference-Roles-table_role--996ec572ff.md)
- [`grid` role](Web-Accessibility-ARIA-Reference-Roles-grid_role--d968c0cc6b.md)
- [`treegrid` role](Web-Accessibility-ARIA-Reference-Roles-row_role--28119c0489.md)
- [`row` role](Web-Accessibility-ARIA-Reference-Roles-row_role--28119c0489.md)
- [`rowgroup` role](Web-Accessibility-ARIA-Reference-Roles-rowgroup_role--5d4de7abf7.md)
- [The `<th>` element](../web-html/Web-HTML-Reference-Elements-th--70adc90eee.md)
- [The `<table>` element](../web-html/Web-HTML-Reference-Elements-table--70dc05a810.md)
- [The `<tr>` element](../web-html/Web-HTML-Reference-Elements-tr--dc4f21adb3.md)
- [The `<td>` element](../web-html/Web-HTML-Reference-Elements-td--c2b3782eca.md)
