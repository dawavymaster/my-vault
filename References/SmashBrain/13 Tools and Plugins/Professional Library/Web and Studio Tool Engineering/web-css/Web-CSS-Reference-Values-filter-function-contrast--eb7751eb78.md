---
title: MDN — `contrast()` CSS function
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/filter-function/contrast
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: d6b6e90bdad8798ae944271870006cd2cdb1437b69ce9542fe4712a2ad33484c
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 273
---

# MDN — `contrast()` CSS function

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Interpolation](../glossary/Glossary-Interpolation--ea50b2bff0.md) · [CSS: Cascading Style Sheets](Web-CSS--2f6ea8623d.md) · [CSS filter effects](Web-CSS-Guides-Filter_effects--8f67c27474.md) · [`backdrop-filter` CSS property](Web-CSS-Reference-Properties-backdrop-filter--d38ec977ad.md) · [`filter` CSS property](Web-CSS-Reference-Properties-filter--8043f060d3.md) · [CSS value functions](Web-CSS-Reference-Values-Functions--3a99218b28.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/filter-function/contrast) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/values/filter-function/contrast/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/values/filter-function/contrast/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-function`
- browser-compat: `css.types.filter-function.contrast`

## Reference text

The **`contrast()`** [CSS](Web-CSS--2f6ea8623d.md) [function](Web-CSS-Reference-Values-Functions--3a99218b28.md) adjusts the contrast of the input image. Its result is a [filter-function](Web-CSS-Reference-Values-filter-function--616cecbe21.md).

[MDN InteractiveExample — CSS Demo: contrast()](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/filter-function/contrast)

```css interactive-example-choice
filter: contrast(1);
```

```css interactive-example-choice
filter: contrast(1.75);
```

```css interactive-example-choice
filter: contrast(50%);
```

```css interactive-example-choice
filter: contrast(0);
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
contrast(amount)
```

### Values

- `amount` *[optional]*
  - : The contrast of the result, specified as a [&lt;number&gt;](Web-CSS-Reference-Values-number--b3ba697ee0.md) or a [&lt;percentage&gt;](Web-CSS-Reference-Values-percentage--0da59b43b6.md). A value under `100%` decreases the contrast, while a value over `100%` increases it. A value of `0` or `0%` will create an image that is completely gray, while a value of `1` or `100%` leaves the input unchanged. Negative values are not allowed. The initial value for [interpolation](../glossary/Glossary-Interpolation--ea50b2bff0.md) is `1`. The default value is `1`.

The following are pairs of equivalent values:

```css
contrast(0)    /* Completely gray */
contrast(0%)

contrast(0.65) /* 65% contrast */
contrast(65%)

contrast()     /* No effect */
contrast(1)
contrast(100%)

contrast(2)    /* Double contrast */
contrast(200%)
```

## Formal syntax

[MDN CSSSyntax](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/filter-function/contrast)

## Examples

### With the backdrop-filter property

This example applies a `contrast()` filter via the [backdrop-filter](Web-CSS-Reference-Properties-backdrop-filter--d38ec977ad.md) CSS property to the paragraph and monospaced text, color shifting to the area behind the `<p>` and `<code>`.

```css
.container {
  background: url("unity_for_the_people.jpg") no-repeat center / contain #333399;
}
p {
  backdrop-filter: contrast(0.5);
}
code {
  backdrop-filter: contrast(0.15);
}
```

```css hidden
.container {
  padding: 3rem;
  width: 30rem;
}
p {
  padding: 0.5rem;
  color: white;
  font-family: sans-serif;
}
```

```html hidden
<div class="container">
  <p>
    Always ensure there is enough contrast between text and all background
    colors. If you think your text may land on top of a background image,
    include a <code>backdrop-filter</code>. Reducing the contrast of background
    colors with the <code>contrast()</code> filter may improve legibility but
    does not guarantee accessibility.
  </p>
</div>
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/filter-function/contrast)

### With the filter property

This example applies a `contrast()` filter via the [filter](Web-CSS-Reference-Properties-filter--8043f060d3.md) CSS property, changing contrast by shifting colors of the entire element, including content, border, background, and shadows.

```css
p:first-of-type {
  filter: contrast(30%);
}
p:last-of-type {
  filter: contrast(300%);
}
```

```css hidden
p {
  text-shadow: 2px 2px blue;
  background-color: magenta;
  color: palegoldenrod;
  border: 1em solid rebeccapurple;
  box-shadow:
    inset -5px -5px red,
    5px 5px yellow;
  padding: 0.25rem;
  font-size: 1.25rem;
  font-family: sans-serif;
  width: 85vw;
}
```

```html hidden
<p>This paragraph has reduced contrast.</p>
<p>This paragraph has normal contrast.</p>
<p>This paragraph has increased contrast.</p>
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/filter-function/contrast)

### With url() and the SVG contrast filter

The SVG [filter](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/filter) element is used to define custom filter effects that can then be referenced by [`id`](../web-html/Web-HTML-Reference-Global_attributes-id--d3003a89cd.md). The `<filter>`'s [feComponentTransfer](../web-svg/Web-SVG-Reference-Element-feComponentTransfer--243c1b4185.md) primitive enables pixel-level color remapping. Given the following:

```html live-sample___svg_filter
<svg
  xmlns="http://www.w3.org/2000/svg"
  id="svg"
  viewBox="0 0 240 151"
  height="0"
  width="0"
  overflow="visible"
  color-interpolation-filters="sRGB">
  <filter id="contrast">
    <feComponentTransfer>
      <feFuncR type="linear" slope="2" intercept="-0.5" />
      <feFuncG type="linear" slope="2" intercept="-0.5" />
      <feFuncB type="linear" slope="2" intercept="-0.5" />
    </feComponentTransfer>
  </filter>
</svg>
```

These values produce the same results:

```css
filter: contrast(200%);
filter: url("#contrast"); /* with embedded SVG */
filter: url("folder/fileName.svg#contrast"); /* external svg filter definition */
```

This example shows three images: the image with a `contrast()` filter function applied, the image with an equivalent `url()` filter applied, and the original images for comparison:

```html hidden live-sample___svg_filter
<table>
  <thead>
    <tr>
      <th><code>contrast()</code></th>
      <th><code>url()</code></th>
      <th>Original image</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>
        <img
          class="css-filter"
          src="https://mdn.github.io/shared-assets/images/examples/progress-pride-flag.jpg"
          alt="Pride flag" />
      </td>
      <td>
        <img
          class="svg-filter"
          src="https://mdn.github.io/shared-assets/images/examples/progress-pride-flag.jpg"
          alt="Pride flag" />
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

```css hidden live-sample___svg_filter
.css-filter {
  filter: contrast(200%);
}
.svg-filter {
  filter: url("#contrast");
}

th,
td {
  padding: 5px;
}
svg:not(:root) {
  display: none;
}
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/filter-function/contrast)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/filter-function/contrast)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/filter-function/contrast)

## See also

- [CSS filter effects](Web-CSS-Guides-Filter_effects--8f67c27474.md) module
- The other [filter-function](Web-CSS-Reference-Values-filter-function--616cecbe21.md) functions available to be used in values of the [filter](Web-CSS-Reference-Properties-filter--8043f060d3.md) and [backdrop-filter](Web-CSS-Reference-Properties-backdrop-filter--d38ec977ad.md) properties include:
  - [blur()](Web-CSS-Reference-Values-filter-function-blur--c98ddae4aa.md)
  - [brightness()](Web-CSS-Reference-Values-filter-function-brightness--ad8fcd467f.md)
  - [drop-shadow()](Web-CSS-Reference-Values-filter-function-drop-shadow--1ba5a91418.md)
  - [grayscale()](https://developer.mozilla.org/en-US/docs/Web/CSS/filter-function/grayscale)
  - [hue-rotate()](Web-CSS-Reference-Values-filter-function-hue-rotate--a69ba3224e.md)
  - [invert()](Web-CSS-Reference-Values-filter-function-invert--dc6a59bbc1.md)
  - [opacity()](Web-CSS-Reference-Values-filter-function-opacity--9796d6f08a.md)
  - [saturate()](Web-CSS-Reference-Values-filter-function-saturate--9880f6ee30.md)
  - [sepia()](https://developer.mozilla.org/en-US/docs/Web/CSS/filter-function/sepia)
