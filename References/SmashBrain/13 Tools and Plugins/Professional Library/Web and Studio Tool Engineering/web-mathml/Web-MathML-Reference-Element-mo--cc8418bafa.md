---
title: MDN — <mo>
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/MathML/Reference/Element/mo
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 7b5d080b11b3b450edd3aa17f9abf98ebd61eef98642c19f3fc8a384be68f407
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 494
---

# MDN — <mo>

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Enumerated](../glossary/Glossary-Enumerated--ef6dcec200.md) · [WAI-ARIA Roles](../web-accessibility/Web-Accessibility-ARIA-Reference-Roles--500ba5fb99.md) · [MathML](Web-MathML--414559e9bd.md) · [MathML global attributes](Web-MathML-Reference-Global_attributes--5dcc37c8c6.md) · [MathML attribute values](Web-MathML-Reference-Values--a85f3c707a.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/MathML/Reference/Element/mo) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/mathml/reference/element/mo/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/mathml/reference/element/mo/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `mathml-element`
- browser-compat: `mathml.elements.mo`

## Reference text

The **`<mo>`** [MathML](Web-MathML--414559e9bd.md) element represents an **operator** in a broad sense. Besides operators in strict mathematical meaning, this element also includes "operators" like parentheses, separators like comma and semicolon, or "absolute value" bars.

## Attributes

In addition to the [global MathML attributes](Web-MathML-Reference-Global_attributes--5dcc37c8c6.md), this element accepts the following attributes [whose default values depend on the operator's form and content](https://w3c.github.io/mathml-core/#algorithm-for-determining-the-properties-of-an-embellished-operator):

- `accent` [Upstream template: Non-standard_Inline]
  - : A [`<boolean>`](Web-MathML-Reference-Values--a85f3c707a.md) indicating whether the operator should be treated as an accent when used as an [under](https://developer.mozilla.org/en-US/docs/Web/MathML/Reference/Element/munder)- or [overscript](https://developer.mozilla.org/en-US/docs/Web/MathML/Reference/Element/mover) (i.e., drawn bigger and closer to the base expression).
- `fence`
  - : A [`<boolean>`](Web-MathML-Reference-Values--a85f3c707a.md) indicating whether the operator is a fence (such as parentheses). There is no visual effect for this attribute.
- `form`
  - : An [enumerated](../glossary/Glossary-Enumerated--ef6dcec200.md) attribute specifying how the operator is to be presented. For example, depending on the value, a different amount of space might be rendered on either side of the operator. It can have one of the following values:
    - `prefix`: The operator appears before its operands. For example, in the expression `+ a`, the `+` is a prefix operator.
    - `infix`: The operator appears between its operands. In the expression `a + b`, the `+` is an infix operator.
    - `postfix`: The operator appears after its operands. For example, in the expression `a +`, the `+` is a postfix operator.
- `largeop`
  - : A [`<boolean>`](Web-MathML-Reference-Values--a85f3c707a.md) indicating whether the operator should be drawn bigger when [math-style](https://developer.mozilla.org/en-US/docs/Web/CSS/math-style) is set to `normal`.
- `lspace`
  - : A [length-percentage](https://developer.mozilla.org/en-US/docs/Web/CSS/length-percentage) indicating the amount of space before the operator.
- `maxsize`
  - : A [length-percentage](https://developer.mozilla.org/en-US/docs/Web/CSS/length-percentage) indicating the maximum size of the operator when it is stretchy.
- `minsize`
  - : A [length-percentage](https://developer.mozilla.org/en-US/docs/Web/CSS/length-percentage) indicating the minimum size of the operator when it is stretchy.
- `movablelimits`
  - : A [`<boolean>`](Web-MathML-Reference-Values--a85f3c707a.md) indicating whether attached under- and overscripts move to sub- and superscript positions when [math-style](https://developer.mozilla.org/en-US/docs/Web/CSS/math-style) is set to `compact`.
- `rspace`
  - : A [length-percentage](https://developer.mozilla.org/en-US/docs/Web/CSS/length-percentage) indicating the amount of space after the operator.
- `separator`
  - : A [`<boolean>`](Web-MathML-Reference-Values--a85f3c707a.md) indicating whether the operator is a separator (such as commas). There is no visual effect for this attribute.
- `stretchy`
  - : A [`<boolean>`](Web-MathML-Reference-Values--a85f3c707a.md) indicating whether the operator stretches to the size of the adjacent element.
- `symmetric`
  - : A [`<boolean>`](Web-MathML-Reference-Values--a85f3c707a.md) indicating whether a stretchy operator should be vertically symmetric around the imaginary math axis (centered fraction line).

> [!NOTE]
> For the `lspace`, `maxsize`, `minsize` and `rspace` attributes, some browsers may also accept [legacy MathML lengths](Web-MathML-Reference-Values--a85f3c707a.md).

## Examples

```html-nolint
<math display="block">
  <mrow>
    <mn>5</mn>
    <mo>+</mo>
    <mn>5</mn>
  </mrow>
</math>

<math display="block">
  <mrow>
    <mo>[</mo> <!-- default form value: prefix -->
    <mrow>
      <mn>0</mn>
      <mo>;</mo> <!-- default form value: infix -->
      <mn>1</mn>
    </mrow>
    <mo>)</mo> <!-- default form value: postfix -->
  </mrow>
</math>
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/MathML/Reference/Element/mo)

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

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/MathML/Reference/Element/mo)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/MathML/Reference/Element/mo)
