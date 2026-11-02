---
title: MDN — `<th>` HTML table header element
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/th
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: d241f47b7361305b961f5280b938aa3a826ba456f37a16a7fea9323dc7b84d98
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 1819
---

# MDN — `<th>` HTML table header element

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Enumerated](../glossary/Glossary-Enumerated--ef6dcec200.md) · [HTML table basics](../learn_web_development/Learn_web_development-Core-Structuring_content-HTML_table_basics--3e6b0fe439.md) · [HTMLTableCellElement](../web-api/Web-API-HTMLTableCellElement--09459b8176.md) · [ARIA: columnheader role](../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-columnheader_role--ac4bf819f3.md) · [ARIA: rowheader role](../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-rowheader_role--014615a001.md) · [`background-color` CSS property](../web-css/Web-CSS-Reference-Properties-background-color--6a508a7d92.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/th) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/html/reference/elements/th/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/html/reference/elements/th/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `html-element`
- browser-compat: `html.elements.th`

## Reference text

The **`<th>`** [HTML](Web-HTML--861c0fcac6.md) element defines a cell as the header of a group of table cells and may be used as a child of the [tr](Web-HTML-Reference-Elements-tr--dc4f21adb3.md) element. The exact nature of this group is defined by the [`scope`](#scope) and [`headers`](#headers) attributes.

[MDN InteractiveExample — HTML Demo: &lt;th&gt;](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/th)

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

- `abbr`
  - : A short, abbreviated description of the header cell's content provided as an alternative label to use for the header cell when referencing the cell in other contexts. Some user-agents, such as screen readers, may present this description before the content itself.
- `colspan`
  - : A non-negative integer value indicating how many columns the header cell spans or extends. The default value is `1`. Values higher than `1000` are clipped to `1000`.
- `headers`
  - : A list of space-separated strings corresponding to the `id` attributes of the `<th>` elements that provide the headers for this header cell.
- `rowspan`
  - : A non-negative integer value indicating how many rows the header cell spans or extends. The default value is `1`; if its value is set to `0`, the header cell will extend to the end of the table grouping section ([thead](Web-HTML-Reference-Elements-thead--39c072ad44.md), [tbody](Web-HTML-Reference-Elements-tbody--2055da80f5.md), [tfoot](Web-HTML-Reference-Elements-tfoot--8a0d8d2da3.md), even if implicitly defined), that the `<th>` belongs to. Values higher than `65534` are clipped at `65534`.
- `scope`
  - : Defines the cells that the header (defined in the `<th>`) element relates to. Possible [enumerated](../glossary/Glossary-Enumerated--ef6dcec200.md) values are:
    - `row`: the header relates to all cells of the row it belongs to;
    - `col`: the header relates to all cells of the column it belongs to;
    - `rowgroup`: the header belongs to a rowgroup and relates to all of its cells;
    - `colgroup`: the header belongs to a colgroup and relates to all of its cells.

    If the `scope` attribute is not specified, or its value is not `row`, `col`, `rowgroup`, or `colgroup`, then browsers automatically select the set of cells to which the header cell applies.

### Deprecated attributes

The following attributes are deprecated and should not be used. They are documented below for reference when updating existing code and for historical interest only.

- `align` *[deprecated]*
  - : Specifies the horizontal alignment of the header cell. The possible [enumerated](../glossary/Glossary-Enumerated--ef6dcec200.md) values are `left`, `center`, `right`, `justify`, and `char`. When supported, the `char` value aligns the textual content on the character defined in the [`char`](#char) attribute and the offset defined by the [`charoff`](#charoff) attribute. Use the [text-align](../web-css/Web-CSS-Reference-Properties-text-align--b67fb403b7.md) CSS property instead, as this attribute is deprecated.

- `axis` *[deprecated]*
  - : Contains a list of space-separated strings, each corresponding to the `id` attribute of a group of cells that the header cell applies to. Use the [`scope`](#scope) attribute instead, as this attribute is deprecated.

- `bgcolor` *[deprecated]*
  - : Defines the background color of the header cell. The value is an HTML color; either a [6-digit hexadecimal RGB code](../web-css/Web-CSS-Reference-Values-hex-color--920ca3fa55.md), prefixed by a `#`, or a [color keyword](../web-css/Web-CSS-Reference-Values-named-color--b3c5a26326.md). Other CSS [&lt;color&gt;](https://developer.mozilla.org/en-US/docs/Web/CSS/color) values are not supported. Use the [background-color](../web-css/Web-CSS-Reference-Properties-background-color--6a508a7d92.md) CSS property instead, as this attribute is deprecated.

- `char` *[deprecated]*
  - : Does nothing. It was originally intended to specify the alignment of the content to a character of the header cell. Typical values for this include a period (`.`) when attempting to align numbers or monetary values. If [`align`](#align) is not set to `char`, this attribute is ignored.

- `charoff` *[deprecated]*
  - : Does nothing. It was originally intended to specify the number of characters to offset the header cell content from the alignment character specified by the [`char`](#char) attribute.

- `height` *[deprecated]*
  - : Defines a recommended header cell height. Use the [height](../web-css/Web-CSS-Reference-Properties-height--40f535d07f.md) CSS property instead, as this attribute is deprecated.

- `valign` *[deprecated]*
  - : Specifies the vertical alignment of the header cell. The possible [enumerated](../glossary/Glossary-Enumerated--ef6dcec200.md) values are `baseline`, `bottom`, `middle`, and `top`. Use the [vertical-align](../web-css/Web-CSS-Reference-Properties-vertical-align--9e126d3125.md) CSS property instead, as this attribute is deprecated.

- `width` *[deprecated]*
  - : Defines a recommended header cell width. Use the [width](../web-css/Web-CSS-Reference-Properties-width--b5ceaed3be.md) CSS property instead, as this attribute is deprecated.

## Usage notes

- The `<th>` may only be used within a [tr](Web-HTML-Reference-Elements-tr--dc4f21adb3.md) element.
- In simple contexts, using the [`scope`](#scope) attribute on header cells (`<th>` elements) is redundant because [`scope`](#scope) is inferred. However, certain assistive technologies may fail to infer correctly, so specifying header scope may improve user experiences.
- When using the [`colspan`](#colspan) and [`rowspan`](#rowspan) attributes to span header cells across multiple columns and rows, cells without these attributes defined (with a default value of `1`) are automatically fitted into free available spaces in the table structure that span 1x1 cells, as illustrated in the following figure:

  [Source image: Illustration demonstrating column and row spanning of table cells: cells 1, 3, and 4 spanning two rows; cell 2 spanning two columns; cells 5 and 6 fitting into the available cells that are the second and third columns in the second row](https://developer.mozilla.org/shared-assets/images/diagrams/html/table/column-row-span.png)

  > [!NOTE]
  > These attributes must not be used to overlap cells.

## Examples

See [table](Web-HTML-Reference-Elements-table--70dc05a810.md) for a complete table example introducing common standards and best practices.

### Basic column and row headers

This example uses `<th>` elements to introduce column and row headers in a basic table structure.

#### HTML

The first row ([tr](Web-HTML-Reference-Elements-tr--dc4f21adb3.md) element) contains the column headers (`<th>` elements), which act as "titles" for the columns to make it easier to understand the information in the columns and identify the data. To indicate that each column header relates to all cells in the corresponding column, the [`scope`](#scope) attribute is set to `col` (column).

The remaining rows contain the main data of the table. Each of these rows has a row header (`<th>` element) introduced as the first cell. This creates a column with row headers as the first column of the table. Similar to the column headers, the [`scope`](#scope) attribute is set to `row` to specify which cells each row header relates to, which in the example below are all data cells ([td](Web-HTML-Reference-Elements-td--c2b3782eca.md) elements) in each `row`.

> [!NOTE]
> Normally, the grouping elements [thead](Web-HTML-Reference-Elements-thead--39c072ad44.md) and [tbody](Web-HTML-Reference-Elements-tbody--2055da80f5.md) are used to group rows with headers into the respective table head and body sections. These elements are omitted in this example to reduce complexity and enable focusing on the use of header cells.

```html
<table>
  <tr>
    <th scope="col">Symbol</th>
    <th scope="col">Code word</th>
    <th scope="col">Pronunciation</th>
  </tr>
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

Some basic CSS is used to style the table and its cells. We use CSS [attribute selectors](../web-css/Web-CSS-Reference-Selectors-Attribute_selectors--03a89582bc.md) to target header cells based on their [`scope`](#scope) attribute values, highlighting column and row headers (`<th>` elements) and differentiating them each other and from the data cells ([td](Web-HTML-Reference-Elements-td--c2b3782eca.md)).

```css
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

tr:nth-of-type(odd) td {
  background-color: #eeeeee;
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

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/th)

### Column and row spanning

This example extends and enhances the basic table from the [previous example](#basic_column_and_row_headers) by adding a second row for additional column headers.

#### HTML

An additional table row ([tr](Web-HTML-Reference-Elements-tr--dc4f21adb3.md) element) is added as the second header row of the table with two additional column headers (`<th>` elements). In this way, the "Pronunciation" column is split into two columns, one for the IPA (International Phonetic Alphabet) notation and one for the respelling (the original pronunciation column). The corresponding data cells ([td](Web-HTML-Reference-Elements-td--c2b3782eca.md) elements) are added to each subsequent row.

As shown in the [usage notes](#usage_notes), the [`colspan`](#colspan) and [`rowspan`](#rowspan) attributes can be used for the `<th>` elements to allocate the header cells to the correct columns and rows. To achieve a "two-row" header in the table structure, the first two header cells within the first [tr](Web-HTML-Reference-Elements-tr--dc4f21adb3.md) element are spanned across two rows. The third header cell is spanned two columns wide (remaining in the first row). This setup leaves two available areas in the third and fourth columns in the second row, where the two headers within the second [tr](Web-HTML-Reference-Elements-tr--dc4f21adb3.md) element are automatically placed, with the default value being `1` for the [`colspan`](#colspan) and [`rowspan`](#rowspan) attributes.

> [!NOTE]
> Normally, [thead](Web-HTML-Reference-Elements-thead--39c072ad44.md) and [tbody](Web-HTML-Reference-Elements-tbody--2055da80f5.md) elements are used to group rows with headers into the respective table head and body sections. This is not implemented in this example to focus on the headers and spanning and reduce the example's complexity.

```html
<table>
  <tr>
    <th scope="col" rowspan="2">Symbol</th>
    <th scope="col" rowspan="2">Code word</th>
    <th scope="col" colspan="2">Pronunciation</th>
  </tr>
  <tr>
    <th scope="col">IPA</th>
    <th scope="col">Respelling</th>
  </tr>
  <tr>
    <th scope="row">A</th>
    <td>Alfa</td>
    <td>ˈælfa</td>
    <td>AL fah</td>
  </tr>
  <tr>
    <th scope="row">B</th>
    <td>Bravo</td>
    <td>ˈbraːˈvo</td>
    <td>BRAH voh</td>
  </tr>
  <tr>
    <th scope="row">C</th>
    <td>Charlie</td>
    <td>ˈtʃɑːli</td>
    <td>CHAR lee</td>
  </tr>
  <tr>
    <th scope="row">D</th>
    <td>Delta</td>
    <td>ˈdeltɑ</td>
    <td>DELL tah</td>
  </tr>
</table>
```

#### CSS

The CSS is unchanged from the [previous example](#basic_column_and_row_headers).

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

th[scope="col"] {
  background-color: #505050;
  color: white;
}

th[scope="row"] {
  background-color: #d6ecd4;
}

tr:nth-of-type(odd) td {
  background-color: #eeeeee;
}
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/th)

### Associate header cells with other header cells

For more complex relationships between header cells, using `th` elements with the [`scope`](#scope) attribute alone may not be sufficient for assistive technologies, especially screen readers.

#### HTML

To improve the [accessibility](https://developer.mozilla.org/en-US/docs/Glossary/accessibility) of the [previous example](#column_and_row_spanning) and to allow screen readers, for example, to speak the headers associated with each header cell, the [`headers`](#headers) attribute can be introduced along with [`id`](Web-HTML-Reference-Global_attributes-id--d3003a89cd.md) attributes. Because of the way the "Pronunciation" column is split into two columns in the example, introducing a "two row" header, assistive technologies such as screen readers may not be able to identify which additional header cells (`th` elements) the "Pronunciation" header cell is related to and vice versa. Therefore, the [`headers`](#headers) attribute is used on the "Pronunciation", "IPA", and "Respelling" header cells to associate the related header cells based on the values of the unique identifiers from the added [`id`](Web-HTML-Reference-Global_attributes-id--d3003a89cd.md) attributes in the form of a space-separated list.

> [!NOTE]
> It's recommended to use more descriptive and useful values for the [`id`](Web-HTML-Reference-Global_attributes-id--d3003a89cd.md) attribute. Each `id` in a document must be unique to that document. In this example, the `id` values are single characters to maintain focus on the concept of the [`headers`](#headers) attribute.

```html
<table>
  <tr>
    <th scope="col" rowspan="2">Symbol</th>
    <th scope="col" rowspan="2">Code word</th>
    <th scope="col" colspan="2" id="p" headers="i r">Pronunciation</th>
  </tr>
  <tr>
    <th scope="col" id="i" headers="p">IPA</th>
    <th scope="col" id="r" headers="p">Respelling</th>
  </tr>
  <tr>
    <th scope="row">A</th>
    <td>Alfa</td>
    <td>ˈælfa</td>
    <td>AL fah</td>
  </tr>
  <tr>
    <th scope="row">B</th>
    <td>Bravo</td>
    <td>ˈbraːˈvo</td>
    <td>BRAH voh</td>
  </tr>
  <tr>
    <th scope="row">C</th>
    <td>Charlie</td>
    <td>ˈtʃɑːli</td>
    <td>CHAR lee</td>
  </tr>
  <tr>
    <th scope="row">D</th>
    <td>Delta</td>
    <td>ˈdeltɑ</td>
    <td>DELL tah</td>
  </tr>
</table>
```

#### Result

The [visual result](#result_2) is unchanged from the [previous example table](#column_and_row_spanning).

## Technical summary

<table class="properties">
  <tbody>
    <tr>
      <th scope="row">
        <a href="Web-HTML-Guides-Content_categories--d5aed06c6f.md"
          >Content categories</a
        >
      </th>
      <td>None.</td>
    </tr>
    <tr>
      <th scope="row">Permitted content</th>
      <td>
        <a href="Web-HTML-Guides-Content_categories--d5aed06c6f.md"
          >Flow content</a
        >, but with no header, footer, sectioning content, or heading content
        descendants.
      </td>
    </tr>
    <tr>
      <th scope="row">Tag omission</th>
      <td>
        The start tag is mandatory.<br />The end tag may be omitted, if it is
        immediately followed by a <code>&lt;th&gt;</code> or
        [td](Web-HTML-Reference-Elements-td--c2b3782eca.md) element or if there are no more data in its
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
        <a href="../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-columnheader_role--ac4bf819f3.md"><code>columnheader</code></a> or <a href="../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-rowheader_role--014615a001.md"><code>rowheader</code></a>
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

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/th)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/th)

## See also

- [Learn: HTML table basics](../learn_web_development/Learn_web_development-Core-Structuring_content-HTML_table_basics--3e6b0fe439.md)
- [caption](Web-HTML-Reference-Elements-caption--c22ea24ba7.md), [col](Web-HTML-Reference-Elements-col--19342324c8.md), [colgroup](Web-HTML-Reference-Elements-colgroup--62fb7ad25b.md), [table](Web-HTML-Reference-Elements-table--70dc05a810.md), [tbody](Web-HTML-Reference-Elements-tbody--2055da80f5.md), [td](Web-HTML-Reference-Elements-td--c2b3782eca.md), [tfoot](Web-HTML-Reference-Elements-tfoot--8a0d8d2da3.md), [thead](Web-HTML-Reference-Elements-thead--39c072ad44.md), [tr](Web-HTML-Reference-Elements-tr--dc4f21adb3.md): Other table-related elements
- [background-color](../web-css/Web-CSS-Reference-Properties-background-color--6a508a7d92.md): CSS property to set the background color of each header cell
- [border](../web-css/Web-CSS-Reference-Properties-border--0cf5caaf6b.md): CSS property to control borders of header cells
- [height](../web-css/Web-CSS-Reference-Properties-height--40f535d07f.md): CSS property to control the recommended header cell height
- [text-align](../web-css/Web-CSS-Reference-Properties-text-align--b67fb403b7.md): CSS property to horizontally align each header cell content
- [vertical-align](../web-css/Web-CSS-Reference-Properties-vertical-align--9e126d3125.md): CSS property to vertically align each header cell content
- [width](../web-css/Web-CSS-Reference-Properties-width--b5ceaed3be.md): CSS property to control the recommended header cell width
- [:nth-of-type](../web-css/Web-CSS-Reference-Selectors--nth-of-type--d14fb903ca.md), [:first-of-type](https://developer.mozilla.org/en-US/docs/Web/CSS/:first-of-type), [:last-of-type](https://developer.mozilla.org/en-US/docs/Web/CSS/:last-of-type): CSS pseudo-classes to select the desired header cells
