---
title: MDN — <mfrac>
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/MathML/Reference/Element/mfrac
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 3331a2b19bfdefd85e1d93fc9e6324a1241e64069813cc94deb212b595d35960
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 201
---

# MDN — <mfrac>

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [WAI-ARIA Roles](../web-accessibility/Web-Accessibility-ARIA-Reference-Roles--500ba5fb99.md) · [MathML](Web-MathML--414559e9bd.md) · [MathML global attributes](Web-MathML-Reference-Global_attributes--5dcc37c8c6.md) · [MathML attribute values](Web-MathML-Reference-Values--a85f3c707a.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/MathML/Reference/Element/mfrac) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/mathml/reference/element/mfrac/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/mathml/reference/element/mfrac/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `mathml-element`
- browser-compat: `mathml.elements.mfrac`

## Reference text

The **`<mfrac>`** [MathML](Web-MathML--414559e9bd.md) element is used to display fractions. It can also be used
to mark up fraction-like objects such as
[binomial coefficients](https://en.wikipedia.org/wiki/Binomial_coefficient)
and [Legendre symbols](https://en.wikipedia.org/wiki/Legendre_symbol).

## Syntax

```html
<mfrac>numerator denominator</mfrac>
```

## Attributes

This element's attributes include the [global MathML attributes](Web-MathML-Reference-Global_attributes--5dcc37c8c6.md) as well as the following attributes:

- `denomalign` *[deprecated]* [Upstream template: Non-standard_Inline]
  - : The alignment of the denominator under the fraction. Possible values are: `left`, `center` (default), and `right`.
- `linethickness`
  - : A [length-percentage](https://developer.mozilla.org/en-US/docs/Web/CSS/length-percentage) indicating the thickness of the horizontal fraction line.
- `numalign` *[deprecated]* [Upstream template: Non-standard_Inline]
  - : The alignment of the numerator over the fraction. Possible values are: `left`, `center` (default), and `right`.

> [!NOTE]
> For the `linethickness` attribute, some browsers may also accept the deprecated values `medium`, `thin` and `thick` (whose exact interpretation is left to implementers) or [legacy MathML lengths](Web-MathML-Reference-Values--a85f3c707a.md).

## Examples

### Simple fraction

The following MathML code should render as a fraction with numerator "a + 2" and
denominator "3 − b":

```html
<math display="block">
  <mfrac>
    <mrow>
      <mi>a</mi>
      <mo>+</mo>
      <mn>2</mn>
    </mrow>
    <mrow>
      <mn>3</mn>
      <mo>−</mo>
      <mi>b</mi>
    </mrow>
  </mfrac>
</math>
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/MathML/Reference/Element/mfrac)

### Fraction without bar

The following MathML code should render as a [binomial coefficient](https://en.wikipedia.org/wiki/Binomial_coefficient):

```html
<math display="block">
  <mrow>
    <mo>(</mo>
    <mfrac linethickness="0">
      <mi>n</mi>
      <mi>k</mi>
    </mfrac>
    <mo>)</mo>
  </mrow>
</math>
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/MathML/Reference/Element/mfrac)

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

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/MathML/Reference/Element/mfrac)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/MathML/Reference/Element/mfrac)
