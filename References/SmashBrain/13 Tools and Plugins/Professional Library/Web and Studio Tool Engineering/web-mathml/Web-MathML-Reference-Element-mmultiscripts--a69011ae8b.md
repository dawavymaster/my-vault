---
title: MDN — <mmultiscripts>
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/MathML/Reference/Element/mmultiscripts
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 58af891d5891dc89110af89c03c5806513c6dc05caeb6824b01ea172215e7050
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 271
---

# MDN — <mmultiscripts>

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [WAI-ARIA Roles](../web-accessibility/Web-Accessibility-ARIA-Reference-Roles--500ba5fb99.md) · [MathML](Web-MathML--414559e9bd.md) · [<mrow>](Web-MathML-Reference-Element-mrow--4190c8b6e9.md) · [MathML global attributes](Web-MathML-Reference-Global_attributes--5dcc37c8c6.md) · [MathML attribute values](Web-MathML-Reference-Values--a85f3c707a.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/MathML/Reference/Element/mmultiscripts) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/mathml/reference/element/mmultiscripts/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/mathml/reference/element/mmultiscripts/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `mathml-element`
- browser-compat: `mathml.elements.mmultiscripts`

## Reference text

The **`<mmultiscripts>`** [MathML](Web-MathML--414559e9bd.md) element is used to attach an arbitrary number of subscripts and superscripts to an expression at once, generalizing the [msubsup](https://developer.mozilla.org/en-US/docs/Web/MathML/Reference/Element/msubsup) element. Scripts can be either pre-scripts (placed **before** the expression) or post-scripts (placed **after** it).

MathML uses the syntax below, that is a base expression, followed by an arbitrary number of post-subscript and post-superscript pairs (attached in the given order) optionally followed by an [mprescripts](https://developer.mozilla.org/en-US/docs/Web/MathML/Reference/Element/mprescripts) element and an arbitrary number of pre-subscript and pre-superscript pairs (attached in the given order). In addition, empty [mrow](Web-MathML-Reference-Element-mrow--4190c8b6e9.md) elements can be used to represent absent scripts.

```html-nolint
<mmultiscripts>
  base
  post-sub-script-1 post-sup-script-1
  post-sub-script-2 post-sup-script-2
  post-sub-script-3 post-sup-script-3
  ...
  post-sub-script-N post-sup-script-N
  <mprescripts />                    ⎫
  pre-sub-script-1 pre-sup-script-1  ⎪
  pre-sub-script-2 pre-sup-script-2  ⎬ Optional
  pre-sub-script-3 pre-sup-script-3  ⎪
  ...                                ⎪
  pre-sub-script-M pre-sup-script-N  ⎭
</mmultiscripts>
```

## Attributes

This element's attributes include the [global MathML attributes](Web-MathML-Reference-Global_attributes--5dcc37c8c6.md) as well as the following deprecated attributes:

- `subscriptshift` *[deprecated]* [Upstream template: Non-standard_Inline]
  - : A [length-percentage](https://developer.mozilla.org/en-US/docs/Web/CSS/length-percentage) indicating the minimum amount to shift the baseline of the subscript down.
- `superscriptshift` *[deprecated]* [Upstream template: Non-standard_Inline]
  - : A [length-percentage](https://developer.mozilla.org/en-US/docs/Web/CSS/length-percentage) indicating the minimum amount to shift the baseline of the superscript up.

> [!NOTE]
> For the `subscriptshift` and `superscriptshift` attributes, some browsers may also accept [legacy MathML lengths](Web-MathML-Reference-Values--a85f3c707a.md).

## Examples

### Using `<mprescripts>`

Children after the `<mprescripts>` element are placed as pre-scripts (before the base expression):

```css hidden
html,
body {
  height: 100%;
}

body {
  display: grid;
  place-items: center;
  font-size: 2rem;
}
```

```html-nolint
<math display="block">
  <mmultiscripts>
    <mi>X</mi> <!-- base expression -->
    <mi>a</mi> <!-- post-sub-script -->
    <mi>b</mi> <!-- post-sup-script -->
    <mprescripts />
    <mi>c</mi> <!-- pre-sub-script -->
    <mi>d</mi> <!-- pre-sup-script -->
  </mmultiscripts>
</math>
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/MathML/Reference/Element/mmultiscripts)

### Empty scripts

Empty `<mrow>` elements can be used to represent absent scripts:

```css hidden
html,
body {
  height: 100%;
}

body {
  display: grid;
  place-items: center;
  font-size: 2rem;
}
```

```html-nolint
<math display="block">
  <mmultiscripts>
    <mi>X</mi>    <!-- base expression -->
    <mrow></mrow> <!-- post-sub-script -->
    <mi>b</mi>    <!-- post-sup-script -->
    <mprescripts />
    <mi>c</mi>    <!-- pre-sub-script -->
    <mrow></mrow> <!-- pre-sup-script -->
  </mmultiscripts>
</math>
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/MathML/Reference/Element/mmultiscripts)

### Order of scripts

Here is a more complex example with many scripts, so you can see in which order they are attached to the base:

```css hidden
html,
body {
  height: 100%;
}

body {
  display: grid;
  place-items: center;
  font-size: 2rem;
}
```

```html-nolint
<math display="block">
  <mmultiscripts>
    <mi>X</mi> <!-- base expression -->
    <mn>1</mn> <!-- post-sub-script-1 -->
    <mn>2</mn> <!-- post-sup-script-1 -->
    <mn>3</mn> <!-- post-sub-script-2 -->
    <mn>4</mn> <!-- post-sup-script-2 -->
    <mprescripts />
    <mn>5</mn> <!-- pre-sub-script-1 -->
    <mn>6</mn> <!-- pre-sup-script-1 -->
    <mn>7</mn> <!-- pre-sub-script-2 -->
    <mn>8</mn> <!-- pre-sup-script-2 -->
  </mmultiscripts>
</math>
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/MathML/Reference/Element/mmultiscripts)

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

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/MathML/Reference/Element/mmultiscripts)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/MathML/Reference/Element/mmultiscripts)

## See also

- [msub](https://developer.mozilla.org/en-US/docs/Web/MathML/Reference/Element/msub) (Subscript)
- [msup](https://developer.mozilla.org/en-US/docs/Web/MathML/Reference/Element/msup) (Superscript)
- [msubsup](https://developer.mozilla.org/en-US/docs/Web/MathML/Reference/Element/msubsup) (Subscript-superscript pair)
