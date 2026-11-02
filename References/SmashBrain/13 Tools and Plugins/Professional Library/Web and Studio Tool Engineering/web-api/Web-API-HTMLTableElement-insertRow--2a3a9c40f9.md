---
title: 'MDN — HTMLTableElement: insertRow() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/HTMLTableElement/insertRow
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 27217f90cbfe6c6f220d0bd8336ff0036e8d6ffd8c75f032d49ea527a4e014b7
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 260
---

# MDN — HTMLTableElement: insertRow() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [Document: createElement() method](Web-API-Document-createElement--9564d3a467.md) · [HTMLTableElement](Web-API-HTMLTableElement--244033ef7a.md) · [HTMLTableRowElement](Web-API-HTMLTableRowElement--cc43986cf6.md) · [Node: appendChild() method](Web-API-Node-appendChild--4f942c0924.md) · [Node: insertBefore() method](Web-API-Node-insertBefore--2ad499840a.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/HTMLTableElement/insertRow) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmltableelement/insertrow/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmltableelement/insertrow/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.HTMLTableElement.insertRow`

## Reference text

The **`insertRow()`** method of the [HTMLTableElement](Web-API-HTMLTableElement--244033ef7a.md) interface creates a [tr](../web-html/Web-HTML-Reference-Elements-tr--dc4f21adb3.md) element, inserts it at the specified position in the [rows](https://developer.mozilla.org/en-US/docs/Web/API/HTMLTableElement/rows) collection, and returns it. If the `rows` collection is empty and the table also has no [tbody](../web-html/Web-HTML-Reference-Elements-tbody--2055da80f5.md) elements, a `<tbody>` element is first created and inserted.

This method creates and inserts the element directly, without requiring separate calls to methods such as [Document.createElement()](Web-API-Document-createElement--9564d3a467.md), [Node.insertBefore()](Web-API-Node-insertBefore--2ad499840a.md), and [Node.appendChild()](Web-API-Node-appendChild--4f942c0924.md).

To explicitly insert a row into a specific section, use [HTMLTableSectionElement.insertRow()](https://developer.mozilla.org/en-US/docs/Web/API/HTMLTableSectionElement/insertRow).

## Syntax

```js-nolint
insertRow()
insertRow(index)
```

### Parameters

- `index` *[optional]*
  - : The index of the new row in the [rows](https://developer.mozilla.org/en-US/docs/Web/API/HTMLTableElement/rows) collection. If `index` is `-1` or equal to the number of rows, the row is appended as the last row. If `index` is omitted, it defaults to `-1`.

    If `rows` is empty, the new row is appended to the last `<tbody>` element (one is created if there's none). Otherwise, the new row is inserted immediately before the row at `index`, or appended to the parent of the last row if the new row is to become the last row. The new row is inserted into the same parent as the reference row, so it can be inserted directly into the `<table>` or into any table sectioning element (`<thead>`, `<tbody>`, or `<tfoot>`).

### Return value

An [HTMLTableRowElement](Web-API-HTMLTableRowElement--cc43986cf6.md) that references the new row.

### Exceptions

- `IndexSizeError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if `index` is greater than the number of rows or smaller than `-1`.

## Examples

This example uses `insertRow(-1)` to append a new row to a table.

We then use [HTMLTableRowElement.insertCell()](https://developer.mozilla.org/en-US/docs/Web/API/HTMLTableRowElement/insertCell) to insert a new cell in the new row. Finally, we add some text to the cell using [Document.createTextNode()](https://developer.mozilla.org/en-US/docs/Web/API/Document/createTextNode) and [Node.appendChild()](Web-API-Node-appendChild--4f942c0924.md).

### HTML

```html
<table id="my-table">
  <tbody>
    <tr>
      <td>Row 1</td>
    </tr>
    <tr>
      <td>Row 2</td>
    </tr>
    <tr>
      <td>Row 3</td>
    </tr>
  </tbody>
</table>
```

### JavaScript

```js
function addRow(tableID) {
  // Get a reference to the table
  const tableRef = document.getElementById(tableID);

  // Insert a row at the end of the table
  const newRow = tableRef.insertRow(-1);

  // Insert a cell in the row at index 0
  const newCell = newRow.insertCell(0);

  // Append a text node to the cell
  const newText = document.createTextNode("New bottom row");
  newCell.appendChild(newText);
}

// Call addRow() with the table's ID
addRow("my-table");
```

### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLTableElement/insertRow)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLTableElement/insertRow)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLTableElement/insertRow)

## See also

- [HTMLTableRowElement.insertCell()](https://developer.mozilla.org/en-US/docs/Web/API/HTMLTableRowElement/insertCell)
- [HTMLTableSectionElement.insertRow()](https://developer.mozilla.org/en-US/docs/Web/API/HTMLTableSectionElement/insertRow)
