---
title: MDN — `<td>` HTML table data cell element
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/td
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 75fef6e44f9e0e27d359a144c6733e00a86d8921b945d8bce8a41ae721bd1fce
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 1576
---

# MDN — `<td>` HTML table data cell element

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Enumerated](../glossary/Glossary-Enumerated--ef6dcec200.md) · [HTML table basics](../learn_web_development/Learn_web_development-Core-Structuring_content-HTML_table_basics--3e6b0fe439.md) · [HTMLTableCellElement](../web-api/Web-API-HTMLTableCellElement--09459b8176.md) · [ARIA: cell role](../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-cell_role--950e3274a5.md) · [ARIA: grid role](../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-grid_role--d968c0cc6b.md) · [ARIA: gridcell role](../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-gridcell_role--9bf391e278.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/td) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/html/reference/elements/td/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/html/reference/elements/td/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `html-element`
- browser-compat: `html.elements.td`

## Reference text

The **`<td>`** [HTML](Web-HTML--861c0fcac6.md) element defines a cell of a table that contains data and may be used as a child of the [tr](Web-HTML-Reference-Elements-tr--dc4f21adb3.md) element.

[MDN InteractiveExample — HTML Demo: &lt;td&gt;](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/td)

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

- `colspan`
  - : Contains a non-negative integer value that indicates how many columns the data cell spans or extends. The default value is `1`. Values higher than `1000` are clipped to `1000`.
- `headers`
  - : Contains a list of space-separated strings, each corresponding to the `id` attribute of the [th](Web-HTML-Reference-Elements-th--70adc90eee.md) elements that provide headings for this table cell.
- `rowspan`
  - : Contains a non-negative integer value that indicates for how many rows the data cell spans or extends. The default value is `1`; if its value is set to `0`, it extends until the end of the table grouping section ([thead](Web-HTML-Reference-Elements-thead--39c072ad44.md), [tbody](Web-HTML-Reference-Elements-tbody--2055da80f5.md), [tfoot](Web-HTML-Reference-Elements-tfoot--8a0d8d2da3.md), even if implicitly defined), that the cell belongs to. Values higher than `65534` are clipped to `65534`.

### Deprecated attributes

The following attributes are deprecated and should not be used. They are documented below for reference when updating existing code and for historical interest only.

- `abbr` *[deprecated]*
  - : Contains a short abbreviated description of the data cell's content. Some user-agents, such as speech readers, may present this description before the content itself. Put the abbreviated content inside the cell and place the (longer) description in the [`title`](Web-HTML-Reference-Global_attributes-title--47469b3d06.md) attribute, as this attribute is deprecated. Or, preferably, include the content within the data cell, and use CSS to [visually clip overflowing text](../web-css/Web-CSS-Reference-Properties-text-overflow--5e2eb0a55f.md).

- `align` *[deprecated]*
  - : Specifies the horizontal alignment of the data cell. The possible [enumerated](../glossary/Glossary-Enumerated--ef6dcec200.md) values are `left`, `center`, `right`, `justify`, and `char`. When supported, the `char` value aligns the textual content on the character defined in the [`char`](#char) attribute and the offset defined by the [`charoff`](#charoff) attribute. Use the [text-align](../web-css/Web-CSS-Reference-Properties-text-align--b67fb403b7.md) CSS property instead, as this attribute is deprecated.

- `axis` *[deprecated]*
  - : Contains a list of space-separated strings, each corresponding to the `id` attribute of a group of cells that the data cell applies to.

- `bgcolor` *[deprecated]*
  - : Defines the background color of the data cell. The value is an HTML color; either a [6-digit hexadecimal RGB code](../web-css/Web-CSS-Reference-Values-hex-color--920ca3fa55.md), prefixed by a `#`, or a [color keyword](../web-css/Web-CSS-Reference-Values-named-color--b3c5a26326.md). Other CSS [&lt;color&gt;](https://developer.mozilla.org/en-US/docs/Web/CSS/color) values are not supported. Use the [background-color](../web-css/Web-CSS-Reference-Properties-background-color--6a508a7d92.md) CSS property instead, as this attribute is deprecated.

- `char` *[deprecated]*
  - : Does nothing. It was originally intended to specify the alignment of the content to a character of the data cell. Typical values for this include a period (`.`) when attempting to align numbers or monetary values. If [`align`](#align) is not set to `char`, this attribute is ignored.

- `charoff` *[deprecated]*
  - : Does nothing. It was originally intended to specify the number of characters to offset the data cell content from the alignment character specified by the [`char`](#char) attribute.

- `height` *[deprecated]*
  - : Defines a recommended data cell height. Use the [height](../web-css/Web-CSS-Reference-Properties-height--40f535d07f.md) CSS property instead, as this attribute is deprecated.

- `scope` *[deprecated]*
  - : Defines the cells that the header (defined in the [th](Web-HTML-Reference-Elements-th--70adc90eee.md)) element relates to. The possible [enumerated](../glossary/Glossary-Enumerated--ef6dcec200.md) values are `row`, `col`, `rowgroup`, and `colgroup`. Only use this attribute with the [th](Web-HTML-Reference-Elements-th--70adc90eee.md) element to define the row or column for which it is a header, as this attribute is deprecated for the `<td>` element.

- `valign` *[deprecated]*
  - : Specifies the vertical alignment of the data cell. The possible [enumerated](../glossary/Glossary-Enumerated--ef6dcec200.md) values are `baseline`, `bottom`, `middle`, and `top`. Use the [vertical-align](../web-css/Web-CSS-Reference-Properties-vertical-align--9e126d3125.md) CSS property instead, as this attribute is deprecated.

- `width` *[deprecated]*
  - : Defines a recommended data cell width. Use the [width](../web-css/Web-CSS-Reference-Properties-width--b5ceaed3be.md) CSS property instead, as this attribute is deprecated.

## Usage notes

- The `<td>` may only be used within a [tr](Web-HTML-Reference-Elements-tr--dc4f21adb3.md) element.
- When using the [`colspan`](#colspan) and [`rowspan`](#rowspan) attributes to span data cells across multiple columns and rows, cells without these attributes defined (with a default value of `1`) are automatically fitted into free available spaces in the table structure that span 1x1 cells, as illustrated in the following figure:

  [Source image: Illustration demonstrating column and row spanning of table cells: cells 1, 3, and 4 spanning two rows; cell 2 spanning two columns; cells 5 and 6 fitting into the available cells that are the second and third columns in the second row](https://developer.mozilla.org/shared-assets/images/diagrams/html/table/column-row-span.png)

  > [!NOTE]
  > These attributes must not be used to overlap cells.

## Examples

See [table](Web-HTML-Reference-Elements-table--70dc05a810.md) for a complete table example introducing common standards and best practices.

### Basic data cells

This example uses `<td>` elements along with other table-related elements to introduce a basic table with data about the phonetic alphabet.

#### HTML

Some table rows ([tr](Web-HTML-Reference-Elements-tr--dc4f21adb3.md) elements) contain both header cells ([th](Web-HTML-Reference-Elements-th--70adc90eee.md) elements) and data cell `<td>` elements. The [th](Web-HTML-Reference-Elements-th--70adc90eee.md) element that is the first child of each row forms the first column of the table, with each `<th>` providing the row header for the data cells within that row. Each corresponding `<td>` element contains data aligned with its respective column header and row header cell.

> [!NOTE]
> Normally, a table head group with column headers would be implemented to make it easier to understand the information in the columns. The [thead](Web-HTML-Reference-Elements-thead--39c072ad44.md) and [tbody](Web-HTML-Reference-Elements-tbody--2055da80f5.md) elements would be used to group such rows of headers and data into the respective table head and body sections. This is not implemented in this example to focus on the data cells and reduce the complexity of this example.

```html
<table>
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
</table>
```

#### CSS

Some basic CSS is used to style the table and its cells. CSS [attribute selectors](../web-css/Web-CSS-Reference-Selectors-Attribute_selectors--03a89582bc.md) and the [:nth-of-type](../web-css/Web-CSS-Reference-Selectors--nth-of-type--d14fb903ca.md) pseudo-class are used to alternate the appearance of the cells to make the information in the table easier to understand and identify.

```css
td,
th {
  border: 1px solid rgb(160 160 160);
  padding: 8px 10px;
}

tr:nth-of-type(odd) td {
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
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/td)

### Column and row spanning

This example extends and enhances the basic table from the [previous example](#basic_data_cells) by adding an additional "ABC" cell.

#### HTML

An additional data cell (`<td>` element) is introduced within the first row ([tr](Web-HTML-Reference-Elements-tr--dc4f21adb3.md) element). This creates a fourth column in the table.

Using the [`rowspan`](#rowspan) attribute, the "ABC" cell is spanned across the first three rows of the table. The last data cells of the subsequent rows each span two columns. This is done using the [`colspan`](#colspan) attribute, aligning them correctly within the table structure. Note that an additional row ([tr](Web-HTML-Reference-Elements-tr--dc4f21adb3.md) element) is added to the table to illustrate this.

```html
<table>
  <tr>
    <th scope="row">A</th>
    <td>Alfa</td>
    <td>AL fah</td>
    <td rowspan="3">ABC</td>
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
    <td colspan="2">DELL tah</td>
  </tr>
  <tr>
    <th scope="row">E</th>
    <td>Echo</td>
    <td colspan="2">ECK oh</td>
  </tr>
</table>
```

#### CSS

The [:first-of-type](https://developer.mozilla.org/en-US/docs/Web/CSS/:first-of-type) and [:last-of-type](https://developer.mozilla.org/en-US/docs/Web/CSS/:last-of-type) pseudo-classes are used in the CSS to select and style the added "ABC" data cell.

```css
tr:first-of-type td:last-of-type {
  width: 60px;
  background-color: #505050;
  color: white;
  font-weight: bold;
  text-align: center;
}

td,
th {
  border: 1px solid rgb(160 160 160);
  padding: 8px 10px;
}

tr:nth-of-type(odd) td {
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
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/td)

### Associate data cells with header cells

For more complex relationships between data cells (`<td>` elements) and header cells ([th](Web-HTML-Reference-Elements-th--70adc90eee.md) elements), using [th](Web-HTML-Reference-Elements-th--70adc90eee.md) elements with the [`scope`](Web-HTML-Reference-Elements-th--70adc90eee.md) attribute alone may not be sufficient for assistive technologies, especially screen readers.

#### HTML

To improve the [accessibility](https://developer.mozilla.org/en-US/docs/Glossary/accessibility) of the [previous example](#column_and_row_spanning) and to allow screen readers, for example, to speak the headers associated with each data cell, the [`headers`](#headers) attribute can be introduced along with [`id`](Web-HTML-Reference-Global_attributes-id--d3003a89cd.md) attributes. Each row header cell ([th](Web-HTML-Reference-Elements-th--70adc90eee.md) element) associated with the "ABC" data cell, i.e., the letters "A", "B", and "C", is given a unique identifier with the [`id`](Web-HTML-Reference-Global_attributes-id--d3003a89cd.md) attribute. The "ABC" data cell (`<td>` element) then uses these `id` values in a space-separated list for the [`headers`](#headers) attribute.

> [!NOTE]
> It's recommended to use more descriptive and useful values for the [`id`](Web-HTML-Reference-Global_attributes-id--d3003a89cd.md) attribute. Each `id` in a document must be unique to that document. In this example, the `id` values are single characters to maintain focus on the concept of the [`headers`](#headers) attribute.

```html
<table>
  <tr>
    <th id="a" scope="row">A</th>
    <td>Alfa</td>
    <td>AL fah</td>
    <td headers="a b c" rowspan="3">ABC</td>
  </tr>
  <tr>
    <th id="b" scope="row">B</th>
    <td>Bravo</td>
    <td>BRAH voh</td>
  </tr>
  <tr>
    <th id="c" scope="row">C</th>
    <td>Charlie</td>
    <td>CHAR lee</td>
  </tr>
  <tr>
    <th scope="row">D</th>
    <td>Delta</td>
    <td colspan="2">DELL tah</td>
  </tr>
  <tr>
    <th scope="row">E</th>
    <td>Echo</td>
    <td colspan="2">ECK oh</td>
  </tr>
</table>
```

#### Result

While the [visual result](#result_2) is unchanged from the [previous example table](#column_and_row_spanning), each data cell (`<td>`) is now explicitly associated with its row header cell (`<th>`).

## Technical summary

<table class="properties">
  <tbody>
    <tr>
      <th scope="row">
        <a href="Web-HTML-Guides-Content_categories--d5aed06c6f.md"
          >Content categories</a
        >
      </th>
      <td>Sectioning root.</td>
    </tr>
    <tr>
      <th scope="row">Permitted content</th>
      <td>
        <a href="Web-HTML-Guides-Content_categories--d5aed06c6f.md"
          >Flow content</a
        >.
      </td>
    </tr>
    <tr>
      <th scope="row">Tag omission</th>
      <td>
        The start tag is mandatory.<br />The end tag may be omitted, if it is
        immediately followed by a [th](Web-HTML-Reference-Elements-th--70adc90eee.md) or
        <code>&lt;td&gt;</code> element or if there are no more data in its
        parent element.
      </td>
    </tr>
    <tr>
      <th scope="row">Permitted parents</th>
      <td>A [tr](Web-HTML-Reference-Elements-tr--dc4f21adb3.md) element.</td>
    </tr>
    <tr>
      <th scope="row">Implicit ARIA role</th>
      <td>
        <code
          ><a href="../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-cell_role--950e3274a5.md"
            >cell</a
          ></code
        >
        if a descendant of a [table](Web-HTML-Reference-Elements-table--70dc05a810.md) element, or <code
          ><a href="../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-gridcell_role--9bf391e278.md"
            >gridcell</a
          ></code
        >
        if a descendant of an element with <code
          ><a href="../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-grid_role--d968c0cc6b.md"
            >grid</a
          ></code
        > role
      </td>
    </tr>
    <tr>
      <th scope="row">Permitted ARIA roles</th>
      <td>Any</td>
    </tr>
    <tr>
      <th scope="row">DOM interface</th>
      <td>[HTMLTableCellElement](../web-api/Web-API-HTMLTableCellElement--09459b8176.md)</td>
    </tr>
  </tbody>
</table>

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/td)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/td)

## See also

- [Learn: HTML table basics](../learn_web_development/Learn_web_development-Core-Structuring_content-HTML_table_basics--3e6b0fe439.md)
- [caption](Web-HTML-Reference-Elements-caption--c22ea24ba7.md), [col](Web-HTML-Reference-Elements-col--19342324c8.md), [colgroup](Web-HTML-Reference-Elements-colgroup--62fb7ad25b.md), [table](Web-HTML-Reference-Elements-table--70dc05a810.md), [tbody](Web-HTML-Reference-Elements-tbody--2055da80f5.md), [tfoot](Web-HTML-Reference-Elements-tfoot--8a0d8d2da3.md), [th](Web-HTML-Reference-Elements-th--70adc90eee.md), [thead](Web-HTML-Reference-Elements-thead--39c072ad44.md), [tr](Web-HTML-Reference-Elements-tr--dc4f21adb3.md): Other table-related elements
- [background-color](../web-css/Web-CSS-Reference-Properties-background-color--6a508a7d92.md): CSS property to set the background color of each data cell
- [border](../web-css/Web-CSS-Reference-Properties-border--0cf5caaf6b.md): CSS property to control borders of data cells
- [height](../web-css/Web-CSS-Reference-Properties-height--40f535d07f.md): CSS property to control the recommended data cell height
- [text-align](../web-css/Web-CSS-Reference-Properties-text-align--b67fb403b7.md): CSS property to horizontally align each data cell content
- [vertical-align](../web-css/Web-CSS-Reference-Properties-vertical-align--9e126d3125.md): CSS property to vertically align each data cell content
- [width](../web-css/Web-CSS-Reference-Properties-width--b5ceaed3be.md): CSS property to control the recommended data cell width
- [:nth-of-type](../web-css/Web-CSS-Reference-Selectors--nth-of-type--d14fb903ca.md), [:first-of-type](https://developer.mozilla.org/en-US/docs/Web/CSS/:first-of-type), [:last-of-type](https://developer.mozilla.org/en-US/docs/Web/CSS/:last-of-type): CSS pseudo-classes to select the desired data cells
