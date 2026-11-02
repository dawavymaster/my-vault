---
title: MDN — <mtd>
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/MathML/Reference/Element/mtd
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 448d3681bdd7b93a21e59cb03e16b314704acbd9294b16d5a71b0d62a7a665e2
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 188
---

# MDN — <mtd>

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [WAI-ARIA Roles](../web-accessibility/Web-Accessibility-ARIA-Reference-Roles--500ba5fb99.md) · [HTML: HyperText Markup Language](../web-html/Web-HTML--861c0fcac6.md) · [`<td>` HTML table data cell element](../web-html/Web-HTML-Reference-Elements-td--c2b3782eca.md) · [MathML](Web-MathML--414559e9bd.md) · [<mtable>](Web-MathML-Reference-Element-mtable--bbb4591683.md) · [<mtr>](Web-MathML-Reference-Element-mtr--d87ab55d93.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/MathML/Reference/Element/mtd) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/mathml/reference/element/mtd/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/mathml/reference/element/mtd/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `mathml-element`
- browser-compat: `mathml.elements.mtd`

## Reference text

The **`<mtd>`** [MathML](Web-MathML--414559e9bd.md) element represents a cell in a table or a matrix. It may only appear in a [mtr](Web-MathML-Reference-Element-mtr--d87ab55d93.md) element. This element is similar to the [td](../web-html/Web-HTML-Reference-Elements-td--c2b3782eca.md) element of [HTML](../web-html/Web-HTML--861c0fcac6.md).

## Attributes

This element's attributes include the [global MathML attributes](Web-MathML-Reference-Global_attributes--5dcc37c8c6.md) as well as the following attributes:

- `columnspan`
  - : A non-negative integer value that indicates on how many columns does the cell extend.
- `rowspan`
  - : A non-negative integer value that indicates on how many rows does the cell extend.

Some browsers may also support the following attributes:

- `columnalign` [Upstream template: Non-standard_Inline]
  - : Specifies the horizontal alignment of this cell and overrides values specified by [mtable](Web-MathML-Reference-Element-mtable--bbb4591683.md) or [mtr](Web-MathML-Reference-Element-mtr--d87ab55d93.md).
    Possible values are: `left`, `center` and `right`.
- `rowalign` [Upstream template: Non-standard_Inline]
  - : Specifies the vertical alignment of this cell and overrides values specified by [mtable](Web-MathML-Reference-Element-mtable--bbb4591683.md) or [mtr](Web-MathML-Reference-Element-mtr--d87ab55d93.md).
    Possible values are: `axis`, `baseline`, `bottom`, `center` and `top`.

## Examples

### Matrix using mtable, mrow, mtr and mtd

```html
<math display="block">
  <mfrac>
    <mi>A</mi>
    <mn>2</mn>
  </mfrac>
  <mo>=</mo>
  <mrow>
    <mo>(</mo>
    <mtable>
      <mtr>
        <mtd><mn>1</mn></mtd>
        <mtd><mn>2</mn></mtd>
        <mtd><mn>3</mn></mtd>
      </mtr>
      <mtr>
        <mtd><mn>4</mn></mtd>
        <mtd><mn>5</mn></mtd>
        <mtd><mn>6</mn></mtd>
      </mtr>
      <mtr>
        <mtd><mn>7</mn></mtd>
        <mtd><mn>8</mn></mtd>
        <mtd><mn>9</mn></mtd>
      </mtr>
    </mtable>
    <mo>)</mo>
  </mrow>
</math>
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/MathML/Reference/Element/mtd)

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

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/MathML/Reference/Element/mtd)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/MathML/Reference/Element/mtd)

## See also

- [mtable](Web-MathML-Reference-Element-mtable--bbb4591683.md)
- [mtr](Web-MathML-Reference-Element-mtr--d87ab55d93.md)
