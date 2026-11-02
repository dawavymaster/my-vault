---
title: MDN — <math>
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/MathML/Reference/Element/math
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 44eb7278b479fbe0cc3ec08201884f276a4a8c754b332bc6ee294a96279c37f1
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 368
---

# MDN — <math>

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Enumerated](../glossary/Glossary-Enumerated--ef6dcec200.md) · [WAI-ARIA Roles](../web-accessibility/Web-Accessibility-ARIA-Reference-Roles--500ba5fb99.md) · [ARIA: math role](../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-math_role--df7a78150f.md) · [Content categories](../web-html/Web-HTML-Guides-Content_categories--d5aed06c6f.md) · [`<html>` HTML document root element](../web-html/Web-HTML-Reference-Elements-html--8e0215d858.md) · [MathML](Web-MathML--414559e9bd.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/MathML/Reference/Element/math) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/mathml/reference/element/math/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/mathml/reference/element/math/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `mathml-element`
- browser-compat: `mathml.elements.math`

## Reference text

The **`<math>`** [MathML](Web-MathML--414559e9bd.md) element is the top-level MathML element, used to write a single mathematical formula. It can be placed in HTML content where [flow content](../web-html/Web-HTML-Guides-Content_categories--d5aed06c6f.md) is permitted.

> [!NOTE]
> See the [Authoring MathML page](Web-MathML-Guides-Authoring--a67a5fbc94.md) for tips to properly integrate MathML formulas in your web pages and the [Guides](Web-MathML-Guides--548cafdfbd.md) page for more demos.

## Attributes

This element's attributes include the [global MathML attributes](Web-MathML-Reference-Global_attributes--5dcc37c8c6.md) as well as the following attribute:

- `display`
  - : This [enumerated](../glossary/Glossary-Enumerated--ef6dcec200.md) attribute specifies how the enclosed MathML markup should be rendered. It can have one of the following values:
    - `block`, which means that this element will be displayed in its own block outside the current span of text and with [math-style](https://developer.mozilla.org/en-US/docs/Web/CSS/math-style) set to `normal`.
    - `inline`, which means that this element will be displayed inside the current span of text and with [math-style](https://developer.mozilla.org/en-US/docs/Web/CSS/math-style) set to `compact`.

    If not present, its default value is `inline`.

## Accessibility

The `<math>` element has an implicit [`math` ARIA role](../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-math_role--df7a78150f.md). Assistive technologies can use this role to identify the content as a mathematical expression and convey it to users.

```css hidden
html,
body {
  height: 100%;
}

body {
  display: grid;
  place-items: center;
  font-size: 1.5rem;
}
```

For example, screen readers will represent the following quadratic formula similar to:

> x equals fraction start, negative b plus or minus square root of b squared minus 4 a c, end of root, over 2 a, end of fraction, math

<details>
<summary>Markup for the quadratic formula</summary>

```html
<math display="block">
  <mrow>
    <mi>x</mi>
    <mo>=</mo>
    <mfrac>
      <mrow>
        <mrow>
          <mo>−</mo>
          <mi>b</mi>
        </mrow>
        <mo>±</mo>
        <msqrt>
          <mrow>
            <msup>
              <mi>b</mi>
              <mn>2</mn>
            </msup>
            <mo>−</mo>
            <mrow>
              <mn>4</mn>
              <mo>⁢</mo>
              <mi>a</mi>
              <mo>⁢</mo>
              <mi>c</mi>
            </mrow>
          </mrow>
        </msqrt>
      </mrow>
      <mrow>
        <mn>2</mn>
        <mo>⁢</mo>
        <mi>a</mi>
      </mrow>
    </mfrac>
  </mrow>
</math>
```

</details>

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/MathML/Reference/Element/math)

## Examples

This example contains two MathML formula. The first one is rendered in its own centered block, taking as much space as needed. The second one is rendered inside the paragraph of text, with reduced size and spacing in order to minimize its height.

```html
<p>
  The infinite sum
  <math display="block">
    <mrow>
      <munderover>
        <mo>∑</mo>
        <mrow>
          <mi>n</mi>
          <mo>=</mo>
          <mn>1</mn>
        </mrow>
        <mrow>
          <mo>+</mo>
          <mn>∞</mn>
        </mrow>
      </munderover>
      <mfrac>
        <mn>1</mn>
        <msup>
          <mi>n</mi>
          <mn>2</mn>
        </msup>
      </mfrac>
    </mrow>
  </math>
  is equal to the real number
  <math display="inline">
    <mfrac>
      <msup>
        <mi>π</mi>
        <mn>2</mn>
      </msup>
      <mn>6</mn>
    </mfrac>
  </math>
  .
</p>
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/MathML/Reference/Element/math)

## Technical summary

<table class="properties">
  <tr>
    <th scope="row">
      <a href="../web-accessibility/Web-Accessibility-ARIA-Reference-Roles--500ba5fb99.md">Implicit ARIA role</a>
    </th>
    <td>
      <a href="../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-math_role--df7a78150f.md">
        <code>math</code>
      </a>
    </td>
  </tr>
</table>

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/MathML/Reference/Element/math)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/MathML/Reference/Element/math)

## See also

- HTML top-level element: [html](../web-html/Web-HTML-Reference-Elements-html--8e0215d858.md)
- SVG top-level element: [svg](../web-svg/Web-SVG-Reference-Element-svg--60b6fdde87.md)
