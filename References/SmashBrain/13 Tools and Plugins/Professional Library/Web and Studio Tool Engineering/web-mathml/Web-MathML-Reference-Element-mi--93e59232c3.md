---
title: MDN — <mi>
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/MathML/Reference/Element/mi
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: a157e26f6ccdc17e89f209ec53a08c143f41f8b82443200c80795db7078057ed
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 414
---

# MDN — <mi>

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [WAI-ARIA Roles](../web-accessibility/Web-Accessibility-ARIA-Reference-Roles--500ba5fb99.md) · [`text-transform` CSS property](../web-css/Web-CSS-Reference-Properties-text-transform--7f83027f0e.md) · [MathML](Web-MathML--414559e9bd.md) · [MathML global attributes](Web-MathML-Reference-Global_attributes--5dcc37c8c6.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/MathML/Reference/Element/mi) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/mathml/reference/element/mi/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/mathml/reference/element/mi/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `mathml-element`
- browser-compat: `mathml.elements.mi`

## Reference text

The **`<mi>`** [MathML](Web-MathML--414559e9bd.md) element indicates that the content should be rendered as an **identifier**, such as a function name, variable or symbolic constant.

By default `<mi>` elements that contain multiple characters are a rendered as normal text, while single character characters are rendered as italic: the same formatting behavior as the CSS [text-transform](../web-css/Web-CSS-Reference-Properties-text-transform--7f83027f0e.md) property with a value of `math-auto`.
The `mathvariant` attribute with a value of `normal` can be used to reset a single character to the normal font.

In order to use a particular form of a character such as bold/italic, serif, sans-serif, script/calligraphy, monospaced, double-struck, and so on, you should use the appropriate [Mathematical Alphanumeric Symbols](https://en.wikipedia.org/wiki/Mathematical_Alphanumeric_Symbols).

> [!NOTE]
> In a previous specification (MathML3), the `mathvariant` attribute was used to define logical classes that could apply the character formatting for mathematical alphanumeric symbols.
> The associated values are now deprecated, and expected to be removed from browsers in future releases.

## Attributes

- `mathvariant`
  - : The only value allowed in the current specification is `normal` (case insensitive):
    - `normal`
      - : Use default/normal rendering, removing automatic styling of single characters to italic.

    Deprecated legacy values are:
    - `bold` *[deprecated]*
      - : Try and use bold characters e.g., "𝐀".
    - `italic` *[deprecated]*
      - : Try and use italic characters e.g., "𝐴".
    - `bold-italic` *[deprecated]*
      - : Try and use bold-italic characters e.g., "𝑨".
    - `double-struck` *[deprecated]*
      - : Try and use double-struck characters e.g., "𝔸".
    - `bold-fraktur` *[deprecated]*
      - : Try and use bold-fraktur characters e.g., "𝕬".
    - `script` *[deprecated]*
      - : Try and use script characters e.g., "𝒜".
    - `bold-script` *[deprecated]*
      - : Try and use bold-script characters e.g., "𝓐".
    - `fraktur` *[deprecated]*
      - : Try and use fraktur characters e.g., "𝔄".
    - `sans-serif` *[deprecated]*
      - : Try and use sans-serif characters e.g., "𝖠".
    - `bold-sans-serif` *[deprecated]*
      - : Try and use bold-sans-serif characters e.g., "𝗔".
    - `sans-serif-italic` *[deprecated]*
      - : Try and use sans-serif-italic characters e.g., "𝘈".
    - `sans-serif-bold-italic` *[deprecated]*
      - : Try and use sans-serif-bold-italic characters e.g., "𝘼".
    - `monospace` *[deprecated]*
      - : Try and use monospace characters e.g., "𝙰".
    - `initial` *[deprecated]*
      - : Try and use initial characters e.g., "𞸢".
    - `tailed` *[deprecated]*
      - : Try and use tailed characters e.g., "𞹂".
    - `looped` *[deprecated]*
      - : Try and use looped characters e.g., "𞺂".
    - `stretched` *[deprecated]*
      - : Try and use stretched characters e.g., "𞹢".

This element also accepts the [global MathML attributes](Web-MathML-Reference-Global_attributes--5dcc37c8c6.md).

## Examples

```html
<math display="block">
  <!-- Multiple characters render as "normal" text -->
  <mi>sin</mi>
</math>
<hr />
<math display="block">
  <!-- Single characters render as italic by default (i.e. "A" renders as "𝐴") -->
  <mi>A</mi>
</math>
<hr />
<math display="block">
  <!-- Use mathvariant="normal" to make single character render as normal text -->
  <mi mathvariant="normal">F</mi>
</math>
<hr />
<math display="block">
  <!-- To use a specific variant, such as "B" in Fraktur -->
  <mi>𝔅</mi>
</math>
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/MathML/Reference/Element/mi)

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

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/MathML/Reference/Element/mi)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/MathML/Reference/Element/mi)
