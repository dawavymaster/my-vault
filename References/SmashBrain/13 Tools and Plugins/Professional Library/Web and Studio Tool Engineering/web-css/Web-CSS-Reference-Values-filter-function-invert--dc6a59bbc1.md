---
title: MDN — `invert()` CSS function
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/filter-function/invert
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: e4085c10d02964da9911b02c5c9192a7b17c069ff9ebf83e8d1d2a4b84afd5e7
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 232
---

# MDN — `invert()` CSS function

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Interpolation](../glossary/Glossary-Interpolation--ea50b2bff0.md) · [CSS: Cascading Style Sheets](Web-CSS--2f6ea8623d.md) · [`backdrop-filter` CSS property](Web-CSS-Reference-Properties-backdrop-filter--d38ec977ad.md) · [`filter` CSS property](Web-CSS-Reference-Properties-filter--8043f060d3.md) · [CSS value functions](Web-CSS-Reference-Values-Functions--3a99218b28.md) · [`<filter-function>` CSS type](Web-CSS-Reference-Values-filter-function--616cecbe21.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/filter-function/invert) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/values/filter-function/invert/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/values/filter-function/invert/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-function`
- browser-compat: `css.types.filter-function.invert`

## Reference text

The **`invert()`** [CSS](Web-CSS--2f6ea8623d.md) [function](Web-CSS-Reference-Values-Functions--3a99218b28.md) inverts the color samples in the input image. Its result is a [filter-function](Web-CSS-Reference-Values-filter-function--616cecbe21.md).

[MDN InteractiveExample — CSS Demo: invert()](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/filter-function/invert)

```css interactive-example-choice
filter: invert(0);
```

```css interactive-example-choice
filter: invert(0.3);
```

```css interactive-example-choice
filter: invert(50%);
```

```css interactive-example-choice
filter: invert(70%);
```

```css interactive-example-choice
filter: invert(1);
```

```html interactive-example
<section id="default-example">
  <img
    class="transition-all"
    id="example-element"
    src="/shared-assets/images/examples/firefox-logo.svg"
    width="200" />
</section>
```

## Syntax

```css
/* No inversion */
invert(0)

/* Complete inversion */
invert()
invert(1)
invert(100%)

/* 60% inversion */
invert(.6)
invert(60%)
```

### Parameters

- [&lt;number&gt;](Web-CSS-Reference-Values-number--b3ba697ee0.md) or [&lt;percentage&gt;](Web-CSS-Reference-Values-percentage--0da59b43b6.md) *[optional]*
  - : Specifies the amount of the conversion. A value of `100%` is completely inverted, while a value of `0%` leaves the input unchanged. Values between `0%` and `100%` are linear multipliers on the effect. Values above `100%` are allowed, but the effect is clamped to `100%`. Negative values are not allowed. The initial value for [interpolation](../glossary/Glossary-Interpolation--ea50b2bff0.md) is `0`. The default value is `1`.

## Formal syntax

[MDN CSSSyntax](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/filter-function/invert)

## SVG filter

The SVG [feComponentTransfer](../web-svg/Web-SVG-Reference-Element-feComponentTransfer--243c1b4185.md) filter element can also be used to invert content by creating equivalent inversion on nested [feFuncR](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/feFuncR), [feFuncG](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/feFuncG), and [feFuncB](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/feFuncB) table elements. We set the same `tableValue` for the red, green, and blue filter primitives to the same value, then we can reference the SVG effect by the ID of the [filter](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/filter):

```html
<svg role="none">
  <filter id="invert90">
    <feComponentTransfer>
      <feFuncR type="table" tableValues="0.1 0" />
      <feFuncG type="table" tableValues="0.1 0" />
      <feFuncB type="table" tableValues="0.1 0" />
    </feComponentTransfer>
  </filter>
</svg>
```

The following declarations produce the same effect:

```css
filter: invert(0.9);
filter: invert(90%);
filter: url("#invert90"); /* with embedded SVG */
filter: url("fileName.svg#invert90"); /* external SVG */
```

## Examples

This example shows three images for comparison: an image with an `invert()` filter function applied, an image with the equivalent SVG function applied, and the original image:

### SVG

We create an SVG filter that inverts the content on which it is applied by 70%:

```html
<svg height="0">
  <filter id="invert">
    <feComponentTransfer>
      <feFuncR type="table" tableValues="0.3 0" />
      <feFuncG type="table" tableValues="0.3 0" />
      <feFuncB type="table" tableValues="0.3 0" />
    </feComponentTransfer>
  </filter>
</svg>
```

### CSS

We include CSS that will invert elements based on their `filter` or `svgFilter` class:

```css
.filter {
  filter: invert(70%);
}

.svgFilter {
  filter: url("#invert");
}
```

```css hidden
th,
td {
  padding: 5px;
}
```

```html hidden
<table>
  <thead>
    <tr>
      <th><code>invert()</code> filter</th>
      <th>SVG filter equivalent</th>
      <th>Original image</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>
        <img
          class="svgFilter"
          src="https://mdn.github.io/shared-assets/images/examples/progress-pride-flag.jpg"
          alt="Pride flag" />
      </td>
      <td>
        <svg id="svg" height="220" width="220" overflow="visible">
          <filter id="svgInvert">
            <feComponentTransfer>
              <feFuncR type="table" tableValues="0.3 0" />
              <feFuncG type="table" tableValues="0.3 0" />
              <feFuncB type="table" tableValues="0.3 0" />
            </feComponentTransfer>
          </filter>
          <image
            href="https://mdn.github.io/shared-assets/images/examples/progress-pride-flag.jpg"
            xlink:href="https://mdn.github.io/shared-assets/images/examples/progress-pride-flag.jpg"
            filter="url('#svgInvert')" />
        </svg>
      </td>
      <td>
        <img
          src="https://mdn.github.io/shared-assets/images/examples/progress-pride-flag.jpg"
          alt="Pride flag" />
      </td>
    </tr>
  </tbody>
</table>
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/filter-function/invert)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/filter-function/invert)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/filter-function/invert)

## See also

The other [filter-function](Web-CSS-Reference-Values-filter-function--616cecbe21.md) functions available to be used in values of the [filter](Web-CSS-Reference-Properties-filter--8043f060d3.md) and [backdrop-filter](Web-CSS-Reference-Properties-backdrop-filter--d38ec977ad.md) properties include:

- [blur()](Web-CSS-Reference-Values-filter-function-blur--c98ddae4aa.md)
- [brightness()](Web-CSS-Reference-Values-filter-function-brightness--ad8fcd467f.md)
- [contrast()](Web-CSS-Reference-Values-filter-function-contrast--eb7751eb78.md)
- [drop-shadow()](Web-CSS-Reference-Values-filter-function-drop-shadow--1ba5a91418.md)
- [grayscale()](https://developer.mozilla.org/en-US/docs/Web/CSS/filter-function/grayscale)
- [hue-rotate()](Web-CSS-Reference-Values-filter-function-hue-rotate--a69ba3224e.md)
- [opacity()](Web-CSS-Reference-Values-filter-function-opacity--9796d6f08a.md)
- [saturate()](Web-CSS-Reference-Values-filter-function-saturate--9880f6ee30.md)
- [sepia()](https://developer.mozilla.org/en-US/docs/Web/CSS/filter-function/sepia)
