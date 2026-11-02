---
title: MDN — HTMLTableElement
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/HTMLTableElement
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 326a0591cf1c15a642649fadd026bd7ba7b9ff994671b14b917c6310f73d336b
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 963
---

# MDN — HTMLTableElement

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [HTMLCollection](Web-API-HTMLCollection--b7c66c538d.md) · [HTMLElement](Web-API-HTMLElement--e83df8ee38.md) · [HTMLTableElement: insertRow() method](Web-API-HTMLTableElement-insertRow--2a3a9c40f9.md) · [HTMLTableSectionElement](Web-API-HTMLTableSectionElement--e480624837.md) · [`<caption>` HTML table caption element](../web-html/Web-HTML-Reference-Elements-caption--c22ea24ba7.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/HTMLTableElement) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmltableelement/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmltableelement/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.HTMLTableElement`

## Reference text

The **`HTMLTableElement`** interface provides special properties and methods (beyond the regular [HTMLElement](Web-API-HTMLElement--e83df8ee38.md) object interface it also has available to it by inheritance) for manipulating the layout and presentation of tables in an HTML document.

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLTableElement)

## Instance properties

_Inherits properties from its parent, [HTMLElement](Web-API-HTMLElement--e83df8ee38.md)._

- [HTMLTableElement.caption](https://developer.mozilla.org/en-US/docs/Web/API/HTMLTableElement/caption)
  - : An [HTMLTableCaptionElement](https://developer.mozilla.org/en-US/docs/Web/API/HTMLTableCaptionElement) representing the first [caption](../web-html/Web-HTML-Reference-Elements-caption--c22ea24ba7.md) element child of the given [table](../web-html/Web-HTML-Reference-Elements-table--70dc05a810.md), or `null` if no such element exists. This property can be assigned, which causes the existing first `<caption>` element child, if any, to be removed, and the given value, if it is not `null`, to be inserted as the first child. If the assigned value is not an [HTMLTableCaptionElement](https://developer.mozilla.org/en-US/docs/Web/API/HTMLTableCaptionElement) or `null`, a [TypeError](../web-javascript/Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md) is thrown.
- [HTMLTableElement.tHead](https://developer.mozilla.org/en-US/docs/Web/API/HTMLTableElement/tHead)
  - : An [HTMLTableSectionElement](Web-API-HTMLTableSectionElement--e480624837.md) representing the first [thead](../web-html/Web-HTML-Reference-Elements-thead--39c072ad44.md) element child of the given [table](../web-html/Web-HTML-Reference-Elements-table--70dc05a810.md), or `null` if no such element exists. This property can be assigned, which causes the existing first `<thead>` element child, if any, to be removed, and the given value, if it is not `null`, to be inserted immediately before the first element child that's neither a [caption](../web-html/Web-HTML-Reference-Elements-caption--c22ea24ba7.md) nor a [colgroup](../web-html/Web-HTML-Reference-Elements-colgroup--62fb7ad25b.md), or as the last child if there is no such element. If the assigned value is not an [HTMLTableSectionElement](Web-API-HTMLTableSectionElement--e480624837.md) or `null`, a [TypeError](../web-javascript/Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md) is thrown; otherwise, if it is not a [thead](../web-html/Web-HTML-Reference-Elements-thead--39c072ad44.md) element or `null`, a `HierarchyRequestError` [DOMException](Web-API-DOMException--e2b088cb9e.md) is thrown.
- [HTMLTableElement.tFoot](https://developer.mozilla.org/en-US/docs/Web/API/HTMLTableElement/tFoot)
  - : An [HTMLTableSectionElement](Web-API-HTMLTableSectionElement--e480624837.md) representing the first [tfoot](../web-html/Web-HTML-Reference-Elements-tfoot--8a0d8d2da3.md) element child of the given [table](../web-html/Web-HTML-Reference-Elements-table--70dc05a810.md), or `null` if no such element exists. This property can be assigned, which causes the existing first `<tfoot>` element child, if any, to be removed, and the given value, if it is not `null`, to be inserted as the last child. If the assigned value is not an [HTMLTableSectionElement](Web-API-HTMLTableSectionElement--e480624837.md) or `null`, a [TypeError](../web-javascript/Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md) is thrown; otherwise, if it is not a [tfoot](../web-html/Web-HTML-Reference-Elements-tfoot--8a0d8d2da3.md) element or `null`, a `HierarchyRequestError` [DOMException](Web-API-DOMException--e2b088cb9e.md) is thrown.
- [HTMLTableElement.rows](https://developer.mozilla.org/en-US/docs/Web/API/HTMLTableElement/rows) *[read-only]*
  - : Returns a live [HTMLCollection](Web-API-HTMLCollection--b7c66c538d.md) of all [tr](../web-html/Web-HTML-Reference-Elements-tr--dc4f21adb3.md) elements that are a child of the given [table](../web-html/Web-HTML-Reference-Elements-table--70dc05a810.md) element, or a child of one of the table's [thead](../web-html/Web-HTML-Reference-Elements-thead--39c072ad44.md), [tbody](../web-html/Web-HTML-Reference-Elements-tbody--2055da80f5.md), and [tfoot](../web-html/Web-HTML-Reference-Elements-tfoot--8a0d8d2da3.md) children. The members of the `<thead>` appear first, followed by members of the `<tbody>` and the table itself, and members of the `<tfoot>` come last, sorted by tree order within each group. The returned object is automatically updated when the `HTMLTableElement` changes.
- [HTMLTableElement.tBodies](https://developer.mozilla.org/en-US/docs/Web/API/HTMLTableElement/tBodies) *[read-only]*
  - : Returns a live [HTMLCollection](Web-API-HTMLCollection--b7c66c538d.md) of all [tbody](../web-html/Web-HTML-Reference-Elements-tbody--2055da80f5.md) element children of the given [table](../web-html/Web-HTML-Reference-Elements-table--70dc05a810.md). The returned object is automatically updated when the `HTMLTableElement` changes.

### Obsolete Properties

> [!WARNING]
> The following properties are obsolete. You should avoid using them.

- [HTMLTableElement.align](https://developer.mozilla.org/en-US/docs/Web/API/HTMLTableElement/align) *[deprecated]*
  - : A string containing an enumerated value reflecting the [`align`](../web-html/Web-HTML-Reference-Elements-table--70dc05a810.md) attribute. It indicates the alignment of the element's contents with respect to the surrounding context. The possible values are `"left"`, `"right"`, and `"center"`.
- [HTMLTableElement.bgColor](https://developer.mozilla.org/en-US/docs/Web/API/HTMLTableElement/bgColor) *[deprecated]*
  - : A string containing the background color of the cells. It reflects the obsolete [`bgColor`](../web-html/Web-HTML-Reference-Elements-table--70dc05a810.md) attribute.
- [HTMLTableElement.border](https://developer.mozilla.org/en-US/docs/Web/API/HTMLTableElement/border) *[deprecated]*
  - : A string containing the width in pixels of the border of the table. It reflects the obsolete [`border`](../web-html/Web-HTML-Reference-Elements-table--70dc05a810.md) attribute.
- [HTMLTableElement.cellPadding](https://developer.mozilla.org/en-US/docs/Web/API/HTMLTableElement/cellPadding) *[deprecated]*
  - : A string containing the width in pixels of the horizontal and vertical space between cell content and cell borders. It reflects the obsolete [`cellpadding`](../web-html/Web-HTML-Reference-Elements-table--70dc05a810.md) attribute.
- [HTMLTableElement.cellSpacing](https://developer.mozilla.org/en-US/docs/Web/API/HTMLTableElement/cellSpacing) *[deprecated]*
  - : A string containing the width in pixels of the horizontal and vertical separation between cells. It reflects the obsolete [`cellspacing`](../web-html/Web-HTML-Reference-Elements-table--70dc05a810.md) attribute.
- [HTMLTableElement.frame](https://developer.mozilla.org/en-US/docs/Web/API/HTMLTableElement/frame) *[deprecated]*
  - : A string containing the type of the external borders of the table. It reflects the obsolete [`frame`](../web-html/Web-HTML-Reference-Elements-table--70dc05a810.md) attribute and can take one of the following values: `"void"`, `"above"`, `"below"`, `"hsides"`, `"vsides"`, `"lhs"`, `"rhs"`, `"box"`, or `"border"`.
- [HTMLTableElement.rules](https://developer.mozilla.org/en-US/docs/Web/API/HTMLTableElement/rules) *[deprecated]*
  - : A string containing the type of the internal borders of the table. It reflects the obsolete [`rules`](../web-html/Web-HTML-Reference-Elements-table--70dc05a810.md) attribute and can take one of the following values: `"none"`, `"groups"`, `"rows"`, `"cols"`, or `"all"`.
- [HTMLTableElement.summary](https://developer.mozilla.org/en-US/docs/Web/API/HTMLTableElement/summary) *[deprecated]*
  - : A string containing a description of the purpose or the structure of the table. It reflects the obsolete [`summary`](../web-html/Web-HTML-Reference-Elements-table--70dc05a810.md) attribute.
- [HTMLTableElement.width](https://developer.mozilla.org/en-US/docs/Web/API/HTMLTableElement/width) *[deprecated]*
  - : A string containing the length in pixels or in percentage of the desired width of the entire table. It reflects the obsolete [`width`](../web-html/Web-HTML-Reference-Elements-table--70dc05a810.md) attribute.

## Instance methods

_Inherits methods from its parent, [HTMLElement](Web-API-HTMLElement--e83df8ee38.md)_.

- [HTMLTableElement.createTHead()](https://developer.mozilla.org/en-US/docs/Web/API/HTMLTableElement/createTHead)
  - : Creates a [thead](../web-html/Web-HTML-Reference-Elements-thead--39c072ad44.md) element, inserts it before the first element child of the given [table](../web-html/Web-HTML-Reference-Elements-table--70dc05a810.md) that's neither a [caption](../web-html/Web-HTML-Reference-Elements-caption--c22ea24ba7.md) nor a [colgroup](../web-html/Web-HTML-Reference-Elements-colgroup--62fb7ad25b.md), or as the last child if no such insertion location is found, and returns it. If the table already has a `<thead>` element child, this method returns the first such child without creating one.
- [HTMLTableElement.deleteTHead()](https://developer.mozilla.org/en-US/docs/Web/API/HTMLTableElement/deleteTHead)
  - : Removes the first [thead](../web-html/Web-HTML-Reference-Elements-thead--39c072ad44.md) element child from a given [table](../web-html/Web-HTML-Reference-Elements-table--70dc05a810.md), if any.
- [HTMLTableElement.createTFoot()](https://developer.mozilla.org/en-US/docs/Web/API/HTMLTableElement/createTFoot)
  - : Creates a [tfoot](../web-html/Web-HTML-Reference-Elements-tfoot--8a0d8d2da3.md) element, inserts it as the last child of the given [table](../web-html/Web-HTML-Reference-Elements-table--70dc05a810.md), and returns it. If the table already has a `<tfoot>` element child, this method returns the first such child without creating one.
- [HTMLTableElement.deleteTFoot()](https://developer.mozilla.org/en-US/docs/Web/API/HTMLTableElement/deleteTFoot)
  - : Removes the first [tfoot](../web-html/Web-HTML-Reference-Elements-tfoot--8a0d8d2da3.md) element child from a given [table](../web-html/Web-HTML-Reference-Elements-table--70dc05a810.md), if any.
- [HTMLTableElement.createTBody()](https://developer.mozilla.org/en-US/docs/Web/API/HTMLTableElement/createTBody)
  - : Creates a [tbody](../web-html/Web-HTML-Reference-Elements-tbody--2055da80f5.md) element, inserts it immediately after the last `<tbody>` element child of the given [table](../web-html/Web-HTML-Reference-Elements-table--70dc05a810.md), or as the last child if there is no such element, and returns it.
- [HTMLTableElement.createCaption()](https://developer.mozilla.org/en-US/docs/Web/API/HTMLTableElement/createCaption)
  - : Creates a [caption](../web-html/Web-HTML-Reference-Elements-caption--c22ea24ba7.md) element, inserts it as the first child of the given [table](../web-html/Web-HTML-Reference-Elements-table--70dc05a810.md), and returns it. If the table already has a `<caption>` element child, this method returns the first such child without creating one.
- [HTMLTableElement.deleteCaption()](https://developer.mozilla.org/en-US/docs/Web/API/HTMLTableElement/deleteCaption)
  - : Removes the first [caption](../web-html/Web-HTML-Reference-Elements-caption--c22ea24ba7.md) element child from a given [table](../web-html/Web-HTML-Reference-Elements-table--70dc05a810.md), if any.
- [HTMLTableElement.insertRow()](Web-API-HTMLTableElement-insertRow--2a3a9c40f9.md)
  - : Creates a [tr](../web-html/Web-HTML-Reference-Elements-tr--dc4f21adb3.md) element, inserts it at the specified position in the [rows](https://developer.mozilla.org/en-US/docs/Web/API/HTMLTableElement/rows) collection, and returns it. If the `rows` collection is empty and the table also has no [tbody](../web-html/Web-HTML-Reference-Elements-tbody--2055da80f5.md) elements, a `<tbody>` element is first created and inserted.
- [HTMLTableElement.deleteRow()](https://developer.mozilla.org/en-US/docs/Web/API/HTMLTableElement/deleteRow)
  - : Removes a specific row ([tr](../web-html/Web-HTML-Reference-Elements-tr--dc4f21adb3.md)) from a given [table](../web-html/Web-HTML-Reference-Elements-table--70dc05a810.md). If `index` is `-1`, the last row is removed.

## Examples

### Using the DOM Table Interface

The `HTMLTableElement` interface provides some convenience methods for creating and manipulating tables. Two frequently used methods are [HTMLTableElement.insertRow](Web-API-HTMLTableElement-insertRow--2a3a9c40f9.md) and [HTMLTableRowElement.insertCell](https://developer.mozilla.org/en-US/docs/Web/API/HTMLTableRowElement/insertCell).

To add a row and some cells to an existing table:

```html
<table id="table0">
  <tbody>
    <tr>
      <td>Row 0 Cell 0</td>
      <td>Row 0 Cell 1</td>
    </tr>
  </tbody>
</table>
```

```js
const table = document.getElementById("table0");
const row = table.insertRow(-1);

for (let i = 0; i < 2; i++) {
  const cell = row.insertCell(-1);
  const text = `Row ${row.rowIndex} Cell ${i}`;
  cell.appendChild(document.createTextNode(text));
}
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLTableElement)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLTableElement)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLTableElement)

## See also

- The HTML element implementing this interface: [table](../web-html/Web-HTML-Reference-Elements-table--70dc05a810.md).
