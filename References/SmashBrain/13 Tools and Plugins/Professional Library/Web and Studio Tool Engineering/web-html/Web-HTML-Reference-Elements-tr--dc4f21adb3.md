---
title: MDN — `<tr>` HTML table row element
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/tr
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 77740a92e0f5c23300ce0bfe0f5f849a1d9c64f2d10fb985aec6d318651e8106
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 1316
---

# MDN — `<tr>` HTML table row element

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Enumerated](../glossary/Glossary-Enumerated--ef6dcec200.md) · [HTML table basics](../learn_web_development/Learn_web_development-Core-Structuring_content-HTML_table_basics--3e6b0fe439.md) · [HTMLCollection](../web-api/Web-API-HTMLCollection--b7c66c538d.md) · [HTMLTableRowElement](../web-api/Web-API-HTMLTableRowElement--cc43986cf6.md) · [Node: appendChild() method](../web-api/Web-API-Node-appendChild--4f942c0924.md) · [Node: removeChild() method](../web-api/Web-API-Node-removeChild--aabdaded22.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/tr) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/html/reference/elements/tr/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/html/reference/elements/tr/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `html-element`
- browser-compat: `html.elements.tr`

## Reference text

The **`<tr>`** [HTML](Web-HTML--861c0fcac6.md) element defines a row of cells in a table. The row's cells can then be established using a mix of [td](Web-HTML-Reference-Elements-td--c2b3782eca.md) (data cell) and [th](Web-HTML-Reference-Elements-th--70adc90eee.md) (header cell) elements.

[MDN InteractiveExample — HTML Demo: &lt;tr&gt;](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/tr)

```html interactive-example
<table>
  <caption>
    Alien football stars
  </caption>
  <thead>
    <tr>
      <th scope="col">Player</th>
      <th scope="col">Gloobles</th>
      <th scope="col">Za'taak</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <th scope="row">TR-7</th>
      <td>7</td>
      <td>4,569</td>
    </tr>
    <tr>
      <th scope="row">Khiresh Odo</th>
      <td>7</td>
      <td>7,223</td>
    </tr>
    <tr>
      <th scope="row">Mia Oolong</th>
      <td>9</td>
      <td>6,219</td>
    </tr>
  </tbody>
</table>
```

```css interactive-example
th,
td {
  border: 1px solid rgb(160 160 160);
  padding: 8px 10px;
}

th[scope="col"] {
  background-color: #505050;
  color: white;
}

th[scope="row"] {
  background-color: #d6ecd4;
}

td {
  text-align: center;
}

tr:nth-of-type(even) {
  background-color: #eeeeee;
}

table {
  border-collapse: collapse;
  border: 2px solid rgb(140 140 140);
  font-family: sans-serif;
  font-size: 0.8rem;
  letter-spacing: 1px;
}

caption {
  caption-side: bottom;
  padding: 10px;
}
```

## Attributes

This element includes the [global attributes](Web-HTML-Reference-Global_attributes--780384c16d.md).

### Deprecated attributes

The following attributes are deprecated and should not be used. They are documented below for reference when updating existing code and for historical interest only.

- `align` *[deprecated]*
  - : Specifies the horizontal alignment of each row cell. The possible [enumerated](../glossary/Glossary-Enumerated--ef6dcec200.md) values are `left`, `center`, `right`, `justify`, and `char`. When supported, the `char` value aligns the textual content on the character defined in the [`char`](#char) attribute and on offset defined by the [`charoff`](#charoff) attribute. Use the [text-align](../web-css/Web-CSS-Reference-Properties-text-align--b67fb403b7.md) CSS property instead, as this attribute is deprecated.

- `bgcolor` *[deprecated]*
  - : Defines the background color of each row cell. The value is an HTML color; either a [6-digit hexadecimal RGB code](../web-css/Web-CSS-Reference-Values-hex-color--920ca3fa55.md), prefixed by a `#`, or a [color keyword](../web-css/Web-CSS-Reference-Values-named-color--b3c5a26326.md). Other CSS [&lt;color&gt;](https://developer.mozilla.org/en-US/docs/Web/CSS/color) values are not supported. Use the [background-color](../web-css/Web-CSS-Reference-Properties-background-color--6a508a7d92.md) CSS property instead, as this attribute is deprecated.

- `char` *[deprecated]*
  - : Specifies the alignment of the content to a character of each row cell. Typical values for this include a period (`.`) when attempting to align numbers or monetary values. If [`align`](#align) is not set to `char`, this attribute is ignored.

- `charoff` *[deprecated]*
  - : Specifies the number of characters to offset the row cell content from the alignment character specified by the [`char`](#char) attribute.

- `valign` *[deprecated]*
  - : Specifies the vertical alignment of each row cell. The possible [enumerated](../glossary/Glossary-Enumerated--ef6dcec200.md) values are `baseline`, `bottom`, `middle`, and `top`. Use the [vertical-align](../web-css/Web-CSS-Reference-Properties-vertical-align--9e126d3125.md) CSS property instead, as this attribute is deprecated.

## Usage notes

- The `<tr>` element is valid as a child of a [thead](Web-HTML-Reference-Elements-thead--39c072ad44.md), [tbody](Web-HTML-Reference-Elements-tbody--2055da80f5.md), or [tfoot](Web-HTML-Reference-Elements-tfoot--8a0d8d2da3.md) element only.
- If the `<tr>` is placed as a direct child of its parent [table](Web-HTML-Reference-Elements-table--70dc05a810.md) element, the `<tbody>` parent is implied and browsers will add the `<tbody>` to the markup.
- The implied `<tbody>` parent is only supported if the `<table>` otherwise has no child `<tbody>` elements, and only if the `<tr>` is included after any [caption](Web-HTML-Reference-Elements-caption--c22ea24ba7.md), [colgroup](Web-HTML-Reference-Elements-colgroup--62fb7ad25b.md), and `<thead>` elements.
- The CSS pseudo-classes [:nth-of-type](../web-css/Web-CSS-Reference-Selectors--nth-of-type--d14fb903ca.md), [:first-of-type](https://developer.mozilla.org/en-US/docs/Web/CSS/:first-of-type), and [:last-of-type](https://developer.mozilla.org/en-US/docs/Web/CSS/:last-of-type) are often useful for selecting the desired set of rows and their data and header cells ([td](Web-HTML-Reference-Elements-td--c2b3782eca.md) and [th](Web-HTML-Reference-Elements-th--70adc90eee.md) elements).
- When a `<tr>` is included as a direct child of the `<table>`, as the browser adds a `<tbody>` to the markup, CSS selectors such as `table > tr` may not work as expected or at all.

## Examples

See [table](Web-HTML-Reference-Elements-table--70dc05a810.md) for a complete table example introducing common standards and best practices.

### Basic row setup

This example demonstrates a table with four rows and three columns, where the first column contains headers for the row data cells.

#### HTML

Four `<tr>` elements are used to create four table rows. Each row contains three cells - one header cell ([th](Web-HTML-Reference-Elements-th--70adc90eee.md)) and two data cells ([td](Web-HTML-Reference-Elements-td--c2b3782eca.md)) - creating three columns. The [`scope`](Web-HTML-Reference-Elements-th--70adc90eee.md) attribute set on each header cell specifies which cells they relate to, which in this example is all data cells within the `row`.

```html
<table>
  <tbody>
    <tr>
      <th scope="row">A</th>
      <td>Alfa</td>
      <td>AL fah</td>
    </tr>
    <tr>
      <th scope="row">B</th>
      <td>Bravo</td>
      <td>BRAH voh</td>
    </tr>
    <tr>
      <th scope="row">C</th>
      <td>Charlie</td>
      <td>CHAR lee</td>
    </tr>
    <tr>
      <th scope="row">D</th>
      <td>Delta</td>
      <td>DELL tah</td>
    </tr>
  </tbody>
</table>
```

#### CSS

The CSS [:nth-of-type](../web-css/Web-CSS-Reference-Selectors--nth-of-type--d14fb903ca.md) pseudo-class is used to select every `odd` row and set the [background-color](../web-css/Web-CSS-Reference-Properties-background-color--6a508a7d92.md) of those rows to a slightly darker tone, creating a so-called "zebra stripe" effect. This alternating background makes the rows of data in the table easier to parse and read—imagine having many rows and columns and trying to find some data in a particular row. In addition, the row header cells ([th](Web-HTML-Reference-Elements-th--70adc90eee.md) elements) are highlighted with a [background-color](../web-css/Web-CSS-Reference-Properties-background-color--6a508a7d92.md) to distinguish them from the data cells ([td](Web-HTML-Reference-Elements-td--c2b3782eca.md) elements).

```css
tr:nth-of-type(odd) {
  background-color: #eeeeee;
}

tr th[scope="row"] {
  background-color: #d6ecd4;
}
```

```css hidden
table {
  border-collapse: collapse;
  border: 2px solid rgb(140 140 140);
  font-family: sans-serif;
  font-size: 0.8rem;
  letter-spacing: 1px;
}

th,
td {
  border: 1px solid rgb(160 160 160);
  padding: 8px 10px;
}
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/tr)

### Header row

This example extends the basic table from the [previous example](#basic_row_setup) by adding a header row as the first row of the table.

#### HTML

An additional table row (`<tr>`) is added as the first row of the table with column header cells ([th](Web-HTML-Reference-Elements-th--70adc90eee.md)) providing a header for each column. We put this row in a [thead](Web-HTML-Reference-Elements-thead--39c072ad44.md) grouping element to indicate this is the header of the table. The [`scope`](Web-HTML-Reference-Elements-th--70adc90eee.md) attribute is added to each header cell (`<th>`) within this head row to explicitly specify that each header cell relates to all the cells within its own column, even though those cells are in the [tbody](Web-HTML-Reference-Elements-tbody--2055da80f5.md).

```html
<table>
  <thead>
    <tr>
      <th scope="col">Symbol</th>
      <th scope="col">Code word</th>
      <th scope="col">Pronunciation</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <th scope="row">A</th>
      <td>Alfa</td>
      <td>AL fah</td>
    </tr>
    <tr>
      <th scope="row">B</th>
      <td>Bravo</td>
      <td>BRAH voh</td>
    </tr>
    <tr>
      <th scope="row">C</th>
      <td>Charlie</td>
      <td>CHAR lee</td>
    </tr>
    <tr>
      <th scope="row">D</th>
      <td>Delta</td>
      <td>DELL tah</td>
    </tr>
  </tbody>
</table>
```

#### CSS

The CSS is nearly unchanged from the [previous example](#basic_row_setup), except for some additional styling to highlight the "header row" so that the headers of the columns stand out from the other cells.

```css
tr:nth-of-type(odd) {
  background-color: #eeeeee;
}

tr th[scope="col"] {
  background-color: #505050;
  color: white;
}

tr th[scope="row"] {
  background-color: #d6ecd4;
}
```

```css hidden
table {
  border-collapse: collapse;
  border: 2px solid rgb(140 140 140);
  font-family: sans-serif;
  font-size: 0.8rem;
  letter-spacing: 1px;
}

th,
td {
  border: 1px solid rgb(160 160 160);
  padding: 8px 10px;
}
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/tr)

### Sorting rows

There are no native methods for sorting the rows (`<tr>` elements) of a [table](Web-HTML-Reference-Elements-table--70dc05a810.md). But using [Array.prototype.sort()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Array/prototype/sort), [Node.removeChild](../web-api/Web-API-Node-removeChild--aabdaded22.md), and [Node.appendChild](../web-api/Web-API-Node-appendChild--4f942c0924.md), a custom `sort()` function can be implemented in JavaScript to sort an [HTMLCollection](../web-api/Web-API-HTMLCollection--b7c66c538d.md) of `<tr>` elements.

#### HTML

A [tbody](Web-HTML-Reference-Elements-tbody--2055da80f5.md) element is used in this basic table to mark the body section of the table and to include three rows (`<tr>` elements) with data ([td](Web-HTML-Reference-Elements-td--c2b3782eca.md) elements), creating one column with numbers in descending order.

```html
<table>
  <tbody>
    <tr>
      <td>3</td>
    </tr>
    <tr>
      <td>2</td>
    </tr>
    <tr>
      <td>1</td>
    </tr>
  </tbody>
</table>
```

#### JavaScript

In the JavaScript code below, the created `sort()` function is attached to the [tbody](Web-HTML-Reference-Elements-tbody--2055da80f5.md) element so that it sorts the table cells in order of increasing value and updates the display accordingly.

```js
HTMLTableSectionElement.prototype.sort = function (cb) {
  Array.from(this.rows)
    .sort(cb)
    .forEach((e) => this.appendChild(this.removeChild(e)));
};

document
  .querySelector("table")
  .tBodies[0].sort((a, b) => a.textContent.localeCompare(b.textContent));
```

```css hidden
table {
  border-collapse: collapse;
  border: 2px solid rgb(140 140 140);
  font-family: sans-serif;
  font-size: 0.8rem;
  letter-spacing: 1px;
}

td {
  border: 1px solid rgb(160 160 160);
  padding: 4px 8px;
}
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/tr)

### Sorting rows with a click on header cells

This example extends the basic table from the [previous example](#sorting_rows) by making the sorting interactive and independent for multiple columns.

#### HTML

An additional data cell ([td](Web-HTML-Reference-Elements-td--c2b3782eca.md) element) is added to each row (`<tr>` element) within the table body ([tbody](Web-HTML-Reference-Elements-tbody--2055da80f5.md) element) to create a second column with letters in ascending order. Using the [thead](Web-HTML-Reference-Elements-thead--39c072ad44.md) element, a head section is added before the body section to introduce a head row with table header cells ([th](Web-HTML-Reference-Elements-th--70adc90eee.md) element). These header cells are used in the JavaScript code below to make them clickable and then to perform the corresponding sorting when activated per click.

```html
<table>
  <thead>
    <tr>
      <th>Numbers</th>
      <th>Letters</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>3</td>
      <td>A</td>
    </tr>
    <tr>
      <td>2</td>
      <td>B</td>
    </tr>
    <tr>
      <td>1</td>
      <td>C</td>
    </tr>
  </tbody>
</table>
```

#### JavaScript

A click event handler is added to each table header ([th](Web-HTML-Reference-Elements-th--70adc90eee.md) element) of each [table](Web-HTML-Reference-Elements-table--70dc05a810.md) in the [document](https://developer.mozilla.org/en-US/docs/Web/API/HTMLDocument); it sorts all the rows (`<tr>` elements) of the [tbody](Web-HTML-Reference-Elements-tbody--2055da80f5.md) based on the contents of the data cells ([td](Web-HTML-Reference-Elements-td--c2b3782eca.md) elements) contained in the rows.

> [!NOTE]
> This solution assumes that the [td](Web-HTML-Reference-Elements-td--c2b3782eca.md) elements are populated by raw text with no descendant elements.

```js
const allTables = document.querySelectorAll("table");

for (const table of allTables) {
  const tBody = table.tBodies[0];
  const rows = Array.from(tBody.rows);
  const headerCells = table.tHead.rows[0].cells;

  for (const th of headerCells) {
    const cellIndex = th.cellIndex;

    th.addEventListener("click", () => {
      rows.sort((tr1, tr2) => {
        const tr1Text = tr1.cells[cellIndex].textContent;
        const tr2Text = tr2.cells[cellIndex].textContent;
        return tr1Text.localeCompare(tr2Text);
      });

      tBody.append(...rows);
    });
  }
}
```

```css hidden
table {
  border-collapse: collapse;
  border: 2px solid rgb(140 140 140);
  font-family: sans-serif;
  font-size: 0.8rem;
  letter-spacing: 1px;
}

th,
td {
  border: 1px solid rgb(160 160 160);
  padding: 4px 8px;
}

th {
  background-color: #505050;
  color: white;
  cursor: pointer;
}
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/tr)

> [!NOTE]
> To be usable and accessible, the header cell of each sortable column must be identifiable as a sorting button and each must define whether the column is currently sorted in ascending or descending order visually and with the [`aria-sort`](../web-accessibility/Web-Accessibility-ARIA-Reference-Attributes-aria-sort--75bff3d5aa.md) attribute. See the [ARIA Authoring Practices Guide](https://www.w3.org/WAI/ARIA/apg/)'s [sortable table example](https://www.w3.org/WAI/ARIA/apg/patterns/table/examples/sortable-table/) for more information.

## Technical summary

<table class="properties">
  <tbody>
    <tr>
      <th scope="row">
        <a href="Web-HTML-Guides-Content_categories--d5aed06c6f.md"
          >Content categories</a
        >
      </th>
      <td>None</td>
    </tr>
    <tr>
      <th scope="row">Permitted content</th>
      <td>
        Zero or more [td](Web-HTML-Reference-Elements-td--c2b3782eca.md) and/or
        [th](Web-HTML-Reference-Elements-th--70adc90eee.md) elements;
        [script-supporting elements](https://developer.mozilla.org/en-US/docs/Glossary/script-supporting%20element)
        ([script](Web-HTML-Reference-Elements-script--95b9671d49.md) and
        [template](Web-HTML-Reference-Elements-template--d459404402.md)) are also allowed.
      </td>
    </tr>
    <tr>
      <th scope="row">Tag omission</th>
      <td>
        Start tag is mandatory. End tag may be omitted if the
        <code>&lt;tr&gt;</code> element is immediately followed by a
        <code>&lt;tr&gt;</code> element, or if the row is the last element
        in its parent table group ([thead](Web-HTML-Reference-Elements-thead--39c072ad44.md),
        [tbody](Web-HTML-Reference-Elements-tbody--2055da80f5.md) or [tfoot](Web-HTML-Reference-Elements-tfoot--8a0d8d2da3.md))
        element.
      </td>
    </tr>
    <tr>
      <th scope="row">Permitted parents</th>
      <td>
        [table](Web-HTML-Reference-Elements-table--70dc05a810.md) (only if the table has no child
        [tbody](Web-HTML-Reference-Elements-tbody--2055da80f5.md) element, and even then only after any
        [caption](Web-HTML-Reference-Elements-caption--c22ea24ba7.md),
        [colgroup](Web-HTML-Reference-Elements-colgroup--62fb7ad25b.md), and
        [thead](Web-HTML-Reference-Elements-thead--39c072ad44.md) elements); otherwise, the parent must
        be a [thead](Web-HTML-Reference-Elements-thead--39c072ad44.md), [tbody](Web-HTML-Reference-Elements-tbody--2055da80f5.md) or
        [tfoot](Web-HTML-Reference-Elements-tfoot--8a0d8d2da3.md) element.
      </td>
    </tr>
    <tr>
      <th scope="row">Implicit ARIA role</th>
      <td>
        <code
          ><a href="../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-row_role--28119c0489.md"
            >row</a
          ></code
        >
      </td>
    </tr>
    <tr>
      <th scope="row">Permitted ARIA roles</th>
      <td>Any</td>
    </tr>
    <tr>
      <th scope="row">DOM interface</th>
      <td>[HTMLTableRowElement](../web-api/Web-API-HTMLTableRowElement--cc43986cf6.md)</td>
    </tr>
  </tbody>
</table>

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/tr)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/tr)

## See also

- [Learn: HTML table basics](../learn_web_development/Learn_web_development-Core-Structuring_content-HTML_table_basics--3e6b0fe439.md)
- [caption](Web-HTML-Reference-Elements-caption--c22ea24ba7.md), [col](Web-HTML-Reference-Elements-col--19342324c8.md), [colgroup](Web-HTML-Reference-Elements-colgroup--62fb7ad25b.md), [table](Web-HTML-Reference-Elements-table--70dc05a810.md), [tbody](Web-HTML-Reference-Elements-tbody--2055da80f5.md), [td](Web-HTML-Reference-Elements-td--c2b3782eca.md), [tfoot](Web-HTML-Reference-Elements-tfoot--8a0d8d2da3.md), [th](Web-HTML-Reference-Elements-th--70adc90eee.md), [thead](Web-HTML-Reference-Elements-thead--39c072ad44.md): Other table-related elements
- [background-color](../web-css/Web-CSS-Reference-Properties-background-color--6a508a7d92.md): CSS property to set the background color of each row cell
- [border](../web-css/Web-CSS-Reference-Properties-border--0cf5caaf6b.md): CSS property to control borders of row cells
- [text-align](../web-css/Web-CSS-Reference-Properties-text-align--b67fb403b7.md): CSS property to horizontally align each row cell content
- [vertical-align](../web-css/Web-CSS-Reference-Properties-vertical-align--9e126d3125.md): CSS property to vertically align each row cell content
- [:nth-of-type](../web-css/Web-CSS-Reference-Selectors--nth-of-type--d14fb903ca.md), [:first-of-type](https://developer.mozilla.org/en-US/docs/Web/CSS/:first-of-type), [:last-of-type](https://developer.mozilla.org/en-US/docs/Web/CSS/:last-of-type): CSS pseudo-classes to select the desired row cells
