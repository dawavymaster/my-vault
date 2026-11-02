---
title: MDN — <mtr>
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/MathML/Reference/Element/mtr
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: c442eb25e6278c4671c7be6d1b0c91e87df62e9046c84e2e2bbb08f0e262616d
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 164
---

# MDN — <mtr>

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [WAI-ARIA Roles](../web-accessibility/Web-Accessibility-ARIA-Reference-Roles--500ba5fb99.md) · [HTML: HyperText Markup Language](../web-html/Web-HTML--861c0fcac6.md) · [`<tr>` HTML table row element](../web-html/Web-HTML-Reference-Elements-tr--dc4f21adb3.md) · [MathML](Web-MathML--414559e9bd.md) · [<mtable>](Web-MathML-Reference-Element-mtable--bbb4591683.md) · [<mtd>](Web-MathML-Reference-Element-mtd--842a33b725.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/MathML/Reference/Element/mtr) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/mathml/reference/element/mtr/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/mathml/reference/element/mtr/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `mathml-element`
- browser-compat: `mathml.elements.mtr`

## Reference text

The **`<mtr>`** [MathML](Web-MathML--414559e9bd.md) element represents a row in a table or a matrix. It may only appear in a [mtable](Web-MathML-Reference-Element-mtable--bbb4591683.md) element and its children are [mtd](Web-MathML-Reference-Element-mtd--842a33b725.md) elements representing cells. This element is similar to the [tr](../web-html/Web-HTML-Reference-Elements-tr--dc4f21adb3.md) element of [HTML](../web-html/Web-HTML--861c0fcac6.md).

## Attributes

This element's attributes include the [global MathML attributes](Web-MathML-Reference-Global_attributes--5dcc37c8c6.md). Some browsers may also support the following attributes:

- `columnalign` [Upstream template: Non-standard_Inline]
  - : Overrides the horizontal alignment of cells specified by [mtable](Web-MathML-Reference-Element-mtable--bbb4591683.md) for this row. Multiple values separated by space are allowed and apply to the corresponding columns (e.g., `columnalign="left center right"`). Possible values are: `left`, `center` and `right`.
- `rowalign` [Upstream template: Non-standard_Inline]
  - : Overrides the vertical alignment of cells specified by [mtable](Web-MathML-Reference-Element-mtable--bbb4591683.md) for this row. Possible values are: `axis`, `baseline`, `bottom`, `center` and `top`.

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

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/MathML/Reference/Element/mtr)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/MathML/Reference/Element/mtr)

## See also

- [mtable](Web-MathML-Reference-Element-mtable--bbb4591683.md)
- [mtd](Web-MathML-Reference-Element-mtd--842a33b725.md)
