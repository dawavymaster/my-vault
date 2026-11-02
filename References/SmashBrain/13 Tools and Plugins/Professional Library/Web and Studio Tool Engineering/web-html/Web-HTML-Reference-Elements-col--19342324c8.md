---
title: MDN — `<col>` HTML table column element
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/col
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: e15f15975eb9130f3b932dbc8b674a223b9c6039412f39e50d85b40731003cb9
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 1263
---

# MDN — `<col>` HTML table column element

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Enumerated](../glossary/Glossary-Enumerated--ef6dcec200.md) · [`background` CSS property](../web-css/Web-CSS-Reference-Properties-background--4ffa7cb394.md) · [`background-color` CSS property](../web-css/Web-CSS-Reference-Properties-background-color--6a508a7d92.md) · [`border` CSS property](../web-css/Web-CSS-Reference-Properties-border--0cf5caaf6b.md) · [`min-width` CSS property](../web-css/Web-CSS-Reference-Properties-min-width--d983542a20.md) · [`text-align` CSS property](../web-css/Web-CSS-Reference-Properties-text-align--b67fb403b7.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/col) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/html/reference/elements/col/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/html/reference/elements/col/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `html-element`
- browser-compat: `html.elements.col`

## Reference text

The **`<col>`** [HTML](Web-HTML--861c0fcac6.md) element defines one or more columns in a column group represented by its parent [colgroup](Web-HTML-Reference-Elements-colgroup--62fb7ad25b.md) element. The `<col>` element is only valid as a child of a [colgroup](Web-HTML-Reference-Elements-colgroup--62fb7ad25b.md) element that has no [`span`](Web-HTML-Reference-Elements-colgroup--62fb7ad25b.md) attribute defined.

[MDN InteractiveExample — HTML Demo: &lt;col&gt;](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/col)

```html interactive-example
<table>
  <caption>
    Superheros and sidekicks
  </caption>
  <colgroup>
    <col />
    <col span="2" class="batman" />
    <col span="2" class="flash" />
  </colgroup>
  <thead>
    <tr>
      <td></td>
      <th scope="col">Batman</th>
      <th scope="col">Robin</th>
      <th scope="col">The Flash</th>
      <th scope="col">Kid Flash</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <th scope="row">Skill</th>
      <td>Smarts, strong</td>
      <td>Dex, acrobat</td>
      <td>Super speed</td>
      <td>Super speed</td>
    </tr>
  </tbody>
</table>
```

```css interactive-example
.batman {
  background-color: #d7d9f2;
}

.flash {
  background-color: #ffe8d4;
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
  padding: 8px 6px;
}

td {
  text-align: center;
}
```

## Attributes

This element includes the [global attributes](Web-HTML-Reference-Global_attributes--780384c16d.md).

- `span`
  - : Specifies the number of consecutive columns the `<col>` element spans. The value must be a positive integer greater than zero. If not present, its default value is `1`.

### Deprecated attributes

The following attributes are deprecated and should not be used. They are documented below for reference when updating existing code and for historical interest only.

- `align` *[deprecated]*
  - : Specifies the horizontal alignment of each column cell. The possible [enumerated](../glossary/Glossary-Enumerated--ef6dcec200.md) values are `left`, `center`, `right`, `justify`, and `char`. When supported, the `char` value aligns the textual content on the character defined in the [`char`](#char) attribute and on offset defined by the [`charoff`](#charoff) attribute. Note that this attribute overrides the specified [`align`](Web-HTML-Reference-Elements-colgroup--62fb7ad25b.md) of its [colgroup](Web-HTML-Reference-Elements-colgroup--62fb7ad25b.md) parent element. Use the [text-align](../web-css/Web-CSS-Reference-Properties-text-align--b67fb403b7.md) CSS property on the [td](Web-HTML-Reference-Elements-td--c2b3782eca.md) and [th](Web-HTML-Reference-Elements-th--70adc90eee.md) elements instead, as this attribute is deprecated.

    > [!NOTE]
    > Setting `text-align` on the `<col>` element has no effect as `<col>` has no descendants, and therefore no elements inherit from it.
    >
    > If the table does not use a [`colspan`](Web-HTML-Reference-Elements-td--c2b3782eca.md) attribute, use the `td:nth-of-type(an+b)` CSS selector. Set `a` to zero and `b` to the position of the column in the table, e.g., `td:nth-of-type(2) { text-align: right; }` to right-align the second column cells.
    >
    > If the table does use a [`colspan`](Web-HTML-Reference-Elements-td--c2b3782eca.md) attribute, the effect can be achieved by combining adequate CSS attribute selectors like `[colspan=n]`, though this is not trivial.

- `bgcolor` *[deprecated]*
  - : Defines the background color of each column cell. The value is an HTML color; either a [6-digit hexadecimal RGB code](../web-css/Web-CSS-Reference-Values-hex-color--920ca3fa55.md), prefixed by a `#`, or a [color keyword](../web-css/Web-CSS-Reference-Values-named-color--b3c5a26326.md). Other CSS [&lt;color&gt;](https://developer.mozilla.org/en-US/docs/Web/CSS/color) values are not supported. Use the [background-color](../web-css/Web-CSS-Reference-Properties-background-color--6a508a7d92.md) CSS property instead, as this attribute is deprecated.

- `char` *[deprecated]*
  - : Does nothing. It was originally intended to specify the alignment of the content to a character of each column cell. Typical values for this include a period (`.`) when attempting to align numbers or monetary values. If [`align`](#align) is not set to `char`, this attribute is ignored, though it will still override the specified [`char`](Web-HTML-Reference-Elements-colgroup--62fb7ad25b.md) of its [colgroup](Web-HTML-Reference-Elements-colgroup--62fb7ad25b.md) parent element.

- `charoff` *[deprecated]*
  - : Does nothing. It was originally intended to specify the number of characters to offset the column cell content from the alignment character specified by the [`char`](#char) attribute.

- `valign` *[deprecated]*
  - : Specifies the vertical alignment of each column cell. The possible [enumerated](../glossary/Glossary-Enumerated--ef6dcec200.md) values are `baseline`, `bottom`, `middle`, and `top`. Note that this attribute overrides the specified [`valign`](Web-HTML-Reference-Elements-colgroup--62fb7ad25b.md) of its [colgroup](Web-HTML-Reference-Elements-colgroup--62fb7ad25b.md) parent element. Use the [vertical-align](../web-css/Web-CSS-Reference-Properties-vertical-align--9e126d3125.md) CSS property on the [td](Web-HTML-Reference-Elements-td--c2b3782eca.md) and [th](Web-HTML-Reference-Elements-th--70adc90eee.md) elements instead, as this attribute is deprecated.

    > [!NOTE]
    > Setting `vertical-align` on the `<col>` element has no effect as `<col>` has no descendants, and therefore no elements inherit from it.
    >
    > If the table does not use a [`colspan`](Web-HTML-Reference-Elements-td--c2b3782eca.md) attribute, use the `td:nth-of-type(an+b)` CSS selector. Set `a` to zero and `b` to the position of the column in the table, e.g., `td:nth-of-type(2) { vertical-align: middle; }` to center the second column cells vertically.
    >
    > If the table does use a [`colspan`](Web-HTML-Reference-Elements-td--c2b3782eca.md) attribute, the effect can be achieved by combining adequate CSS attribute selectors like `[colspan=n]`, though this is not trivial.

- `width` *[deprecated]*
  - : Specifies a default width for each column. In addition to the standard pixel and percentage values, this attribute can take the special form `0*`, which means that the width of each column spanned should be the minimum width necessary to hold the column's contents. Relative widths such as `5*` can also be used. Note that this attribute overrides the specified [`width`](Web-HTML-Reference-Elements-colgroup--62fb7ad25b.md) of its [colgroup](Web-HTML-Reference-Elements-colgroup--62fb7ad25b.md) parent element. Use the [width](../web-css/Web-CSS-Reference-Properties-width--b5ceaed3be.md) CSS property instead, as this attribute is deprecated.

## Usage notes

- The `<col>` element is used within a [colgroup](Web-HTML-Reference-Elements-colgroup--62fb7ad25b.md) element that doesn't have a `span` attribute.
- The `<col>` elements do not structurally group columns together. This is the role of the [colgroup](Web-HTML-Reference-Elements-colgroup--62fb7ad25b.md) element.
- Only a limited number of CSS properties affect `<col>`:
  - [background](../web-css/Web-CSS-Reference-Properties-background--4ffa7cb394.md) : The various `background` properties will set the background for cells within the column. As the column background color is painted on top of the table and column groups ([colgroup](Web-HTML-Reference-Elements-colgroup--62fb7ad25b.md)), but behind background colors applied to the row groups ([thead](Web-HTML-Reference-Elements-thead--39c072ad44.md), [tbody](Web-HTML-Reference-Elements-tbody--2055da80f5.md), and [tfoot](Web-HTML-Reference-Elements-tfoot--8a0d8d2da3.md)), the rows ([tr](Web-HTML-Reference-Elements-tr--dc4f21adb3.md)), and the individual cells ([th](Web-HTML-Reference-Elements-th--70adc90eee.md) and [td](Web-HTML-Reference-Elements-td--c2b3782eca.md)), backgrounds applied to table columns are only visible if every layer painted on top of them has a transparent background.
  - [border](../web-css/Web-CSS-Reference-Properties-border--0cf5caaf6b.md): The various `border` properties apply, but only if the `<table>` has [border-collapse: collapse](https://developer.mozilla.org/en-US/docs/Web/CSS/border-collapse) set.
  - [visibility](../web-css/Web-CSS-Reference-Properties-visibility--1a31c14c53.md): The value `collapse` for a column results in all cells of that column not being rendered, and cells spanning into other columns being clipped. The space these columns would have occupied is removed. However, the size of other columns is still calculated as though the cells in the collapsed column(s) are present. Other values for `visibility` have no effect.
  - [width](../web-css/Web-CSS-Reference-Properties-width--b5ceaed3be.md): The `width` property defines a minimum width for the column, as if [min-width](../web-css/Web-CSS-Reference-Properties-min-width--d983542a20.md) were set.

## Example

See [table](Web-HTML-Reference-Elements-table--70dc05a810.md) for a complete table example introducing common standards and best practices.

This example demonstrates an eight-column table divided into three `<col>` elements.

### HTML

A [colgroup](Web-HTML-Reference-Elements-colgroup--62fb7ad25b.md) element provides structures to a basic table, creating a single implicit column group. Three `<col>` elements are included within the `<colgroup>`, creating three stylable columns. The [`span`](#span) attribute specifies the number of table columns each `<col>` should span (defaulting to `1` when omitted), enabling attributes to be shared across the columns in each `<col>`.

```html
<table>
  <caption>
    Personal weekly activities
  </caption>
  <colgroup>
    <col />
    <col span="5" class="weekdays" />
    <col span="2" class="weekend" />
  </colgroup>
  <thead>
    <tr>
      <th>Period</th>
      <th>Mon</th>
      <th>Tue</th>
      <th>Wed</th>
      <th>Thu</th>
      <th>Fri</th>
      <th>Sat</th>
      <th>Sun</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <th>a.m.</th>
      <td>Clean room</td>
      <td>Football training</td>
      <td>Dance Course</td>
      <td>History Class</td>
      <td>Buy drinks</td>
      <td>Study hour</td>
      <td>Free time</td>
    </tr>
    <tr>
      <th>p.m.</th>
      <td>Yoga</td>
      <td>Chess Club</td>
      <td>Meet friends</td>
      <td>Gymnastics</td>
      <td>Birthday party</td>
      <td>Fishing trip</td>
      <td>Free time</td>
    </tr>
  </tbody>
</table>
```

### CSS

We use CSS, instead of deprecated HTML attributes, to provide a background color to the columns and align the cell content:

```css
table {
  border-collapse: collapse;
  border: 2px solid rgb(140 140 140);
}

caption {
  caption-side: bottom;
  padding: 10px;
}

th,
td {
  border: 1px solid rgb(160 160 160);
  padding: 8px 6px;
  text-align: center;
}

.weekdays {
  background-color: #d7d9f2;
}

.weekend {
  background-color: #ffe8d4;
}
```

```css hidden
table {
  font-family: sans-serif;
  font-size: 0.8rem;
  letter-spacing: 1px;
}
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/col)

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
      <td>None; it is a [void element](https://developer.mozilla.org/en-US/docs/Glossary/void%20element).</td>
    </tr>
    <tr>
      <th scope="row">Tag omission</th>
      <td>Must have a start tag and must not have an end tag.</td>
    </tr>
    <tr>
      <th scope="row">Permitted parents</th>
      <td>
        [colgroup](Web-HTML-Reference-Elements-colgroup--62fb7ad25b.md) only, though it can be implicitly
        defined as its start tag is not mandatory. The
        [colgroup](Web-HTML-Reference-Elements-colgroup--62fb7ad25b.md) must not have a
        <a href="Web-HTML-Reference-Elements-colgroup--62fb7ad25b.md"><code>span</code></a> attribute.
      </td>
    </tr>
    <tr>
      <th scope="row">Implicit ARIA role</th>
      <td>
        <a href="https://w3c.github.io/html-aria/#dfn-no-corresponding-role"
          >No corresponding role</a
        >
      </td>
    </tr>
    <tr>
      <th scope="row">Permitted ARIA roles</th>
      <td>No <code>role</code> permitted</td>
    </tr>
    <tr>
      <th scope="row">DOM interface</th>
      <td>[HTMLTableColElement](https://developer.mozilla.org/en-US/docs/Web/API/HTMLTableColElement)</td>
    </tr>
  </tbody>
</table>

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/col)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/col)

## See also

- [caption](Web-HTML-Reference-Elements-caption--c22ea24ba7.md), [colgroup](Web-HTML-Reference-Elements-colgroup--62fb7ad25b.md), [table](Web-HTML-Reference-Elements-table--70dc05a810.md), [tbody](Web-HTML-Reference-Elements-tbody--2055da80f5.md), [td](Web-HTML-Reference-Elements-td--c2b3782eca.md), [tfoot](Web-HTML-Reference-Elements-tfoot--8a0d8d2da3.md), [th](Web-HTML-Reference-Elements-th--70adc90eee.md), [thead](Web-HTML-Reference-Elements-thead--39c072ad44.md), [tr](Web-HTML-Reference-Elements-tr--dc4f21adb3.md): Other table-related elements
- [background-color](../web-css/Web-CSS-Reference-Properties-background-color--6a508a7d92.md): CSS property to set the background color of each column cell
- [border](../web-css/Web-CSS-Reference-Properties-border--0cf5caaf6b.md): CSS property to control borders of column cells
- [text-align](../web-css/Web-CSS-Reference-Properties-text-align--b67fb403b7.md): CSS property to horizontally align each column cell content
- [vertical-align](../web-css/Web-CSS-Reference-Properties-vertical-align--9e126d3125.md): CSS property to vertically align each column cell content
- [visibility](../web-css/Web-CSS-Reference-Properties-visibility--1a31c14c53.md): CSS property to hide cells of a column
- [width](../web-css/Web-CSS-Reference-Properties-width--b5ceaed3be.md): CSS property to control the default width for each column
- [:nth-of-type](../web-css/Web-CSS-Reference-Selectors--nth-of-type--d14fb903ca.md), [:first-of-type](https://developer.mozilla.org/en-US/docs/Web/CSS/:first-of-type), [:last-of-type](https://developer.mozilla.org/en-US/docs/Web/CSS/:last-of-type): CSS pseudo-classes to select the desired column cells
