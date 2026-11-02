---
title: MDN — scriptlevel
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/MathML/Reference/Global_attributes/scriptlevel
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: f39748915d9cbc1cf11c7ac6603983b6de542570bacb41248d2a13e4edfdb150
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 191
---

# MDN — scriptlevel

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Introduction to the CSS cascade](../web-css/Web-CSS-Guides-Cascade-Introduction--7e4399a250.md) · [`font-size` CSS property](../web-css/Web-CSS-Reference-Properties-font-size--0d1f2d3f6c.md) · [`math-depth` CSS property](../web-css/Web-CSS-Reference-Properties-math-depth--5f3f55b240.md) · [`<integer>` CSS type](../web-css/Web-CSS-Reference-Values-integer--909c18c811.md) · [MathML global attributes](Web-MathML-Reference-Global_attributes--5dcc37c8c6.md) · [displaystyle](Web-MathML-Reference-Global_attributes-displaystyle--0bc6fe3636.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/MathML/Reference/Global_attributes/scriptlevel) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/mathml/reference/global_attributes/scriptlevel/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/mathml/reference/global_attributes/scriptlevel/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `mathml-attribute`
- browser-compat: `mathml.global_attributes.scriptlevel`

## Reference text

The **`scriptlevel`** [global attribute](Web-MathML-Reference-Global_attributes--5dcc37c8c6.md) sets the [math-depth](../web-css/Web-CSS-Reference-Properties-math-depth--5f3f55b240.md) of a MathML element. It allows overriding rules from the [user agent stylesheet](../web-css/Web-CSS-Guides-Cascade-Introduction--7e4399a250.md) that define automatic calculation of [font-size](../web-css/Web-CSS-Reference-Properties-font-size--0d1f2d3f6c.md) within MathML formulas.

## Syntax

```html-nolint
<math scriptlevel="-1"> <!-- decrease math-depth by 1 -->
<math scriptlevel="+2"> <!-- increase math-depth by 2 -->
<math scriptlevel="0"> <!-- reset math-depth to 0 -->
```

### Values

If `<U>` is an unsigned [integer](../web-css/Web-CSS-Reference-Values-integer--909c18c811.md) (i.e., with prefix sign symbol removed) then the accepted values are:

- `<U>`
  - : Sets the `math-depth` to value `<U>`. This will set `font-size` of the element to the same value as the one of elements at the specified depth.
- `+<U>`
  - : Sets the `math-depth` to value `add(<U>)`. This will scale down `font-size` on the element `<U>` times.
- `-<U>`
  - : Sets the `math-depth` to value `add(-<U>)`. This will scale up `font-size` on the element `<U>` times.

## Example

```css hidden
html,
body {
  height: 100%;
}

body {
  display: grid;
  place-items: center;
}

math {
  font-size: 24px;
}
```

```html
<!-- math-depth defaults to 0 on the <math> root. -->
<math>
  <msubsup>
    <!-- math-depth and font-size remain unchanged on the base. -->
    <mtext>base</mtext>
    <!-- math-depth defaults to add(1) within the subscript, so it
         is incremented by 1 and the font-size is scaled down once. -->
    <mtext>subscript</mtext>
    <!-- math-depth defaults to add(1) within the superscript too, but
         the scriptlevel attribute tells to increment it by 2 instead,
         so the font-size is actually scaled down twice. -->
    <mtext scriptlevel="+2">superscript</mtext>
  </msubsup>
</math>
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/MathML/Reference/Global_attributes/scriptlevel)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/MathML/Reference/Global_attributes/scriptlevel)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/MathML/Reference/Global_attributes/scriptlevel)

## See also

- All [global attributes](Web-MathML-Reference-Global_attributes--5dcc37c8c6.md).
- The [displaystyle](Web-MathML-Reference-Global_attributes-displaystyle--0bc6fe3636.md) global attribute.
- [font-size](../web-css/Web-CSS-Reference-Properties-font-size--0d1f2d3f6c.md)
- [math-depth](../web-css/Web-CSS-Reference-Properties-math-depth--5f3f55b240.md)
- [math-style](https://developer.mozilla.org/en-US/docs/Web/CSS/math-style)
