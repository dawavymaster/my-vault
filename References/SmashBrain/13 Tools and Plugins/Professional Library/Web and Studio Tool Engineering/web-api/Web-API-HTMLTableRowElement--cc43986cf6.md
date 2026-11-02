---
title: MDN — HTMLTableRowElement
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/HTMLTableRowElement
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: b8aeb8ec0130a8785899f463ba3b95eff8401615c426443a0a38a82425850119
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 477
---

# MDN — HTMLTableRowElement

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [HTMLCollection](Web-API-HTMLCollection--b7c66c538d.md) · [HTMLElement](Web-API-HTMLElement--e83df8ee38.md) · [HTMLTableCellElement](Web-API-HTMLTableCellElement--09459b8176.md) · [`<tr>` HTML table row element](../web-html/Web-HTML-Reference-Elements-tr--dc4f21adb3.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/HTMLTableRowElement) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmltablerowelement/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmltablerowelement/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.HTMLTableRowElement`

## Reference text

The **`HTMLTableRowElement`** interface provides special properties and methods (beyond the [HTMLElement](Web-API-HTMLElement--e83df8ee38.md) interface it also has available to it by inheritance) for manipulating the layout and presentation of rows in an HTML table.

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLTableRowElement)

## Instance properties

_Inherits properties from its parent, [HTMLElement](Web-API-HTMLElement--e83df8ee38.md)._

- [HTMLTableRowElement.cells](https://developer.mozilla.org/en-US/docs/Web/API/HTMLTableRowElement/cells) *[read-only]*
  - : Returns a live [HTMLCollection](Web-API-HTMLCollection--b7c66c538d.md) containing the cells in the row. The `HTMLCollection` is live and is automatically updated when cells are added or removed.
- [HTMLTableRowElement.rowIndex](https://developer.mozilla.org/en-US/docs/Web/API/HTMLTableRowElement/rowIndex) *[read-only]*
  - : Returns a number that gives the logical position of the row within the entire table. If the row is not part of a table, returns `-1`.
- [HTMLTableRowElement.sectionRowIndex](https://developer.mozilla.org/en-US/docs/Web/API/HTMLTableRowElement/sectionRowIndex) *[read-only]*
  - : Returns a number that gives the logical position of the row within the table section it belongs to. If the row is not part of a section, returns `-1`.

## Instance methods

_Inherits methods from its parent, [HTMLElement](Web-API-HTMLElement--e83df8ee38.md)_.

- [HTMLTableRowElement.deleteCell()](https://developer.mozilla.org/en-US/docs/Web/API/HTMLTableRowElement/deleteCell)
  - : Removes the cell corresponding to `index`. If `index` is `-1`, the last cell of the row is removed. If `index` is less than `-1` or greater than the amount of cells in the collection, a [DOMException](Web-API-DOMException--e2b088cb9e.md) with the value `IndexSizeError` is raised.
- [HTMLTableRowElement.insertCell()](https://developer.mozilla.org/en-US/docs/Web/API/HTMLTableRowElement/insertCell)
  - : Returns an [HTMLTableCellElement](Web-API-HTMLTableCellElement--09459b8176.md) representing a new cell of the row. The cell is inserted in the collection of cells immediately before the given `index` position in the row. If `index` is `-1`, the new cell is appended to the collection. If `index` is less than `-1` or greater than the number of cells in the collection, a [DOMException](Web-API-DOMException--e2b088cb9e.md) with the value `IndexSizeError` is raised.

## Deprecated properties

> [!WARNING]
> These properties have been deprecated and should no longer be used. They are documented primarily to help understand older code bases.

- [HTMLTableRowElement.align](https://developer.mozilla.org/en-US/docs/Web/API/HTMLTableRowElement/align) *[deprecated]*
  - : A string containing an enumerated value reflecting the [`align`](../web-html/Web-HTML-Reference-Elements-tr--dc4f21adb3.md) attribute. It indicates the alignment of the element's contents to the surrounding context. The possible values are `"left"`, `"right"`, and `"center"`.
- [HTMLTableRowElement.bgColor](https://developer.mozilla.org/en-US/docs/Web/API/HTMLTableRowElement/bgColor) *[deprecated]*
  - : A string containing the background color of the cells. It reflects the obsolete [`bgColor`](../web-html/Web-HTML-Reference-Elements-tr--dc4f21adb3.md) attribute.
- [HTMLTableRowElement.ch](https://developer.mozilla.org/en-US/docs/Web/API/HTMLTableRowElement/ch) *[deprecated]*
  - : A string containing one single character. This character is the one to align all the cells of a column on. It reflects the [`char`](../web-html/Web-HTML-Reference-Elements-tr--dc4f21adb3.md) and defaults to the decimal points associated with the language, e.g., `'.'` for English, or `','` for French. This property was optional and was not very well supported.
- [HTMLTableRowElement.chOff](https://developer.mozilla.org/en-US/docs/Web/API/HTMLTableRowElement/chOff) *[deprecated]*
  - : A string containing an integer indicating how many characters must be left at the right (for left-to-right scripts; or at the left for right-to-left scripts) of the character defined by `HTMLTableRowElement.ch`. This property was optional and was not very well supported.
- [HTMLTableRowElement.vAlign](https://developer.mozilla.org/en-US/docs/Web/API/HTMLTableRowElement/vAlign) *[deprecated]*
  - : A string representing an enumerated value indicating how the content of the cell must be vertically aligned. It reflects the [`valign`](../web-html/Web-HTML-Reference-Elements-tr--dc4f21adb3.md) attribute and can have one of the following values: `"top"`, `"middle"`, `"bottom"`, or `"baseline"`.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLTableRowElement)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLTableRowElement)

## See also

- The HTML element implementing this interface: [tr](../web-html/Web-HTML-Reference-Elements-tr--dc4f21adb3.md).
