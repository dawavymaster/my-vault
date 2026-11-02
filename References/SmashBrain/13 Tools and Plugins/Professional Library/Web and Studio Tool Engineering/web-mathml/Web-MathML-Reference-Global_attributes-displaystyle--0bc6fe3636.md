---
title: MDN — displaystyle
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/MathML/Reference/Global_attributes/displaystyle
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 3461fa7ed965073be1a78ffa96225fc04d634441ae19c3a9c6a81712528514db
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 150
---

# MDN — displaystyle

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [`font-size` CSS property](../web-css/Web-CSS-Reference-Properties-font-size--0d1f2d3f6c.md) · [`math-depth` CSS property](../web-css/Web-CSS-Reference-Properties-math-depth--5f3f55b240.md) · [MathML global attributes](Web-MathML-Reference-Global_attributes--5dcc37c8c6.md) · [scriptlevel](Web-MathML-Reference-Global_attributes-scriptlevel--83a502a6b5.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/MathML/Reference/Global_attributes/displaystyle) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/mathml/reference/global_attributes/displaystyle/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/mathml/reference/global_attributes/displaystyle/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `mathml-attribute`
- browser-compat: `mathml.global_attributes.displaystyle`

## Reference text

The **`displaystyle`** [global attribute](Web-MathML-Reference-Global_attributes--5dcc37c8c6.md) is a boolean setting the [math-style](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/math-style) of a MathML element.

## Example

In this example, an [munder](https://developer.mozilla.org/en-US/docs/Web/MathML/Reference/Element/munder) element is used to attach a script "A" to a base "∑". By default, the summation symbol is rendered with the [font-size](../web-css/Web-CSS-Reference-Properties-font-size--0d1f2d3f6c.md) inherited from its parent and the A as a scaled down subscript. With the explicit `displaystyle="true"` attribute, the summation symbol is instead drawn bigger and the "A" becomes an underscript.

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

```html
<math>
  <munder>
    <mo>∑</mo>
    <mi>A</mi>
  </munder>
  <munder displaystyle="true">
    <mo>∑</mo>
    <mi>A</mi>
  </munder>
</math>
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/MathML/Reference/Global_attributes/displaystyle)

## Syntax

```html-nolint
<math displaystyle="true">
<math displaystyle="false">
```

### Values

- `true`
  - : Sets the display style to `normal`.
- `false`
  - : Sets the display style to `compact`.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/MathML/Reference/Global_attributes/displaystyle)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/MathML/Reference/Global_attributes/displaystyle)

## See also

- All [global attributes](Web-MathML-Reference-Global_attributes--5dcc37c8c6.md).
- The [scriptlevel](Web-MathML-Reference-Global_attributes-scriptlevel--83a502a6b5.md) global attribute.
- [font-size](../web-css/Web-CSS-Reference-Properties-font-size--0d1f2d3f6c.md)
- [math-depth](../web-css/Web-CSS-Reference-Properties-math-depth--5f3f55b240.md)
- [math-style](https://developer.mozilla.org/en-US/docs/Web/CSS/math-style)
