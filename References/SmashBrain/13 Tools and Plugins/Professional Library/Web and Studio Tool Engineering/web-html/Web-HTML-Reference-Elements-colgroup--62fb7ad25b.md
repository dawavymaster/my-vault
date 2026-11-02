---
title: MDN — `<colgroup>` HTML table column group element
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/colgroup
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: d3145c8e117a578acd2a1669ff1ad5e675564af12254eb0309199b95c5480bd5
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 1330
---

# MDN — `<colgroup>` HTML table column group element

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Enumerated](../glossary/Glossary-Enumerated--ef6dcec200.md) · [HTML table basics](../learn_web_development/Learn_web_development-Core-Structuring_content-HTML_table_basics--3e6b0fe439.md) · [`background` CSS property](../web-css/Web-CSS-Reference-Properties-background--4ffa7cb394.md) · [`background-color` CSS property](../web-css/Web-CSS-Reference-Properties-background-color--6a508a7d92.md) · [`border` CSS property](../web-css/Web-CSS-Reference-Properties-border--0cf5caaf6b.md) · [`min-width` CSS property](../web-css/Web-CSS-Reference-Properties-min-width--d983542a20.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/colgroup) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/html/reference/elements/colgroup/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/html/reference/elements/colgroup/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `html-element`
- browser-compat: `html.elements.colgroup`

## Reference text

The **`<colgroup>`** [HTML](Web-HTML--861c0fcac6.md) element defines a group of columns within a table.

[MDN InteractiveExample — HTML Demo: &lt;colgroup&gt;](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/colgroup)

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
  - : Specifies the number of consecutive columns the `<colgroup>` element spans. The value must be a positive integer greater than zero. If not present, its default value is `1`.

    > [!NOTE]
    > The `span` attribute is not permitted if there are one or more [col](Web-HTML-Reference-Elements-col--19342324c8.md) elements within the `<colgroup>`.

### Deprecated attributes

The following attributes are deprecated and should not be used. They are documented below for reference when updating existing code and for historical interest only.

- `align` *[deprecated]*
  - : Specifies the horizontal alignment of each column group cell. The possible [enumerated](../glossary/Glossary-Enumerated--ef6dcec200.md) values are `left`, `center`, `right`, `justify`, and `char`. When supported, the `char` value aligns the textual content on the character defined in the [`char`](#char) attribute and the offset defined by the [`charoff`](#charoff) attribute. Note that the descendant [col](Web-HTML-Reference-Elements-col--19342324c8.md) elements may override this value using their own [`align`](Web-HTML-Reference-Elements-col--19342324c8.md) attribute. Use the [text-align](../web-css/Web-CSS-Reference-Properties-text-align--b67fb403b7.md) CSS property on the [td](Web-HTML-Reference-Elements-td--c2b3782eca.md) and [th](Web-HTML-Reference-Elements-th--70adc90eee.md) elements instead, as this attribute is deprecated.

    > [!NOTE]
    > Setting `text-align` on the `<colgroup>` element has no effect as [td](Web-HTML-Reference-Elements-td--c2b3782eca.md) and [th](Web-HTML-Reference-Elements-th--70adc90eee.md) elements are not descendants of the `<colgroup>` element, and therefore they do not inherit from it.
    >
    > If the table does not use a [`colspan`](Web-HTML-Reference-Elements-td--c2b3782eca.md) attribute, use the `td:nth-of-type(an+b)` CSS selector per column, where `a` is the total number of the columns in the table and `b` is the ordinal position of the column in the table, e.g., `td:nth-of-type(7n+2) { text-align: right; }` to right-align the second column cells.
    >
    > If the table does use a [`colspan`](Web-HTML-Reference-Elements-td--c2b3782eca.md) attribute, the effect can be achieved by combining adequate CSS attribute selectors like `[colspan=n]`, though this is not trivial.

- `bgcolor` *[deprecated]*
  - : Defines the background color of each column group cell. The value is an HTML color; either a [6-digit hexadecimal RGB code](../web-css/Web-CSS-Reference-Values-hex-color--920ca3fa55.md), prefixed by a `#`, or a [color keyword](../web-css/Web-CSS-Reference-Values-named-color--b3c5a26326.md). Other CSS [&lt;color&gt;](https://developer.mozilla.org/en-US/docs/Web/CSS/color) values are not supported. Use the [background-color](../web-css/Web-CSS-Reference-Properties-background-color--6a508a7d92.md) CSS property instead, as this attribute is deprecated.

- `char` *[deprecated]*
  - : Does nothing. It was originally intended to specify the alignment of the content to a character of each column group cell. Typical values for this include a period (`.`) when attempting to align numbers or monetary values. If [`align`](#align) is not set to `char`, this attribute is ignored, though it will still be used as the default value for the [`align`](Web-HTML-Reference-Elements-col--19342324c8.md) of the [col](Web-HTML-Reference-Elements-col--19342324c8.md) elements which are members of this column group.

- `charoff` *[deprecated]*
  - : Does nothing. It was originally intended to specify the number of characters to offset the column group cell content from the alignment character specified by the [`char`](#char) attribute.

- `valign` *[deprecated]*
  - : Specifies the vertical alignment of each column group cell. The possible [enumerated](../glossary/Glossary-Enumerated--ef6dcec200.md) values are `baseline`, `bottom`, `middle`, and `top`. Note that the descendant [col](Web-HTML-Reference-Elements-col--19342324c8.md) elements may override this value using their own [`valign`](Web-HTML-Reference-Elements-col--19342324c8.md) attribute. Use the [vertical-align](../web-css/Web-CSS-Reference-Properties-vertical-align--9e126d3125.md) CSS property on the [td](Web-HTML-Reference-Elements-td--c2b3782eca.md) and [th](Web-HTML-Reference-Elements-th--70adc90eee.md) elements instead, as this attribute is deprecated.

    > [!NOTE]
    > Setting `vertical-align` on the `<colgroup>` element has no effect as [td](Web-HTML-Reference-Elements-td--c2b3782eca.md) and [th](Web-HTML-Reference-Elements-th--70adc90eee.md) elements are not descendants of the `<colgroup>` element, and therefore they do not inherit from it.
    >
    > If the table does not use a [`colspan`](Web-HTML-Reference-Elements-td--c2b3782eca.md) attribute, use the [`td:nth-of-type()`](../web-css/Web-CSS-Reference-Selectors--nth-of-type--d14fb903ca.md) CSS selector per column, e.g., `td:nth-of-type(2) { vertical-align: middle; }` to center the second column cells vertically.
    >
    > If the table does use a [`colspan`](Web-HTML-Reference-Elements-td--c2b3782eca.md) attribute, the effect can be achieved by combining adequate CSS attribute selectors like `[colspan=n]`, though this is not trivial.

- `width` *[deprecated]*
  - : Specifies a default width for each column in the current column group. In addition to the standard pixel and percentage values, this attribute can take the special form `0*`, which means that the width of each column spanned should be the minimum width necessary to hold the column's contents. Relative widths such as `5*` can also be used. Note that the descendant [col](Web-HTML-Reference-Elements-col--19342324c8.md) elements may override this value using their own [`width`](Web-HTML-Reference-Elements-col--19342324c8.md) attribute. Use the [width](../web-css/Web-CSS-Reference-Properties-width--b5ceaed3be.md) CSS property instead, as this attribute is deprecated.

## Usage notes

- The `<colgroup>` should appear within a [table](Web-HTML-Reference-Elements-table--70dc05a810.md), after any [caption](Web-HTML-Reference-Elements-caption--c22ea24ba7.md) element (if used), but before any [thead](Web-HTML-Reference-Elements-thead--39c072ad44.md), [tbody](Web-HTML-Reference-Elements-tbody--2055da80f5.md), [tfoot](Web-HTML-Reference-Elements-tfoot--8a0d8d2da3.md), and [tr](Web-HTML-Reference-Elements-tr--dc4f21adb3.md) elements.
- Only a limited number of CSS properties affect `<colgroup>`:
  - [background](../web-css/Web-CSS-Reference-Properties-background--4ffa7cb394.md) : The various `background` properties will set the background for cells within the column group. As the column group background color is painted on top of the table, but behind background colors applied to the columns ([col](Web-HTML-Reference-Elements-col--19342324c8.md)), the row groups ([thead](Web-HTML-Reference-Elements-thead--39c072ad44.md), [tbody](Web-HTML-Reference-Elements-tbody--2055da80f5.md), and [tfoot](Web-HTML-Reference-Elements-tfoot--8a0d8d2da3.md)), the rows ([tr](Web-HTML-Reference-Elements-tr--dc4f21adb3.md)), and the individual cells ([th](Web-HTML-Reference-Elements-th--70adc90eee.md) and [td](Web-HTML-Reference-Elements-td--c2b3782eca.md)), backgrounds applied to table column groups are only visible if every layer painted on top of them has a transparent background.
  - [border](../web-css/Web-CSS-Reference-Properties-border--0cf5caaf6b.md): The various `border` properties apply, but only if the `<table>` has [border-collapse: collapse](https://developer.mozilla.org/en-US/docs/Web/CSS/border-collapse) set.
  - [visibility](../web-css/Web-CSS-Reference-Properties-visibility--1a31c14c53.md): The value `collapse` for a column group results in all cells of the columns in that column group not being rendered, and cells spanning into other columns being clipped. The space these columns in the column group would have occupied is removed. However, the size of other columns is still calculated as though the cells in the collapsed column(s) in the column group are present. Other values for `visibility` have no effect.
  - [width](../web-css/Web-CSS-Reference-Properties-width--b5ceaed3be.md): The `width` property defines a minimum width for the columns within the column group, as if [min-width](../web-css/Web-CSS-Reference-Properties-min-width--d983542a20.md) were set.

## Example

See [table](Web-HTML-Reference-Elements-table--70dc05a810.md) for a complete table example introducing common standards and best practices.

This example demonstrates a seven-column table divided into two `<colgroup>` elements that span multiple columns.

### HTML

Two `<colgroup>` elements are used to structure a basic table by creating column groups. The number of columns in each column group is specified by the [`span`](#span) attribute.

```html
<table>
  <caption>
    Personal weekly activities
  </caption>
  <colgroup span="5" class="weekdays"></colgroup>
  <colgroup span="2" class="weekend"></colgroup>
  <thead>
    <tr>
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
      <td>Clean room</td>
      <td>Football training</td>
      <td>Dance Course</td>
      <td>History Class</td>
      <td>Buy drinks</td>
      <td>Study hour</td>
      <td>Free time</td>
    </tr>
    <tr>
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

Grouped columns can be used to visually highlight the structure using CSS:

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

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/colgroup)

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
        If the <a href="#span"><code>span</code></a> attribute is
        present: none.<br />If
        the attribute is not present: zero or more [col](Web-HTML-Reference-Elements-col--19342324c8.md)
        element
      </td>
    </tr>
    <tr>
      <th scope="row">Tag omission</th>
      <td>
        The start tag may be omitted, if it has a [col](Web-HTML-Reference-Elements-col--19342324c8.md)
        element as its first child and if it is not preceded by a
        <code>&lt;colgroup&gt;</code> whose end tag has been omitted.<br />The
        end tag may be omitted, if it is not followed by a space or a comment.
      </td>
    </tr>
    <tr>
      <th scope="row">Permitted parents</th>
      <td>
        A [table](Web-HTML-Reference-Elements-table--70dc05a810.md) element. The
        <code>&lt;colgroup&gt;</code> must appear after any
        [caption](Web-HTML-Reference-Elements-caption--c22ea24ba7.md) element, but before any
        [thead](Web-HTML-Reference-Elements-thead--39c072ad44.md), [tbody](Web-HTML-Reference-Elements-tbody--2055da80f5.md),
        [tfoot](Web-HTML-Reference-Elements-tfoot--8a0d8d2da3.md), and
        [tr](Web-HTML-Reference-Elements-tr--dc4f21adb3.md) elements.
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

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/colgroup)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/colgroup)

## See also

- [Learn: HTML table basics](../learn_web_development/Learn_web_development-Core-Structuring_content-HTML_table_basics--3e6b0fe439.md)
- [caption](Web-HTML-Reference-Elements-caption--c22ea24ba7.md), [col](Web-HTML-Reference-Elements-col--19342324c8.md), [table](Web-HTML-Reference-Elements-table--70dc05a810.md), [tbody](Web-HTML-Reference-Elements-tbody--2055da80f5.md), [td](Web-HTML-Reference-Elements-td--c2b3782eca.md), [tfoot](Web-HTML-Reference-Elements-tfoot--8a0d8d2da3.md), [th](Web-HTML-Reference-Elements-th--70adc90eee.md), [thead](Web-HTML-Reference-Elements-thead--39c072ad44.md), [tr](Web-HTML-Reference-Elements-tr--dc4f21adb3.md): Other table-related elements
- [background-color](../web-css/Web-CSS-Reference-Properties-background-color--6a508a7d92.md): CSS property to set the background color of each column group cell
- [border](../web-css/Web-CSS-Reference-Properties-border--0cf5caaf6b.md): CSS property to control borders of column group cells
- [text-align](../web-css/Web-CSS-Reference-Properties-text-align--b67fb403b7.md): CSS property to horizontally align each column group cell content
- [vertical-align](../web-css/Web-CSS-Reference-Properties-vertical-align--9e126d3125.md): CSS property to vertically align each column group cell content
- [visibility](../web-css/Web-CSS-Reference-Properties-visibility--1a31c14c53.md): CSS property to hide (or show) cells of a column group
- [width](../web-css/Web-CSS-Reference-Properties-width--b5ceaed3be.md): CSS property to control the default width for each column in a column group
- [:nth-of-type](../web-css/Web-CSS-Reference-Selectors--nth-of-type--d14fb903ca.md), [:first-of-type](https://developer.mozilla.org/en-US/docs/Web/CSS/:first-of-type), [:last-of-type](https://developer.mozilla.org/en-US/docs/Web/CSS/:last-of-type): CSS pseudo-classes to select the desired column cells
