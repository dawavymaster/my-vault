---
title: MDN — `<tfoot>` HTML table foot element
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/tfoot
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 269d4576001e5b5776079b8333a1b03aceaabe0810d922b32fb1e4f9b699518f
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 878
---

# MDN — `<tfoot>` HTML table foot element

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Enumerated](../glossary/Glossary-Enumerated--ef6dcec200.md) · [Semantics](../glossary/Glossary-Semantics--70821ccdb8.md) · [HTML table basics](../learn_web_development/Learn_web_development-Core-Structuring_content-HTML_table_basics--3e6b0fe439.md) · [HTMLTableSectionElement](../web-api/Web-API-HTMLTableSectionElement--e480624837.md) · [ARIA: rowgroup role](../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-rowgroup_role--5d4de7abf7.md) · [`background-color` CSS property](../web-css/Web-CSS-Reference-Properties-background-color--6a508a7d92.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/tfoot) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/html/reference/elements/tfoot/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/html/reference/elements/tfoot/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `html-element`
- browser-compat: `html.elements.tfoot`

## Reference text

The **`<tfoot>`** [HTML](Web-HTML--861c0fcac6.md) element encapsulates a set of table rows ([tr](Web-HTML-Reference-Elements-tr--dc4f21adb3.md) elements), indicating that they comprise the foot of a table with information about the table's columns. This is usually a summary of the columns, e.g., a sum of the given numbers in a column.

[MDN InteractiveExample — HTML Demo: &lt;tfoot&gt;](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/tfoot)

```html interactive-example
<table>
  <caption>
    Council budget (in £) 2018
  </caption>
  <thead>
    <tr>
      <th scope="col">Items</th>
      <th scope="col">Expenditure</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <th scope="row">Donuts</th>
      <td>3,000</td>
    </tr>
    <tr>
      <th scope="row">Stationery</th>
      <td>18,000</td>
    </tr>
  </tbody>
  <tfoot>
    <tr>
      <th scope="row">Totals</th>
      <td>21,000</td>
    </tr>
  </tfoot>
</table>
```

```css interactive-example
thead,
tfoot {
  background-color: #2c5e77;
  color: white;
}

tbody {
  background-color: #e4f0f5;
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

th,
td {
  border: 1px solid rgb(160 160 160);
  padding: 8px 10px;
}

td {
  text-align: center;
}
```

## Attributes

This element includes the [global attributes](Web-HTML-Reference-Global_attributes--780384c16d.md).

### Deprecated attributes

The following attributes are deprecated and should not be used. They are documented below for reference when updating existing code and for historical interest only.

- `align` *[deprecated]*
  - : Specifies the horizontal alignment of each foot cell. The possible [enumerated](../glossary/Glossary-Enumerated--ef6dcec200.md) values are `left`, `center`, `right`, `justify`, and `char`. When supported, the `char` value aligns the textual content on the character defined in the [`char`](#char) attribute and on offset defined by the [`charoff`](#charoff) attribute. Use the [text-align](../web-css/Web-CSS-Reference-Properties-text-align--b67fb403b7.md) CSS property instead, as this attribute is deprecated.

- `bgcolor` *[deprecated]* [Upstream template: non-standard_inline]
  - : Defines the background color of each foot cell. The value is an HTML color; either a [6-digit hexadecimal RGB code](../web-css/Web-CSS-Reference-Values-hex-color--920ca3fa55.md), prefixed by a `#`, or a [color keyword](../web-css/Web-CSS-Reference-Values-named-color--b3c5a26326.md). Other CSS [&lt;color&gt;](https://developer.mozilla.org/en-US/docs/Web/CSS/color) values are not supported. Use the [background-color](../web-css/Web-CSS-Reference-Properties-background-color--6a508a7d92.md) CSS property instead, as this attribute is deprecated.

- `char` *[deprecated]*
  - : Does nothing. It was originally intended to specify the alignment of the content to a character of each foot cell. Typical values for this include a period (`.`) when attempting to align numbers or monetary values. If [`align`](#align) is not set to `char`, this attribute is ignored.

- `charoff` *[deprecated]*
  - : Does nothing. It was originally intended to specify the number of characters to offset the foot cell content from the alignment character specified by the [`char`](#char) attribute.

- `valign` *[deprecated]*
  - : Specifies the vertical alignment of each foot cell. The possible [enumerated](../glossary/Glossary-Enumerated--ef6dcec200.md) values are `baseline`, `bottom`, `middle`, and `top`. Use the [vertical-align](../web-css/Web-CSS-Reference-Properties-vertical-align--9e126d3125.md) CSS property instead, as this attribute is deprecated.

## Usage notes

- The `<tfoot>` is placed after any [caption](Web-HTML-Reference-Elements-caption--c22ea24ba7.md), [colgroup](Web-HTML-Reference-Elements-colgroup--62fb7ad25b.md), [thead](Web-HTML-Reference-Elements-thead--39c072ad44.md), [tbody](Web-HTML-Reference-Elements-tbody--2055da80f5.md), and [tr](Web-HTML-Reference-Elements-tr--dc4f21adb3.md) elements.
- Along with its related [thead](Web-HTML-Reference-Elements-thead--39c072ad44.md) and [tbody](Web-HTML-Reference-Elements-tbody--2055da80f5.md) elements, the `<tfoot>` element provides useful [semantic](../glossary/Glossary-Semantics--70821ccdb8.md) information and can be used when rendering for either screen or print. Specifying such table content groups also provides valuable contextual information for assistive technologies, including screen readers and search engines.
- When printing a document, in the case of a multipage table, the table foot usually specifies information that is output as an intermediate summary on each page.

## Example

See [table](Web-HTML-Reference-Elements-table--70dc05a810.md) for a complete table example introducing common standards and best practices.

### Table with footer

This example demonstrates a table divided into a head section with column headers, a body section with the table's main data, and a foot section summarizing data of one column.

#### HTML

The [thead](Web-HTML-Reference-Elements-thead--39c072ad44.md), [tbody](Web-HTML-Reference-Elements-tbody--2055da80f5.md), and `<tfoot>` elements are used to structure a basic table into [semantic](../glossary/Glossary-Semantics--70821ccdb8.md) sections. The `<tfoot>` element represents the foot section of the table, which contains a row ([tr](Web-HTML-Reference-Elements-tr--dc4f21adb3.md)) representing the calculated average of the values in the "Credits" column.

To allocate the cells in the foot to the correct columns, the [`colspan`](Web-HTML-Reference-Elements-th--70adc90eee.md) attribute is used on the [th](Web-HTML-Reference-Elements-th--70adc90eee.md) element to span row header cell across the first three table columns. The single data cell ([td](Web-HTML-Reference-Elements-td--c2b3782eca.md)) in the foot is automatically placed in the correct location, i.e., the fourth column, with the omitted [`colspan`](Web-HTML-Reference-Elements-td--c2b3782eca.md) attribute value defaulting to `1`. Additionally, the [`scope`](Web-HTML-Reference-Elements-th--70adc90eee.md) attribute is set to `row` on the header cell ([th](Web-HTML-Reference-Elements-th--70adc90eee.md)) in the foot to explicitly define that this foot header cell relates to the table cells within the same row, which in our example is the one data cell in the foot row that contains the calculated average.

```html
<table>
  <thead>
    <tr>
      <th>Student ID</th>
      <th>Name</th>
      <th>Major</th>
      <th>Credits</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>3741255</td>
      <td>Jones, Martha</td>
      <td>Computer Science</td>
      <td>240</td>
    </tr>
    <tr>
      <td>3971244</td>
      <td>Nim, Victor</td>
      <td>Russian Literature</td>
      <td>220</td>
    </tr>
    <tr>
      <td>4100332</td>
      <td>Petrov, Alexandra</td>
      <td>Astrophysics</td>
      <td>260</td>
    </tr>
  </tbody>
  <tfoot>
    <tr>
      <th colspan="3" scope="row">Average Credits</th>
      <td>240</td>
    </tr>
  </tfoot>
</table>
```

#### CSS

Some basic CSS is used to style and highlight the table foot so that the foot cells stand out from the data in the table body.

```css
tfoot {
  border-top: 3px dotted rgb(160 160 160);
  background-color: #2c5e77;
  color: white;
}

tfoot th {
  text-align: right;
}

tfoot td {
  font-weight: bold;
}

thead {
  border-bottom: 2px solid rgb(160 160 160);
  background-color: #2c5e77;
  color: white;
}

tbody {
  background-color: #e4f0f5;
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

tr > td:last-of-type {
  text-align: center;
}
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/tfoot)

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
      <td>Zero or more [tr](Web-HTML-Reference-Elements-tr--dc4f21adb3.md) elements.</td>
    </tr>
    <tr>
      <th scope="row">Tag omission</th>
      <td>
        The start tag is mandatory. The end tag may be omitted if there is no
        more content in the parent [table](Web-HTML-Reference-Elements-table--70dc05a810.md) element.
      </td>
    </tr>
    <tr>
      <th scope="row">Permitted parents</th>
      <td>
        A [table](Web-HTML-Reference-Elements-table--70dc05a810.md) element. The
        <code>&lt;tfoot&gt;</code> must appear after any
        [caption](Web-HTML-Reference-Elements-caption--c22ea24ba7.md),
        [colgroup](Web-HTML-Reference-Elements-colgroup--62fb7ad25b.md), [thead](Web-HTML-Reference-Elements-thead--39c072ad44.md),
        [tbody](Web-HTML-Reference-Elements-tbody--2055da80f5.md), and [tr](Web-HTML-Reference-Elements-tr--dc4f21adb3.md)
        elements. Note that this is the requirement in HTML.<br />Originally, in HTML4, the opposite was true: the <code>&lt;tfoot&gt;</code> element could not be placed after any
        [tbody](Web-HTML-Reference-Elements-tbody--2055da80f5.md) and [tr](Web-HTML-Reference-Elements-tr--dc4f21adb3.md)
        elements.
      </td>
    </tr>
    <tr>
      <th scope="row">Implicit ARIA role</th>
      <td>
        <code
          ><a href="../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-rowgroup_role--5d4de7abf7.md"
            >rowgroup</a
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
      <td>[HTMLTableSectionElement](../web-api/Web-API-HTMLTableSectionElement--e480624837.md)</td>
    </tr>
  </tbody>
</table>

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/tfoot)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/tfoot)

## See also

- [Learn: HTML table basics](../learn_web_development/Learn_web_development-Core-Structuring_content-HTML_table_basics--3e6b0fe439.md)
- [caption](Web-HTML-Reference-Elements-caption--c22ea24ba7.md), [col](Web-HTML-Reference-Elements-col--19342324c8.md), [colgroup](Web-HTML-Reference-Elements-colgroup--62fb7ad25b.md), [table](Web-HTML-Reference-Elements-table--70dc05a810.md), [tbody](Web-HTML-Reference-Elements-tbody--2055da80f5.md), [td](Web-HTML-Reference-Elements-td--c2b3782eca.md), [th](Web-HTML-Reference-Elements-th--70adc90eee.md), [thead](Web-HTML-Reference-Elements-thead--39c072ad44.md), [tr](Web-HTML-Reference-Elements-tr--dc4f21adb3.md): Other table-related elements
- [background-color](../web-css/Web-CSS-Reference-Properties-background-color--6a508a7d92.md): CSS property to set the background color of each foot cell
- [border](../web-css/Web-CSS-Reference-Properties-border--0cf5caaf6b.md): CSS property to control borders of foot cells
- [text-align](../web-css/Web-CSS-Reference-Properties-text-align--b67fb403b7.md): CSS property to horizontally align each foot cell content
- [vertical-align](../web-css/Web-CSS-Reference-Properties-vertical-align--9e126d3125.md): CSS property to vertically align each foot cell content
