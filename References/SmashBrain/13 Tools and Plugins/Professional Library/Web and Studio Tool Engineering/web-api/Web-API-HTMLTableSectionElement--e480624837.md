---
title: MDN — HTMLTableSectionElement
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/HTMLTableSectionElement
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: ee72cbcd0048f856b2084edb7144d6b3d51a0079e5a00c7ff183973c97b55e3c
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 390
---

# MDN — HTMLTableSectionElement

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [HTMLCollection](Web-API-HTMLCollection--b7c66c538d.md) · [HTMLElement](Web-API-HTMLElement--e83df8ee38.md) · [HTMLTableRowElement](Web-API-HTMLTableRowElement--cc43986cf6.md) · [`<tbody>` HTML table body element](../web-html/Web-HTML-Reference-Elements-tbody--2055da80f5.md) · [`<tfoot>` HTML table foot element](../web-html/Web-HTML-Reference-Elements-tfoot--8a0d8d2da3.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/HTMLTableSectionElement) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmltablesectionelement/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmltablesectionelement/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.HTMLTableSectionElement`

## Reference text

The **`HTMLTableSectionElement`** interface provides special properties and methods (beyond the [HTMLElement](Web-API-HTMLElement--e83df8ee38.md) interface it also has available to it by inheritance) for manipulating the layout and presentation of sections, that is headers, footers and bodies ([thead](../web-html/Web-HTML-Reference-Elements-thead--39c072ad44.md), [tfoot](../web-html/Web-HTML-Reference-Elements-tfoot--8a0d8d2da3.md), and [tbody](../web-html/Web-HTML-Reference-Elements-tbody--2055da80f5.md), respectively) in an HTML table.

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLTableSectionElement)

## Instance properties

_Inherits properties from its parent, [HTMLElement](Web-API-HTMLElement--e83df8ee38.md)._

- [HTMLTableSectionElement.align](https://developer.mozilla.org/en-US/docs/Web/API/HTMLTableSectionElement/align) *[deprecated]*
  - : A string containing an enumerated value reflecting the [`align`](../web-html/Web-HTML-Reference-Elements-tr--dc4f21adb3.md) attribute. It indicates the alignment of the element's contents with respect to the surrounding context. The possible values are `"left"`, `"right"`, and `"center"`.
- [HTMLTableSectionElement.rows](https://developer.mozilla.org/en-US/docs/Web/API/HTMLTableSectionElement/rows) *[read-only]*
  - : Returns a live [HTMLCollection](Web-API-HTMLCollection--b7c66c538d.md) containing the rows in the section. The `HTMLCollection` is live and is automatically updated when rows are added or removed.
- [HTMLTableSectionElement.ch](https://developer.mozilla.org/en-US/docs/Web/API/HTMLTableSectionElement/ch) *[deprecated]*
  - : A string containing one single character. This character is the one to align all the cells of a column on. It reflects the [`char`](../web-html/Web-HTML-Reference-Elements-tr--dc4f21adb3.md) and defaults to the decimal points associated with the language, e.g., `'.'` for English, or `','` for French. This property was optional and was not very well supported.
- [HTMLTableSectionElement.chOff](https://developer.mozilla.org/en-US/docs/Web/API/HTMLTableSectionElement/chOff) *[deprecated]*
  - : A string containing an integer indicating how many characters must be left at the right (for left-to-right scripts; or at the left for right-to-left scripts) of the character defined by `HTMLTableRowElement.ch`. This property was optional and was not very well supported.
- [HTMLTableSectionElement.vAlign](https://developer.mozilla.org/en-US/docs/Web/API/HTMLTableSectionElement/vAlign) *[deprecated]*
  - : A string representing an enumerated value indicating how the content of the cell must be vertically aligned. It reflects the [`valign`](../web-html/Web-HTML-Reference-Elements-tr--dc4f21adb3.md) attribute and can have one of the following values: `"top"`, `"middle"`, `"bottom"`, or `"baseline"`.

## Instance methods

_Inherits methods from its parent, [HTMLElement](Web-API-HTMLElement--e83df8ee38.md)_.

- [HTMLTableSectionElement.deleteRow()](https://developer.mozilla.org/en-US/docs/Web/API/HTMLTableSectionElement/deleteRow)
  - : Removes the row, corresponding to the `index` given in parameter, in the section. If the `index` value is `-1` the last row is removed; if it smaller than `-1` or greater than the number of rows in the collection, a [DOMException](Web-API-DOMException--e2b088cb9e.md) with the value `IndexSizeError` is raised.
- [HTMLTableSectionElement.insertRow()](https://developer.mozilla.org/en-US/docs/Web/API/HTMLTableSectionElement/insertRow)
  - : Returns an [HTMLTableRowElement](Web-API-HTMLTableRowElement--cc43986cf6.md) representing a new row of the section. It inserts it in the rows collection immediately before the [tr](../web-html/Web-HTML-Reference-Elements-tr--dc4f21adb3.md) element at the given `index` position. If the `index` is `-1`, the new row is appended to the collection. If the `index` is smaller than `-1` or greater than the number of rows in the collection, a [DOMException](Web-API-DOMException--e2b088cb9e.md) with the value `IndexSizeError` is raised.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLTableSectionElement)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLTableSectionElement)

## See also

- The HTML elements implementing this interface: [tfoot](../web-html/Web-HTML-Reference-Elements-tfoot--8a0d8d2da3.md), [thead](../web-html/Web-HTML-Reference-Elements-thead--39c072ad44.md), and [tbody](../web-html/Web-HTML-Reference-Elements-tbody--2055da80f5.md).
