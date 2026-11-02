---
title: MDN — <mpadded>
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/MathML/Reference/Element/mpadded
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: a47aae374e82cf089c6f8ac2fe3cbabf9b3ee2e396cc58e8479351a66bba9e46
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 359
---

# MDN — <mpadded>

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [WAI-ARIA Roles](../web-accessibility/Web-Accessibility-ARIA-Reference-Roles--500ba5fb99.md) · [MathML](Web-MathML--414559e9bd.md) · [MathML global attributes](Web-MathML-Reference-Global_attributes--5dcc37c8c6.md) · [MathML attribute values](Web-MathML-Reference-Values--a85f3c707a.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/MathML/Reference/Element/mpadded) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/mathml/reference/element/mpadded/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/mathml/reference/element/mpadded/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `mathml-element`
- browser-compat: `mathml.elements.mpadded`

## Reference text

The **`<mpadded>`** [MathML](Web-MathML--414559e9bd.md) element is used to add extra padding and to set the general adjustment of position and size of enclosed contents.

## Attributes

This element's attributes include the [global MathML attributes](Web-MathML-Reference-Global_attributes--5dcc37c8c6.md) as well as the following attributes:

- `depth`
  - : A [length-percentage](https://developer.mozilla.org/en-US/docs/Web/CSS/length-percentage) indicating the desired depth (below the baseline) of the `<mpadded>` element.
- `height`
  - : A [length-percentage](https://developer.mozilla.org/en-US/docs/Web/CSS/length-percentage) indicating the desired height (above the baseline) of the `<mpadded>` element.
- `lspace`
  - : A [length-percentage](https://developer.mozilla.org/en-US/docs/Web/CSS/length-percentage) indicating the horizontal location of the positioning point of the child content with respect to the positioning point of the `<mpadded>` element.
- `voffset`
  - : A [length-percentage](https://developer.mozilla.org/en-US/docs/Web/CSS/length-percentage) indicating the vertical location of the positioning point of the child content with respect to the positioning point of the `<mpadded>` element.
- `width`
  - : A [length-percentage](https://developer.mozilla.org/en-US/docs/Web/CSS/length-percentage) indicating the desired horizontal length of the `<mpadded>` element.

### Legacy syntax

For the `depth`, `height`, `lspace`, `voffset` and `width` attributes, some browsers may instead accept a more complex syntax:

1. An optional `+` or `-` sign as a prefix, specifying an increment or decrement to the corresponding dimension (if absent, the corresponding dimension is set directly to specified value).
2. Followed by an [`<unsigned-number>`](Web-MathML-Reference-Values--a85f3c707a.md) (let's call it α below).
3. Optionally followed by a value (if absent, the specified value is interpreted as "100 times α percent").
   - A [unit](Web-MathML-Reference-Values--a85f3c707a.md). The specified value is interpreted the same as [legacy MathML lengths](Web-MathML-Reference-Values--a85f3c707a.md).
   - A [namedspace constant](Web-MathML-Reference-Values--a85f3c707a.md). The specified value is interpreted as α times the constant.
   - A pseudo-unit `width`, `height` or `depth`. The specified value is interpreted as α times the corresponding dimension of the content.
   - A percent sign followed by a pseudo-unit `width`, `height` or `depth`. The specified value is interpreted as α% the corresponding dimension of the content.

## Examples

### Dimensions and offsets

```html
<math display="block">
  <mpadded width="400px" height="5em" depth="4em" lspace="300px" voffset="-2em">
    <mi>x</mi>
    <mo>+</mo>
    <mi>y</mi>
  </mpadded>
</math>
```

```css
mpadded {
  background: lightblue;
}
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/MathML/Reference/Element/mpadded)

### Legacy syntax

```html
<math display="block">
  <!-- increment by a length -->
  <mpadded width="+20px">
    <mtext>+20px</mtext>
  </mpadded>

  <!-- set to a pseudo-unit -->
  <mpadded width="2width">
    <mtext>2width</mtext>
  </mpadded>

  <!-- increment by a percent of a pseudo-unit -->
  <mpadded width="+400%height">
    <mtext>+400%height</mtext>
  </mpadded>

  <!-- decrement to a multiple of a namedspace -->
  <mpadded width="-1thickmathspace">
    <mtext>-1thickmathspace</mtext>
  </mpadded>
</math>
```

```css
mpadded:nth-child(1) {
  background: lightblue;
}
mpadded:nth-child(2) {
  background: lightgreen;
}
mpadded:nth-child(3) {
  background: lightyellow;
}
mpadded:nth-child(4) {
  background: pink;
}
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/MathML/Reference/Element/mpadded)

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

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/MathML/Reference/Element/mpadded)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/MathML/Reference/Element/mpadded)

## See also

- [mphantom](https://developer.mozilla.org/en-US/docs/Web/MathML/Reference/Element/mphantom)
- [mspace](https://developer.mozilla.org/en-US/docs/Web/MathML/Reference/Element/mspace)
