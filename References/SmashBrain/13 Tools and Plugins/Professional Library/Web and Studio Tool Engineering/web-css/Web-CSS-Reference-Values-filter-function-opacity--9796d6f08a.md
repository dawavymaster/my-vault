---
title: MDN — `opacity()` CSS function
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/filter-function/opacity
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 93b354e60dcc2012ed099a979b8a50f496a9bdb5b7c7fb4c0e13bb592df9609f
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 153
---

# MDN — `opacity()` CSS function

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Interpolation](../glossary/Glossary-Interpolation--ea50b2bff0.md) · [CSS: Cascading Style Sheets](Web-CSS--2f6ea8623d.md) · [`backdrop-filter` CSS property](Web-CSS-Reference-Properties-backdrop-filter--d38ec977ad.md) · [`filter` CSS property](Web-CSS-Reference-Properties-filter--8043f060d3.md) · [CSS value functions](Web-CSS-Reference-Values-Functions--3a99218b28.md) · [`<filter-function>` CSS type](Web-CSS-Reference-Values-filter-function--616cecbe21.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/filter-function/opacity) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/values/filter-function/opacity/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/values/filter-function/opacity/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-function`
- browser-compat: `css.types.filter-function.opacity`

## Reference text

The **`opacity()`** [CSS](Web-CSS--2f6ea8623d.md) [function](Web-CSS-Reference-Values-Functions--3a99218b28.md) applies transparency to the samples in the input image. Its result is a [filter-function](Web-CSS-Reference-Values-filter-function--616cecbe21.md).

[MDN InteractiveExample — CSS Demo: opacity()](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/filter-function/opacity)

```css interactive-example-choice
filter: opacity(1);
```

```css interactive-example-choice
filter: opacity(80%);
```

```css interactive-example-choice
filter: opacity(50%);
```

```css interactive-example-choice
filter: opacity(0.2);
```

```css interactive-example-choice
filter: opacity(0);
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

> [!NOTE]
> This function is similar to the more established [opacity](https://developer.mozilla.org/en-US/docs/Web/CSS/opacity) property. The difference is that with filters, some browsers provide hardware acceleration for better performance.

## Syntax

```css
opacity(amount)
```

### Parameters

- `amount` *[optional]*
  - : The amount of the conversion, specified as a [&lt;number&gt;](Web-CSS-Reference-Values-number--b3ba697ee0.md) or a [&lt;percentage&gt;](Web-CSS-Reference-Values-percentage--0da59b43b6.md). A value of `0%` is completely transparent, while a value of `100%` leaves the input unchanged. Values between `0%` and `100%` are linear multipliers on the effect. Values above `100%` are allowed, but the effect is clamped to `100%`. Negative values are not allowed. The initial value for [interpolation](../glossary/Glossary-Interpolation--ea50b2bff0.md) is `1`. The default value is `1`.

## Formal syntax

[MDN CSSSyntax](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/filter-function/opacity)

## Examples

### Examples of correct values for opacity()

```css
opacity(0%)   /* Completely transparent */
opacity(50%)  /* 50% transparent */

opacity()     /* No effect */
opacity(1)
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/filter-function/opacity)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/filter-function/opacity)

## See also

- The other [filter-function](Web-CSS-Reference-Values-filter-function--616cecbe21.md) functions available to be used in values of the [filter](Web-CSS-Reference-Properties-filter--8043f060d3.md) and [backdrop-filter](Web-CSS-Reference-Properties-backdrop-filter--d38ec977ad.md) properties include:
  - [blur()](Web-CSS-Reference-Values-filter-function-blur--c98ddae4aa.md)
  - [brightness()](Web-CSS-Reference-Values-filter-function-brightness--ad8fcd467f.md)
  - [contrast()](Web-CSS-Reference-Values-filter-function-contrast--eb7751eb78.md)
  - [drop-shadow()](Web-CSS-Reference-Values-filter-function-drop-shadow--1ba5a91418.md)
  - [grayscale()](https://developer.mozilla.org/en-US/docs/Web/CSS/filter-function/grayscale)
  - [hue-rotate()](Web-CSS-Reference-Values-filter-function-hue-rotate--a69ba3224e.md)
  - [invert()](Web-CSS-Reference-Values-filter-function-invert--dc6a59bbc1.md)
  - [saturate()](Web-CSS-Reference-Values-filter-function-saturate--9880f6ee30.md)
  - [sepia()](https://developer.mozilla.org/en-US/docs/Web/CSS/filter-function/sepia)
- The CSS [opacity](https://developer.mozilla.org/en-US/docs/Web/CSS/opacity) property
