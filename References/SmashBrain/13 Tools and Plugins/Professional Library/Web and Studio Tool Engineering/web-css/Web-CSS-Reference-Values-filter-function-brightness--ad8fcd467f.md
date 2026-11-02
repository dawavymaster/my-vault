---
title: MDN — `brightness()` CSS function
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/filter-function/brightness
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 3e37ceae092eb6af455fa73a7e86e0751acd71e424794a0dcd44d802d78f3e43
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 426
---

# MDN — `brightness()` CSS function

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Interpolation](../glossary/Glossary-Interpolation--ea50b2bff0.md) · [CSS: Cascading Style Sheets](Web-CSS--2f6ea8623d.md) · [CSS filter effects](Web-CSS-Guides-Filter_effects--8f67c27474.md) · [`backdrop-filter` CSS property](Web-CSS-Reference-Properties-backdrop-filter--d38ec977ad.md) · [`filter` CSS property](Web-CSS-Reference-Properties-filter--8043f060d3.md) · [`<filter-function>` CSS type](Web-CSS-Reference-Values-filter-function--616cecbe21.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/filter-function/brightness) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/values/filter-function/brightness/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/values/filter-function/brightness/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-function`
- browser-compat: `css.types.filter-function.brightness`

## Reference text

The **`brightness()`** [CSS](Web-CSS--2f6ea8623d.md) [filter-function](Web-CSS-Reference-Values-filter-function--616cecbe21.md) applies a linear multiplier value on an element or an input image, making the image appear brighter or darker.

[MDN InteractiveExample — CSS Demo: brightness()](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/filter-function/brightness)

```css interactive-example-choice
filter: brightness(1);
```

```css interactive-example-choice
filter: brightness(1.75);
```

```css interactive-example-choice
filter: brightness(50%);
```

```css interactive-example-choice
filter: brightness(0);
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
brightness(amount)
```

### Values

- `amount` *[optional]*
  - : Brightness specified as a [&lt;number&gt;](Web-CSS-Reference-Values-number--b3ba697ee0.md) or a [&lt;percentage&gt;](Web-CSS-Reference-Values-percentage--0da59b43b6.md). A value less than `100%` darkens the input image or element, while a value over `100%` brightens it. A value of `0%` creates a completely black image or element, while a value of `100%` leaves the input unchanged. Other values between `0%` to `100%` have a linear multiplier effect. Values greater than `100%` are allowed, providing brighter results. The initial value for [interpolation](../glossary/Glossary-Interpolation--ea50b2bff0.md) is `1`. Negative values are not allowed. The default value is `1`.

The following are pairs of equivalent values:

```css
brightness(0)   /* Brightness is reduced to zero, so input turns black */
brightness(0%)

brightness(0.4) /* Brightness of input is reduced to 40%, so input is 60% darker */
brightness(40%)

brightness()     /* Brightness of input is not changed */
brightness(1)
brightness(100%)

brightness(2)   /* Brightness of input is doubled */
brightness(200%)
```

## Formal syntax

[MDN CSSSyntax](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/filter-function/brightness)

## Examples

### Applying brightness using the backdrop-filter property

This example shows how to apply the `brightness()` filter to a paragraph via the [backdrop-filter](Web-CSS-Reference-Properties-backdrop-filter--d38ec977ad.md) CSS property.

#### CSS

```css
.container {
  background: url("be_fierce.jpg") no-repeat right / contain #d4d5b2;
}
p {
  backdrop-filter: brightness(150%);
  text-shadow: 2px 2px white;
}
```

```css hidden
.container {
  padding: 5rem 3rem 1rem;
  width: 30rem;
}
p {
  padding: 0.5rem;
  color: black;
  font-size: 2rem;
  font-family: sans-serif;
}
```

```html hidden
<div class="container">
  <p>
    Text on images can be illegible and inaccessible even with a drop shadow.
  </p>
</div>
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/filter-function/brightness)

In this example, the colors in the area behind the `<p>` element shift linearly. If the `backdrop-filter` property was set to `brightness(0%)`, the `<div>` area with the `<p>` element would have been black and hidden the image behind. At `brightness(100%)`, the `<div>` area color would be the same as the input `#d4d5b2`, and the image behind would be completely transparent. With the brightness set to `150%` as in this example, the colors in the image behind are getting hidden by the brightness of the `<div>` element.

### Applying brightness using the filter property

In this example, a `brightness()` filter is applied to the entire element, including content, border, and background image via the [filter](Web-CSS-Reference-Properties-filter--8043f060d3.md) CSS property. The result shows three variations of different brightness values.

```css
p:first-of-type {
  filter: brightness(50%);
}
p:last-of-type {
  filter: brightness(200%);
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
<p>This paragraph has reduced brightness.</p>
<p>This paragraph has normal brightness.</p>
<p>This paragraph has increased brightness.</p>
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/filter-function/brightness)

### Applying brightness using the url() SVG brightness filter

The SVG [filter](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/filter) element is used to define custom filter effects that can then be referenced by [`id`](../web-html/Web-HTML-Reference-Global_attributes-id--d3003a89cd.md). The `<filter>` element's [feComponentTransfer](../web-svg/Web-SVG-Reference-Element-feComponentTransfer--243c1b4185.md) primitive enables pixel-level color remapping.

In this example, to create a filter that darkens the content on which it is applied by 25% (i.e., 75% of the original brightness), the `slope` attribute is set to `0.75`. We can then reference the filter by `id`.

Given the following:

```html live-sample___svg_filter
<svg role="none">
  <filter id="darken25" color-interpolation-filters="sRGB">
    <feComponentTransfer>
      <feFuncR type="linear" slope="0.75" />
      <feFuncG type="linear" slope="0.75" />
      <feFuncB type="linear" slope="0.75" />
    </feComponentTransfer>
  </filter>
</svg>
```

The following declarations produce similar effects:

```css
filter: brightness(75%);
filter: url("#darken25"); /* with embedded SVG */
filter: url("folder/fileName.svg#darken25"); /* external svg filter definition */
```

In the images below, the first one has a `brightness()` filter function applied, the second one has a similar SVG brightness function applied, and the third is the original image for comparison.

```html hidden live-sample___svg_filter
<table>
  <thead>
    <tr>
      <th>Live example</th>
      <th>SVG Equivalent</th>
      <th>Original image</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>
        <img
          class="css-filter"
          src="https://mdn.github.io/shared-assets/images/examples/progress-pride-flag.jpg"
          alt="darkened pride flag" />
      </td>
      <td>
        <img
          class="svg-filter"
          src="https://mdn.github.io/shared-assets/images/examples/progress-pride-flag.jpg"
          alt="darkened pride flag" />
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
  filter: brightness(0.75);
}
.svg-filter {
  filter: url("#darken25");
}

th,
td {
  padding: 5px;
}
svg:not(:root) {
  display: none;
}
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/filter-function/brightness)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/filter-function/brightness)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/filter-function/brightness)

## See also

- [CSS filter effects](Web-CSS-Guides-Filter_effects--8f67c27474.md) module
- The other [filter-function](Web-CSS-Reference-Values-filter-function--616cecbe21.md) functions available to be used in values of the [filter](Web-CSS-Reference-Properties-filter--8043f060d3.md) and [backdrop-filter](Web-CSS-Reference-Properties-backdrop-filter--d38ec977ad.md) properties include:
  - [blur()](Web-CSS-Reference-Values-filter-function-blur--c98ddae4aa.md)
  - [contrast()](Web-CSS-Reference-Values-filter-function-contrast--eb7751eb78.md)
  - [drop-shadow()](Web-CSS-Reference-Values-filter-function-drop-shadow--1ba5a91418.md)
  - [grayscale()](https://developer.mozilla.org/en-US/docs/Web/CSS/filter-function/grayscale)
  - [hue-rotate()](Web-CSS-Reference-Values-filter-function-hue-rotate--a69ba3224e.md)
  - [invert()](Web-CSS-Reference-Values-filter-function-invert--dc6a59bbc1.md)
  - [opacity()](Web-CSS-Reference-Values-filter-function-opacity--9796d6f08a.md)
  - [saturate()](Web-CSS-Reference-Values-filter-function-saturate--9880f6ee30.md)
  - [sepia()](https://developer.mozilla.org/en-US/docs/Web/CSS/filter-function/sepia)
