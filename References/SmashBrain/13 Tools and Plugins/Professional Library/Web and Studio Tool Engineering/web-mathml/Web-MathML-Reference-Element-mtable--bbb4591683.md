---
title: MDN — <mtable>
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/MathML/Reference/Element/mtable
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: f6e5da117cc4aea9c3ec5f691dbe4f1027159ff1a982b4e0affe34f778bd2cfe
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 500
---

# MDN — <mtable>

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [WAI-ARIA Roles](../web-accessibility/Web-Accessibility-ARIA-Reference-Roles--500ba5fb99.md) · [HTML: HyperText Markup Language](../web-html/Web-HTML--861c0fcac6.md) · [`<table>` HTML table element](../web-html/Web-HTML-Reference-Elements-table--70dc05a810.md) · [`<td>` HTML table data cell element](../web-html/Web-HTML-Reference-Elements-td--c2b3782eca.md) · [`<tr>` HTML table row element](../web-html/Web-HTML-Reference-Elements-tr--dc4f21adb3.md) · [MathML](Web-MathML--414559e9bd.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/MathML/Reference/Element/mtable) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/mathml/reference/element/mtable/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/mathml/reference/element/mtable/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `mathml-element`
- browser-compat: `mathml.elements.mtable`

## Reference text

The **`<mtable>`** [MathML](Web-MathML--414559e9bd.md) element allows you to create tables or matrices. Its children are [mtr](Web-MathML-Reference-Element-mtr--d87ab55d93.md) elements (representing rows), each of them having [mtd](Web-MathML-Reference-Element-mtd--842a33b725.md) elements as its children (representing cells). These elements are similar to [table](../web-html/Web-HTML-Reference-Elements-table--70dc05a810.md), [tr](../web-html/Web-HTML-Reference-Elements-tr--dc4f21adb3.md) and [td](../web-html/Web-HTML-Reference-Elements-td--c2b3782eca.md) elements of [HTML](../web-html/Web-HTML--861c0fcac6.md).

## Attributes

This element's attributes include the [global MathML attributes](Web-MathML-Reference-Global_attributes--5dcc37c8c6.md). Some browsers may also support the following attributes:

- `align` [Upstream template: Non-standard_Inline]
  - : Specifies the **vertical** alignment of the table with respect to its environment.
    Possible values are:
    - `axis` (default): The vertical center of the table aligns on the environment's axis (typically the minus sign).
    - `baseline`: The vertical center of the table aligns on the environment's baseline.
    - `bottom`: The bottom of the table aligns on the environments baseline.
    - `center`: See baseline.
    - `top`: The top of the table aligns on the environments baseline.

    In addition, values of the `align` attribute can end with a _row number_ (e.g., `align="center 3"`). This allows you to align the specified row of the table rather than the whole table. A negative Integer value counts rows from the bottom of the table.

- `columnalign` [Upstream template: Non-standard_Inline]
  - : Specifies the horizontal alignment of the cells. Multiple values separated by space are allowed and apply to the corresponding columns (e.g., `columnalign="left right center"`). Possible values are: `left`, `center` (default) and `right`.
- `columnlines` [Upstream template: Non-standard_Inline]
  - : Specifies column borders. Multiple values separated by space are allowed and apply to the corresponding columns (e.g., `columnlines="none none solid"`). Possible values are: `none` (default), `solid` and `dashed`.
- `columnspacing` [Upstream template: Non-standard_Inline]
  - : Specifies the space between table columns. Multiple values separated by space are allowed and apply to the corresponding columns (e.g., `columnspacing="1em 2em"`). Possible values are [length-percentage](https://developer.mozilla.org/en-US/docs/Web/CSS/length-percentage).
- `frame` [Upstream template: Non-standard_Inline]
  - : Specifies borders of the entire table. Possible values are: `none` (default), `solid` and `dashed`.
- `framespacing` [Upstream template: Non-standard_Inline]
  - : Specifies additional space added between the table and frame. The first value specifies the spacing on the right and left; the second value specifies the spacing above and below. Possible values are [length-percentage](https://developer.mozilla.org/en-US/docs/Web/CSS/length-percentage).
- `rowalign` [Upstream template: Non-standard_Inline]
  - : Specifies the vertical alignment of the cells. Multiple values separated by space are allowed and apply to the corresponding rows (e.g., `rowalign="top bottom axis"`). Possible values are: `axis`, `baseline` (default), `bottom`, `center` and `top`.
- `rowlines` [Upstream template: Non-standard_Inline]
  - : Specifies row borders. Multiple values separated by space are allowed and apply to the corresponding rows (e.g., `rowlines="none none solid"`). Possible values are: `none` (default), `solid` and `dashed`.
- `rowspacing` [Upstream template: Non-standard_Inline]
  - : Specifies the space between table rows. Multiple values separated by space are allowed and apply to the corresponding rows (e.g., `rowspacing="1em 2em"`). Possible values are [length-percentage](https://developer.mozilla.org/en-US/docs/Web/CSS/length-percentage).
- `width` [Upstream template: Non-standard_Inline]
  - : A [length-percentage](https://developer.mozilla.org/en-US/docs/Web/CSS/length-percentage) indicating the width of the entire table.

> [!NOTE]
> For the `width` attribute, some browsers may also accept [legacy MathML lengths](Web-MathML-Reference-Values--a85f3c707a.md).

## Examples

### Alignment with row number

```html
<math display="block">
  <mi>X</mi>
  <mo>=</mo>
  <mtable frame="solid" rowlines="solid" align="axis 3">
    <mtr>
      <mtd><mi>A</mi></mtd>
      <mtd><mi>B</mi></mtd>
    </mtr>
    <mtr>
      <mtd><mi>C</mi></mtd>
      <mtd><mi>D</mi></mtd>
    </mtr>
    <mtr>
      <mtd><mi>E</mi></mtd>
      <mtd><mi>F</mi></mtd>
    </mtr>
  </mtable>
</math>
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/MathML/Reference/Element/mtable)

## Technical summary

<table class="properties">
  <tr>
    <th scope="row">
      <a href="../web-accessibility/Web-Accessibility-ARIA-Reference-Roles--500ba5fb99.md">Implicit ARIA role</a>
    </th>
    <td>
      None
    </td>
  </tr>
</table>

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/MathML/Reference/Element/mtable)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/MathML/Reference/Element/mtable)

## See also

- [mtd](Web-MathML-Reference-Element-mtd--842a33b725.md) (Table cell)
- [mtr](Web-MathML-Reference-Element-mtr--d87ab55d93.md) (Table row)
