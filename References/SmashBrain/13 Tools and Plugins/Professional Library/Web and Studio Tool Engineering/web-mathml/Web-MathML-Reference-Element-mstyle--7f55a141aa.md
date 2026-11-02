---
title: MDN — <mstyle>
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/MathML/Reference/Element/mstyle
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: d11b295bbff47fcd17d1fbfc4c68f4543115d1fa229907e5a5ba747068528f11
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 278
---

# MDN — <mstyle>

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [WAI-ARIA Roles](../web-accessibility/Web-Accessibility-ARIA-Reference-Roles--500ba5fb99.md) · [`background-color` CSS property](../web-css/Web-CSS-Reference-Properties-background-color--6a508a7d92.md) · [`font-size` CSS property](../web-css/Web-CSS-Reference-Properties-font-size--0d1f2d3f6c.md) · [MathML](Web-MathML--414559e9bd.md) · [<mrow>](Web-MathML-Reference-Element-mrow--4190c8b6e9.md) · [MathML global attributes](Web-MathML-Reference-Global_attributes--5dcc37c8c6.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/MathML/Reference/Element/mstyle) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/mathml/reference/element/mstyle/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/mathml/reference/element/mstyle/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `mathml-element`
- browser-compat: `mathml.elements.mstyle`

## Reference text

The **`<mstyle>`** [MathML](Web-MathML--414559e9bd.md) element is used to change the style of its children.

> [!NOTE]
> Historically, this element accepted almost all the MathML attributes and it was used to override the default attribute values of its descendants. It was later restricted to only a few relevant styling attributes that were used in existing web pages. Nowadays, these styling attributes are [common to all MathML elements](Web-MathML-Reference-Global_attributes--5dcc37c8c6.md) and so `<mstyle>` is really just equivalent to an [`<mrow>`](Web-MathML-Reference-Element-mrow--4190c8b6e9.md) element. However, `<mstyle>` may still be relevant for compatibility with MathML implementations outside browsers.

## Attributes

This element's attributes include the [global MathML attributes](Web-MathML-Reference-Global_attributes--5dcc37c8c6.md) as well as the following deprecated attributes:

- `background` *[deprecated]* [Upstream template: Non-standard_Inline]
  - : Use CSS property [background-color](../web-css/Web-CSS-Reference-Properties-background-color--6a508a7d92.md) instead.
- `color` *[deprecated]* [Upstream template: Non-standard_Inline]
  - : Use CSS property [color](https://developer.mozilla.org/en-US/docs/Web/CSS/color) instead.
- `fontsize` *[deprecated]* [Upstream template: Non-standard_Inline]
  - : Use CSS property [font-size](../web-css/Web-CSS-Reference-Properties-font-size--0d1f2d3f6c.md) instead.
- `fontstyle` *[deprecated]* [Upstream template: Non-standard_Inline]
  - : Use CSS property [font-style](https://developer.mozilla.org/en-US/docs/Web/CSS/font-style) instead.
- `fontweight` *[deprecated]* [Upstream template: Non-standard_Inline]
  - : Use CSS property [font-weight](https://developer.mozilla.org/en-US/docs/Web/CSS/font-weight) instead.

## Examples

### Attributes mapped to CSS

The following example uses [global attributes](Web-MathML-Reference-Global_attributes--5dcc37c8c6.md) `displaystyle` and `mathcolor` to respectively override the [math-style](https://developer.mozilla.org/en-US/docs/Web/CSS/math-style) and [color](https://developer.mozilla.org/en-US/docs/Web/CSS/color) of the `<munder>` and `<munderover>` children:

```html
<math display="block">
  <mstyle displaystyle="false" mathcolor="teal">
    <munder>
      <mo>∑</mo>
      <mi>I</mi>
    </munder>
    <munderover>
      <mo>∏</mo>
      <mrow>
        <mi>i</mi>
        <mo>=</mo>
        <mn>1</mn>
      </mrow>
      <mi>N</mi>
    </munderover>
  </mstyle>
</math>
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/MathML/Reference/Element/mstyle)

### Legacy script attributes

The following example shows a formula with [font-size](../web-css/Web-CSS-Reference-Properties-font-size--0d1f2d3f6c.md) set to `128pt`. It contains numbers that are placed in nested superscripts as well as an `<mstyle>` element with legacy attributes `scriptsizemultiplier` and `scriptminsize`. The `font-size` is multiplied by `0.5` when entering each superscript as long as that does not make it smaller than `16pt`.

```html
<math display="block">
  <mstyle scriptsizemultiplier="0.5" scriptminsize="16pt">
    <msup>
      <mn>2</mn>
      <msup>
        <mn>2</mn>
        <msup>
          <mn>2</mn>
          <msup>
            <mn>2</mn>
            <msup>
              <mn>2</mn>
              <msup>
                <mn>2</mn>
                <mn>2</mn>
              </msup>
            </msup>
          </msup>
        </msup>
      </msup>
    </msup>
  </mstyle>
</math>
```

```css
math {
  font-size: 128pt;
}
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/MathML/Reference/Element/mstyle)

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

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/MathML/Reference/Element/mstyle)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/MathML/Reference/Element/mstyle)
