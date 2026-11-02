---
title: MDN — HTMLTableCellElement
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/HTMLTableCellElement
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: f184c58e11246e2f6b9668d7a28c888e01c75f43a97d3cb4418e7087a58f03bb
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 669
---

# MDN — HTMLTableCellElement

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DOMTokenList](Web-API-DOMTokenList--3cf287ea19.md) · [HTMLElement](Web-API-HTMLElement--e83df8ee38.md) · [HTMLTableCellElement: scope property](Web-API-HTMLTableCellElement-scope--09a92f9177.md) · [`text-align` CSS property](../web-css/Web-CSS-Reference-Properties-text-align--b67fb403b7.md) · [`vertical-align` CSS property](../web-css/Web-CSS-Reference-Properties-vertical-align--9e126d3125.md) · [`width` CSS property](../web-css/Web-CSS-Reference-Properties-width--b5ceaed3be.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/HTMLTableCellElement) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmltablecellelement/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmltablecellelement/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.HTMLTableCellElement`

## Reference text

The **`HTMLTableCellElement`** interface provides special properties and methods (beyond the regular [HTMLElement](Web-API-HTMLElement--e83df8ee38.md) interface it also has available to it by inheritance) for manipulating the layout and presentation of table cells, either header cells ([th](../web-html/Web-HTML-Reference-Elements-th--70adc90eee.md)) or data cells ([td](../web-html/Web-HTML-Reference-Elements-td--c2b3782eca.md)), in an HTML document.

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLTableCellElement)

## Instance properties

_Inherits properties from its parent, [HTMLElement](Web-API-HTMLElement--e83df8ee38.md)._

- [HTMLTableCellElement.abbr](https://developer.mozilla.org/en-US/docs/Web/API/HTMLTableCellElement/abbr)
  - : A string that can be used on `<th>` elements (not on [td](../web-html/Web-HTML-Reference-Elements-td--c2b3782eca.md)), specifying an alternative label for the header cell. This alternate label can be used in other contexts, such as when describing the headers that apply to a data cell. This is used to offer a shorter term for use by screen readers in particular; and is a valuable accessibility tool. Usually, the value of `abbr` is an abbreviation or acronym, but can be any text that's appropriate contextually.
- [HTMLTableCellElement.cellIndex](https://developer.mozilla.org/en-US/docs/Web/API/HTMLTableCellElement/cellIndex) *[read-only]*
  - : A number representing the cell's position in the [cells](https://developer.mozilla.org/en-US/docs/Web/API/HTMLTableRowElement/cells) collection of the [tr](../web-html/Web-HTML-Reference-Elements-tr--dc4f21adb3.md) the cell is contained within. If the cell doesn't belong to a `<tr>`, it returns `-1`.
- [HTMLTableCellElement.colSpan](https://developer.mozilla.org/en-US/docs/Web/API/HTMLTableCellElement/colSpan)
  - : A positive number indicating the number of columns this cell must span; this lets the cell occupy space across multiple columns of the table. It reflects the [`colspan`](../web-html/Web-HTML-Reference-Elements-td--c2b3782eca.md) attribute.
- [HTMLTableCellElement.headers](https://developer.mozilla.org/en-US/docs/Web/API/HTMLTableCellElement/headers) *[read-only]*
  - : A [DOMTokenList](Web-API-DOMTokenList--3cf287ea19.md) describing a list of `id` of [th](../web-html/Web-HTML-Reference-Elements-th--70adc90eee.md) elements that represent headers associated with the cell. It reflects the [`headers`](../web-html/Web-HTML-Reference-Elements-td--c2b3782eca.md) attribute.
- [HTMLTableCellElement.rowSpan](https://developer.mozilla.org/en-US/docs/Web/API/HTMLTableCellElement/rowSpan)
  - : A positive number indicating the number of rows this cell must span; this lets a cell occupy space across multiple rows of the table. It reflects the [`rowspan`](../web-html/Web-HTML-Reference-Elements-td--c2b3782eca.md) attribute.
- [HTMLTableCellElement.scope](Web-API-HTMLTableCellElement-scope--09a92f9177.md)
  - : A string indicating the scope of a [th](../web-html/Web-HTML-Reference-Elements-th--70adc90eee.md) cell. Possible values for `scope` are: `col`, `colgroup`, `row`, `rowgroup`, or the empty string (`""`).

## Instance methods

_No specific method; inherits methods from its parent, [HTMLElement](Web-API-HTMLElement--e83df8ee38.md)_.

## Deprecated properties

> [!WARNING]
> These properties have been deprecated and should no longer be used. They are documented primarily to help understand older code bases.

- [HTMLTableCellElement.align](https://developer.mozilla.org/en-US/docs/Web/API/HTMLTableCellElement/align) *[deprecated]*
  - : A string containing the value of the [`align`](../web-html/Web-HTML-Reference-Elements-td--c2b3782eca.md) attribute, if present, or empty string if not set. It can be used to set the alignment of the element's contents to the surrounding context of `"left"`, `"right"`, and `"center"`. Use the CSS [text-align](../web-css/Web-CSS-Reference-Properties-text-align--b67fb403b7.md) property instead.
- [HTMLTableCellElement.axis](https://developer.mozilla.org/en-US/docs/Web/API/HTMLTableCellElement/axis) *[deprecated]*
  - : A string containing a name grouping cells in virtual. It reflects the obsolete [`axis`](../web-html/Web-HTML-Reference-Elements-td--c2b3782eca.md) attribute.
- [HTMLTableCellElement.bgColor](https://developer.mozilla.org/en-US/docs/Web/API/HTMLTableCellElement/bgColor) *[deprecated]*
  - : A string containing the background color of the cells. It reflects the obsolete [`bgColor`](../web-html/Web-HTML-Reference-Elements-td--c2b3782eca.md) attribute.
- [HTMLTableCellElement.ch](https://developer.mozilla.org/en-US/docs/Web/API/HTMLTableCellElement/ch) *[deprecated]*
  - : A string containing one single character. This character is the one to align all the cells of a column on. It reflects the [`char`](../web-html/Web-HTML-Reference-Elements-td--c2b3782eca.md) and defaults to the decimal points associated with the language, e.g., `'.'` for English, or `','` for French. This property was optional and was not very well supported.
- [HTMLTableCellElement.chOff](https://developer.mozilla.org/en-US/docs/Web/API/HTMLTableCellElement/chOff) *[deprecated]*
  - : A string containing an integer indicating how many characters must be left at the right (for left-to-right scripts; or at the left for right-to-left scripts) of the character defined by `HTMLTableCellElement.ch`. This property was optional and was not very well supported.
- [HTMLTableCellElement.height](https://developer.mozilla.org/en-US/docs/Web/API/HTMLTableCellElement/height) *[deprecated]*
  - : A string containing a length of pixel of the hinted height of the cell. It reflects the obsolete [`height`](../web-html/Web-HTML-Reference-Elements-td--c2b3782eca.md) attribute.
- [HTMLTableCellElement.noWrap](https://developer.mozilla.org/en-US/docs/Web/API/HTMLTableCellElement/noWrap) *[deprecated]*
  - : A boolean value reflecting the `nowrap` attribute and indicating if cell content can be broken into several lines.
- [HTMLTableCellElement.vAlign](https://developer.mozilla.org/en-US/docs/Web/API/HTMLTableCellElement/vAlign) *[deprecated]*
  - : A string representing an enumerated value indicating how the content of the cell must be vertically aligned. It reflects the [`valign`](../web-html/Web-HTML-Reference-Elements-td--c2b3782eca.md) attribute and can have one of the following values: `"top"`, `"middle"`, `"bottom"`, or `"baseline"`. Use the CSS [vertical-align](../web-css/Web-CSS-Reference-Properties-vertical-align--9e126d3125.md) property instead.
- [HTMLTableCellElement.width](https://developer.mozilla.org/en-US/docs/Web/API/HTMLTableCellElement/width) *[deprecated]*
  - : A string specifying the number of pixels wide the cell should be drawn, if possible. This property reflects the also obsolete [`width`](../web-html/Web-HTML-Reference-Elements-td--c2b3782eca.md) attribute. Use the CSS [width](../web-css/Web-CSS-Reference-Properties-width--b5ceaed3be.md) property instead.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLTableCellElement)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLTableCellElement)

## See also

- The HTML elements implementing this interface: [th](../web-html/Web-HTML-Reference-Elements-th--70adc90eee.md) and [td](../web-html/Web-HTML-Reference-Elements-td--c2b3782eca.md).
