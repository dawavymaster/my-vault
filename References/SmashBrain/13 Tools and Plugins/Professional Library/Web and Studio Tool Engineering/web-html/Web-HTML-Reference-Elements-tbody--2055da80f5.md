---
title: MDN — `<tbody>` HTML table body element
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/tbody
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: f5cfd5db7a5801e00dad6136b60bf7a9053c1cc383caed5dbaa2b4cb4f7d9d3b
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 1350
---

# MDN — `<tbody>` HTML table body element

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Selector (CSS)](../glossary/Glossary-CSS_Selector--e754f1cd46.md) · [Enumerated](../glossary/Glossary-Enumerated--ef6dcec200.md) · [Semantics](../glossary/Glossary-Semantics--70821ccdb8.md) · [HTML table basics](../learn_web_development/Learn_web_development-Core-Structuring_content-HTML_table_basics--3e6b0fe439.md) · [HTMLTableSectionElement](../web-api/Web-API-HTMLTableSectionElement--e480624837.md) · [ARIA: rowgroup role](../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-rowgroup_role--5d4de7abf7.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/tbody) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/html/reference/elements/tbody/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/html/reference/elements/tbody/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `html-element`
- browser-compat: `html.elements.tbody`

## Reference text

The **`<tbody>`** [HTML](Web-HTML--861c0fcac6.md) element encapsulates a set of table rows ([tr](Web-HTML-Reference-Elements-tr--dc4f21adb3.md) elements), indicating that they comprise the body of a table's (main) data.

[MDN InteractiveExample — HTML Demo: &lt;tbody&gt;](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/tbody)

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
  - : Specifies the horizontal alignment of each body cell. The possible [enumerated](../glossary/Glossary-Enumerated--ef6dcec200.md) values are `left`, `center`, `right`, `justify`, and `char`. When supported, the `char` value aligns the textual content on the character defined in the [`char`](#char) attribute and on offset defined by the [`charoff`](#charoff) attribute. Use the [text-align](../web-css/Web-CSS-Reference-Properties-text-align--b67fb403b7.md) CSS property instead, as this attribute is deprecated.

- `bgcolor` *[deprecated]* [Upstream template: non-standard_inline]
  - : Defines the background color of each body cell. The value is an HTML color; either a [6-digit hexadecimal RGB code](../web-css/Web-CSS-Reference-Values-hex-color--920ca3fa55.md), prefixed by a `#`, or a [color keyword](../web-css/Web-CSS-Reference-Values-named-color--b3c5a26326.md). Other CSS [&lt;color&gt;](https://developer.mozilla.org/en-US/docs/Web/CSS/color) values are not supported. Use the [background-color](../web-css/Web-CSS-Reference-Properties-background-color--6a508a7d92.md) CSS property instead, as this attribute is deprecated.

- `char` *[deprecated]*
  - : Specifies the alignment of the content to a character of each body cell. Typical values for this include a period (`.`) when attempting to align numbers or monetary values. If [`align`](#align) is not set to `char`, this attribute is ignored.

- `charoff` *[deprecated]*
  - : Specifies the number of characters to offset the body cell content from the alignment character specified by the [`char`](#char) attribute.

- `valign` *[deprecated]*
  - : Specifies the vertical alignment of each body cell. The possible [enumerated](../glossary/Glossary-Enumerated--ef6dcec200.md) values are `baseline`, `bottom`, `middle`, and `top`. Use the [vertical-align](../web-css/Web-CSS-Reference-Properties-vertical-align--9e126d3125.md) CSS property instead, as this attribute is deprecated.

## Usage notes

- The `<tbody>` is placed after any [caption](Web-HTML-Reference-Elements-caption--c22ea24ba7.md), [colgroup](Web-HTML-Reference-Elements-colgroup--62fb7ad25b.md), and [thead](Web-HTML-Reference-Elements-thead--39c072ad44.md) elements.
- If [tr](Web-HTML-Reference-Elements-tr--dc4f21adb3.md) elements are specified as direct children of the [table](Web-HTML-Reference-Elements-table--70dc05a810.md) (see "tag omission" in the [technical summary](#technical_summary) for a description of when this is valid), then the markup generated by the browser will include a `<tbody>` element that encapsulates them. As a result, CSS selectors such as `table > tr` will not select these elements. See also the [Not specifying a body](#not_specifying_a_body) example.
- It's permitted to use more than one `<tbody>` per table as long as they are all consecutive. This allows you to divide the rows ([tr](Web-HTML-Reference-Elements-tr--dc4f21adb3.md) elements) in large tables into sections, each of which may be separately formatted if so desired. If not marked up to be consecutive elements, browsers will correct this author error, ensuring any [thead](Web-HTML-Reference-Elements-thead--39c072ad44.md) and [tfoot](Web-HTML-Reference-Elements-tfoot--8a0d8d2da3.md) elements are rendered as the first and last elements of the table, respectively.
- Along with its related [thead](Web-HTML-Reference-Elements-thead--39c072ad44.md) and [tfoot](Web-HTML-Reference-Elements-tfoot--8a0d8d2da3.md) elements, the `<tbody>` element provides useful [semantic](../glossary/Glossary-Semantics--70821ccdb8.md) information and can be used when rendering for either screen or print. Specifying such table content groups also provides valuable contextual information for assistive technologies, including screen readers and search engines.
- When printing a document, in the case of a multipage table, the [thead](Web-HTML-Reference-Elements-thead--39c072ad44.md) and [tfoot](Web-HTML-Reference-Elements-tfoot--8a0d8d2da3.md) elements usually specify information that remains the same—or at least very similar—on each page, while the `<tbody>` element's contents generally will differ from page to page.
- When a table is presented in a screen context (such as a window) that is not large enough to display the entire table, the [user agent](https://developer.mozilla.org/en-US/docs/Glossary/user%20agent) may let the user scroll the contents of the [thead](Web-HTML-Reference-Elements-thead--39c072ad44.md), `<tbody>`, [tfoot](Web-HTML-Reference-Elements-tfoot--8a0d8d2da3.md), and [caption](Web-HTML-Reference-Elements-caption--c22ea24ba7.md) blocks separately from one another for the same parent [table](Web-HTML-Reference-Elements-table--70dc05a810.md).

## Examples

See [table](Web-HTML-Reference-Elements-table--70dc05a810.md) for a complete table example introducing common standards and best practices.

### Not specifying a body

This example demonstrates that the browser automatically encapsulates [tr](Web-HTML-Reference-Elements-tr--dc4f21adb3.md) elements within a `<tbody>` element if the rows are not nested within a table grouping element (`<tbody>`, `<tfoot>`, or `<thead>`) and are, as in this example, the direct children of the [table](Web-HTML-Reference-Elements-table--70dc05a810.md) element.

#### HTML

Here, a very basic table with some table rows ([tr](Web-HTML-Reference-Elements-tr--dc4f21adb3.md) elements) containing data ([td](Web-HTML-Reference-Elements-td--c2b3782eca.md) elements) about students is created.

```html
<table>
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
</table>
```

#### CSS

Note the CSS in the example, where a [background-color](../web-css/Web-CSS-Reference-Properties-background-color--6a508a7d92.md) is specified for the `<tbody>` element and the `tbody` is used as a part of an additional [CSS selector](../glossary/Glossary-CSS_Selector--e754f1cd46.md). Alternatively, [browser developer tools](https://developer.mozilla.org/en-US/docs/Glossary/developer_tools) can be used to check the presence of the `<tbody>` element in the [DOM](https://developer.mozilla.org/en-US/docs/Glossary/dom).

```css
tbody {
  background-color: #e4f0f5;
}

tbody > tr > td:last-of-type {
  width: 60px;
  text-align: center;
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

td {
  border: 1px solid rgb(160 160 160);
  padding: 8px 10px;
}
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/tbody)

### Basic body structure

This example extends and enhances the basic table from the [previous example](#not_specifying_a_body).

#### HTML

We introduce a table head ([thead](Web-HTML-Reference-Elements-thead--39c072ad44.md) element) and explicitly use a `<tbody>` element to structure the table into [semantic](../glossary/Glossary-Semantics--70821ccdb8.md) sections. The table head contains the column headers ([th](Web-HTML-Reference-Elements-th--70adc90eee.md) elements). The `<tbody>` element represents the body section of the table, which contains a number of rows ([tr](Web-HTML-Reference-Elements-tr--dc4f21adb3.md) elements) with the table's main data, which is the data of each student.

The use of such table content groups and [semantic](../glossary/Glossary-Semantics--70821ccdb8.md) markup is not only useful for visual presentation (via CSS styling) and contextual information for assistive technologies; moreover, the explicit use of the `<tbody>` element helps the browser to create the intended table structure, avoiding unwanted results.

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
</table>
```

#### CSS

The CSS is nearly unchanged from the [previous example](#not_specifying_a_body), except for some basic styling to highlight the table head so that the headers of the columns stand out from the data in the table body. As in the [example above](#not_specifying_a_body), the `tbody` [type selector](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/Type_selectors) is used to style the body cells.

```css
tbody {
  background-color: #e4f0f5;
}

tbody > tr > td:last-of-type {
  text-align: center;
}

thead {
  border-bottom: 2px solid rgb(160 160 160);
  background-color: #2c5e77;
  color: white;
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

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/tbody)

### Multiple bodies

This example extends and enhances the table from the [example above](#basic_body_structure) even more by introducing multiple body sections.

Using multiple `<tbody>` elements allows creating row groupings within a table. Each table body can potentially have its own head row or rows; however, _there may only be one [thead](Web-HTML-Reference-Elements-thead--39c072ad44.md) element per table_! Because of that, [tr](Web-HTML-Reference-Elements-tr--dc4f21adb3.md) with [th](Web-HTML-Reference-Elements-th--70adc90eee.md) elements can be used to create headers within each `<tbody>`.

#### HTML

Building on the table in the [previous basic example](#basic_body_structure), more students are added and, instead of listing each student's major on each row, the students are grouped by major. Note that each major is enclosed within its own `<tbody>` block, with the first row ([tr](Web-HTML-Reference-Elements-tr--dc4f21adb3.md) element) serving as the head of the block, displaying the major title within a [th](Web-HTML-Reference-Elements-th--70adc90eee.md) element that uses the [`colspan`](Web-HTML-Reference-Elements-th--70adc90eee.md) attribute to span the header across all three columns of the table. Each remaining row within each major's `<tbody>` represents one student.

```html
<table>
  <thead>
    <tr>
      <th>Student ID</th>
      <th>Name</th>
      <th>Credits</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <th colspan="3">Computer Science</th>
    </tr>
    <tr>
      <td>3741255</td>
      <td>Jones, Martha</td>
      <td>240</td>
    </tr>
    <tr>
      <td>4077830</td>
      <td>Pierce, Benjamin</td>
      <td>200</td>
    </tr>
    <tr>
      <td>5151701</td>
      <td>Kirk, James</td>
      <td>230</td>
    </tr>
  </tbody>
  <tbody>
    <tr>
      <th colspan="3">Russian Literature</th>
    </tr>
    <tr>
      <td>3971244</td>
      <td>Nim, Victor</td>
      <td>220</td>
    </tr>
  </tbody>
  <tbody>
    <tr>
      <th colspan="3">Astrophysics</th>
    </tr>
    <tr>
      <td>4100332</td>
      <td>Petrov, Alexandra</td>
      <td>260</td>
    </tr>
    <tr>
      <td>8892377</td>
      <td>Toyota, Hiroko</td>
      <td>240</td>
    </tr>
  </tbody>
</table>
```

#### CSS

Most of the CSS is unchanged. However, a slightly more subtle style is added for header cells contained directly within a `<tbody>` (as opposed to those that reside in the [thead](Web-HTML-Reference-Elements-thead--39c072ad44.md)). This is used for the headers indicating each table section's corresponding major.

```css
tbody > tr > th {
  border-top: 2px solid rgb(160 160 160);
  border-bottom: 1px solid rgb(140 140 140);
  background-color: #e4f0f5;
  font-weight: normal;
}

tbody {
  background-color: whitesmoke;
}

thead {
  background-color: #2c5e77;
  color: white;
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
  padding: 6px 8px;
  text-align: left;
}

tbody > tr > td:last-of-type {
  text-align: center;
}
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/tbody)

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
        A <code>&lt;tbody&gt;</code> element's start tag can be omitted if the first thing inside the <code>&lt;tbody&gt;</code> element is a [tr](Web-HTML-Reference-Elements-tr--dc4f21adb3.md) element, and if the element is not immediately preceded by a <code>&lt;tbody&gt;</code>, [thead](Web-HTML-Reference-Elements-thead--39c072ad44.md), or [tfoot](Web-HTML-Reference-Elements-tfoot--8a0d8d2da3.md) element whose end tag has been omitted. (It can't be omitted if the element is empty.)
        A <code>&lt;tbody&gt;</code> element's end tag can be omitted if the <code>&lt;tbody&gt;</code> element is immediately followed by a <code>&lt;tbody&gt;</code> or [tfoot](Web-HTML-Reference-Elements-tfoot--8a0d8d2da3.md) element, or if there is no more content in the parent element.
      </td>
    </tr>
    <tr>
      <th scope="row">Permitted parents</th>
      <td>
        Within the required parent [table](Web-HTML-Reference-Elements-table--70dc05a810.md) element,
        the <code>&lt;tbody&gt;</code> element can be added after any
        [caption](Web-HTML-Reference-Elements-caption--c22ea24ba7.md), [colgroup](Web-HTML-Reference-Elements-colgroup--62fb7ad25b.md),
        and [thead](Web-HTML-Reference-Elements-thead--39c072ad44.md) elements.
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

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/tbody)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/tbody)

## See also

- [Learn: HTML table basics](../learn_web_development/Learn_web_development-Core-Structuring_content-HTML_table_basics--3e6b0fe439.md)
- [caption](Web-HTML-Reference-Elements-caption--c22ea24ba7.md), [col](Web-HTML-Reference-Elements-col--19342324c8.md), [colgroup](Web-HTML-Reference-Elements-colgroup--62fb7ad25b.md), [table](Web-HTML-Reference-Elements-table--70dc05a810.md), [td](Web-HTML-Reference-Elements-td--c2b3782eca.md), [tfoot](Web-HTML-Reference-Elements-tfoot--8a0d8d2da3.md), [th](Web-HTML-Reference-Elements-th--70adc90eee.md), [thead](Web-HTML-Reference-Elements-thead--39c072ad44.md), [tr](Web-HTML-Reference-Elements-tr--dc4f21adb3.md): Other table-related elements
- [background-color](../web-css/Web-CSS-Reference-Properties-background-color--6a508a7d92.md): CSS property to set the background color of each body cell
- [border](../web-css/Web-CSS-Reference-Properties-border--0cf5caaf6b.md): CSS property to control borders of body cells
- [text-align](../web-css/Web-CSS-Reference-Properties-text-align--b67fb403b7.md): CSS property to horizontally align each body cell content
- [vertical-align](../web-css/Web-CSS-Reference-Properties-vertical-align--9e126d3125.md): CSS property to vertically align each body cell content
